"""Find papers, check references, get legal free copies, and export to a citation manager.

python papers.py search "stunting prediction machine learning" --from 2021 --n 10
python papers.py check  10.1073/pnas.2422455122 2604.03136
python papers.py check  --bib references/refs.bib       compares title, author, and year too
python papers.py check  --draft thesis.docx             the same, from the reference list in a draft
python papers.py get    10.1073/pnas.2422455122 --save references
python papers.py export 10.1073/pnas.2422455122 --to references/refs.bib     (or .ris)

Standard library only, no account needed. Asks Crossref, OpenAlex, arXiv, DOAJ, and DataCite.
What you search for is sent to those services, so keep names and confidential details out of it.
Set OPENALEX_API_KEY to use your own OpenAlex allowance.

Exit code of check: 0 all fine, 1 a problem was found, 2 something could not be checked.
"""
import argparse
import datetime
import difflib
import html
import json
import os
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree

AGENT = "rampung-papers/1.0"
GAP = {"export.arxiv.org": 3.0, "api.crossref.org": 1.0}  # seconds between calls, as each service asks
MAX_PDF = 80 * 1024 * 1024
VERSIONS = {"publishedVersion": "published version", "acceptedVersion": "accepted manuscript", "submittedVersion": "marked as preprint"}
CROSSREF_FIELDS = ("DOI,title,author,issued,published,published-print,container-title,type,volume,issue,page,"
                   "article-number,publisher,is-referenced-by-count,updated-by")
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_ID = re.compile(r"(?:arxiv[:./]|arxiv\.org/(?:abs|pdf)/)?(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?$", re.I)
SERIOUS = {"retraction": "RETRACTED", "partial_retraction": "PARTLY RETRACTED", "withdrawal": "WITHDRAWN",
           "removal": "REMOVED", "expression_of_concern": "EXPRESSION OF CONCERN"}

_locks, _last, _guard = {}, {}, threading.Lock()
_failed = {}  # host to failed calls in a row
_known = {}  # DOI to record, filled in bulk before a long check


def read_all(reply, limit, seconds):
    """Read the body, but give up when it drips in for too long."""
    parts, size, end = [], 0, time.monotonic() + seconds
    while chunk := reply.read1(65536):
        parts.append(chunk)
        size += len(chunk)
        if limit and size > limit:
            break
        if time.monotonic() > end:
            raise TimeoutError("answer took too long")
    return b"".join(parts)


class Unreachable(Exception):
    """The service did not answer, which says nothing about the paper."""


def fetch(url, accept="application/json", limit=None):
    """Return (bytes, content type), or None when the service says it does not know this item."""
    host = urllib.parse.urlsplit(url).netloc
    with _guard:
        lock = _locks.setdefault(host, threading.Lock())
    reason = ""
    with lock:
        if _failed.get(host, 0) >= 2:
            raise Unreachable(f"{host}: not asked again, it failed twice in a row")
        for attempt in range(3):
            wait = _last.get(host, 0) + GAP.get(host, 0.25) - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            try:
                request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": accept})
                with urllib.request.urlopen(request, timeout=20) as reply:
                    data = read_all(reply, limit, 120 if limit else 30)
                    _failed[host] = 0
                    return data, reply.headers.get("Content-Type", "")
            except urllib.error.HTTPError as error:
                if error.code in (404, 410):
                    _failed[host] = 0
                    return None
                reason = f"HTTP {error.code}"
                if error.code not in (429, 500, 502, 503, 504):
                    break
                after = error.headers.get("Retry-After", "")
                pause = int(after) if after.isdigit() else 2 ** attempt
                if pause > 15:
                    break
                time.sleep(pause)
            except (urllib.error.URLError, OSError) as error:
                reason = str(getattr(error, "reason", error))
                time.sleep(attempt + 1)
            finally:
                _last[host] = time.monotonic()
        _failed[host] = _failed.get(host, 0) + 1
    raise Unreachable(f"{host}: {reason}")


def fetch_json(url):
    reply = fetch(url)
    return None if reply is None else json.loads(reply[0])


def clean(text):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text or ""))).strip()


def plain(text):
    text = unicodedata.normalize("NFKD", clean(text)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def alike(first, second):
    """0 to 1. A title given without its subtitle counts as the same title."""
    first, second = plain(first), plain(second)
    if not first or not second:
        return 0.0
    short, long = sorted((first, second), key=len)
    if len(short) > 20 and long.startswith(short):
        return 1.0
    return difflib.SequenceMatcher(None, first, second).ratio()


def bare_id(text):
    """DOI in lower case, with arXiv numbers turned into their DOI. None when it is neither."""
    text = urllib.parse.unquote(text.strip()).rstrip(".,;")
    match = ARXIV_ID.search(text)
    if match and "10.48550" not in text and not re.match(r"(https?://(dx\.)?doi\.org/)?10\.", text):
        return f"10.48550/arxiv.{match.group(1)}"
    match = re.search(r"10\.\d{4,9}/\S+", text)
    return match.group(0).lower() if match else None


def record(**known):
    base = dict(doi="", title="", authors=[], year=None, venue="", type="", volume="", issue="", pages="",
                publisher="", cited=None, pdf="", free="", notices=[], places=[])
    base.update(known)
    return base


# Where records come from

def from_crossref(item):
    dates = [item.get(key, {}).get("date-parts", [[None]])[0][0] for key in ("published-print", "published", "issued")]
    authors = [(a.get("family") or a.get("name") or "", a.get("given") or "") for a in item.get("author", [])]
    notices = []
    for update in item.get("updated-by") or []:
        when = (update.get("updated", {}).get("date-parts") or [[""]])[0][0]
        notices.append((update.get("type", ""), update.get("DOI", ""), when))
    return record(doi=item.get("DOI", "").lower(), title=clean((item.get("title") or [""])[0]), authors=authors,
                  year=next((d for d in dates if d), None), venue=clean((item.get("container-title") or [""])[0]),
                  type=item.get("type", ""), volume=item.get("volume", ""), issue=item.get("issue", ""),
                  pages=item.get("page", "") or item.get("article-number", ""), publisher=item.get("publisher", ""),
                  cited=item.get("is-referenced-by-count"), notices=notices, places=["Crossref"])


def from_datacite(data):
    item = data["data"]["attributes"]
    authors = [(c.get("familyName") or c.get("name", ""), c.get("givenName") or "") for c in item.get("creators", [])]
    return record(doi=item["doi"].lower(), title=clean(item["titles"][0]["title"]), authors=authors,
                  year=item.get("publicationYear"), venue=item.get("publisher") if isinstance(item.get("publisher"), str) else "",
                  type=(item.get("types") or {}).get("resourceTypeGeneral", ""), places=["DataCite"])


def from_openalex(item):
    source = ((item.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
    best = item.get("best_oa_location") or {}
    names = [(a.get("author") or {}).get("display_name") or "" for a in item.get("authorships", [])]
    authors = [(name.split()[-1], " ".join(name.split()[:-1])) for name in names if name]
    notices = [("retraction", "", "")] if item.get("is_retracted") else []
    return record(doi=(item.get("doi") or "").replace("https://doi.org/", "").lower(), title=clean(item.get("title")),
                  authors=authors, year=item.get("publication_year"), venue=clean(source), type=item.get("type") or "",
                  cited=item.get("cited_by_count"), pdf=best.get("pdf_url") or "",
                  free=best.get("landing_page_url") or "", notices=notices, places=["OpenAlex"])


def from_arxiv(entry):
    number = ARXIV_ID.search(entry.findtext(f"{ATOM}id", "")).group(1)
    names = [clean(a.findtext(f"{ATOM}name", "")) for a in entry.iter(f"{ATOM}author")]
    return record(doi=f"10.48550/arxiv.{number}", title=clean(entry.findtext(f"{ATOM}title", "")),
                  authors=[(n.split()[-1], " ".join(n.split()[:-1])) for n in names if n],
                  year=int(entry.findtext(f"{ATOM}published", "0")[:4]) or None, venue="arXiv", type="preprint",
                  pdf=f"https://arxiv.org/pdf/{number}", free=f"https://arxiv.org/abs/{number}", places=["arXiv"])


def from_doaj(item):
    item = item["bibjson"]
    doi = next((i.get("id", "") for i in item.get("identifier", []) if i.get("type", "").lower() == "doi"), "")
    link = next((l.get("url", "") for l in item.get("link", []) if l.get("type") == "fulltext"), "")
    names = [a.get("name", "") for a in item.get("author", [])]
    year = str(item.get("year", ""))
    return record(doi=bare_id(doi) or "", title=clean(item.get("title")), year=int(year) if year.isdigit() else None,
                  authors=[(n.split()[-1], " ".join(n.split()[:-1])) for n in names if n.strip()],
                  venue=clean((item.get("journal") or {}).get("title")), type="journal-article", free=link, places=["DOAJ"])


def openalex_url(path, **query):
    if os.environ.get("OPENALEX_API_KEY"):
        query["api_key"] = os.environ["OPENALEX_API_KEY"]
    query["select"] = ("doi,title,authorships,publication_year,primary_location,best_oa_location,type,"
                       "cited_by_count,is_retracted")
    return f"https://api.openalex.org/works{path}?{urllib.parse.urlencode(query)}"


def search_crossref(words, first, last, count):
    query = {"query.bibliographic": words, "rows": count, "select": CROSSREF_FIELDS}
    limits = [f"from-pub-date:{first}"] if first else []
    limits += [f"until-pub-date:{last}"] if last else []
    if limits:
        query["filter"] = ",".join(limits)
    data = fetch_json("https://api.crossref.org/works?" + urllib.parse.urlencode(query))["message"]
    return data["total-results"], [from_crossref(i) for i in data["items"]]


def search_openalex(words, first, last, count):
    query = {"search": words, "per-page": count}
    if first or last:
        query["filter"] = f"publication_year:{first or ''}-{last or ''}"
    data = fetch_json(openalex_url("", **query))
    return data["meta"]["count"], [from_openalex(i) for i in data["results"]]


def search_arxiv(words, first, last, count):
    terms = " AND ".join(f"all:{w}" for w in re.findall(r"\w+", words))
    if first or last:
        terms += f" AND submittedDate:[{first or 1990}01010000 TO {last or 2100}12312359]"
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": terms, "max_results": count, "sortBy": "relevance"})
    feed = ElementTree.fromstring(fetch(url, "application/atom+xml")[0])
    total = feed.findtext("{http://a9.com/-/spec/opensearch/1.1/}totalResults", "0")
    return int(total), [from_arxiv(e) for e in feed.iter(f"{ATOM}entry")]


def search_doaj(words, first, last, count):
    terms = " AND ".join(re.findall(r"\w+", words))
    if first or last:
        terms += f" AND bibjson.year:[{first or 1900} TO {last or 2100}]"
    data = fetch_json(f"https://doaj.org/api/search/articles/{urllib.parse.quote(terms)}?pageSize={count}")
    return data["total"], [from_doaj(i) for i in data["results"]]


PLACES = {"crossref": search_crossref, "openalex": search_openalex, "arxiv": search_arxiv, "doaj": search_doaj}


def merge(lists):
    """Interleave the lists, joining the same paper found in several places."""
    found = []
    for rank in range(max(map(len, lists), default=0)):
        for items in lists:
            if rank >= len(items) or not items[rank]["title"]:
                continue
            new = items[rank]
            old = next((f for f in found if (new["doi"] and f["doi"] == new["doi"])
                        or plain(f["title"]) == plain(new["title"])), None)
            if old is None:
                found.append(new)
                continue
            for key, value in new.items():
                if key == "places":
                    old[key] = old[key] + [p for p in value if p not in old[key]]
                elif not old[key]:
                    old[key] = value
    return found


def lookup(doi):
    """Full record from the registry, or None when neither registry knows the DOI."""
    if doi in _known:
        return _known[doi]
    path = urllib.parse.quote(doi, safe="/")
    data = None if doi.startswith("10.48550/") else fetch_json(f"https://api.crossref.org/works/{path}")
    if data:
        return from_crossref(data["message"])
    data = fetch_json(f"https://api.datacite.org/dois/{path}")
    return from_datacite(data) if data else None


def look_ahead(dois):
    """Ask Crossref about many DOIs at once. What it leaves out is looked up one by one later."""
    dois = sorted({d for d in dois if d and "," not in d and not d.startswith("10.48550/")})
    for start in range(0, len(dois), 40):
        part = dois[start:start + 40]
        query = urllib.parse.urlencode({"filter": ",".join(f"doi:{d}" for d in part), "rows": len(part), "select": CROSSREF_FIELDS})
        try:
            for item in fetch_json(f"https://api.crossref.org/works?{query}")["message"]["items"]:
                found = from_crossref(item)
                _known[found["doi"]] = found
        except (Unreachable, TypeError):
            return


# Showing

def people(item):
    names = [family for family, _ in item["authors"]]
    return "no author listed" if not names else ", ".join(names[:3]) + (" et al." if len(names) > 3 else "")


def show(item, number=None):
    print(f"{f'{number}. ' if number else ''}{item['title'] or '(no title)'}")
    venue = f" | {item['venue']}" if item["venue"] else ""
    print(f"   {people(item)} | {item['year'] or 'no year'}{venue}")
    tail = [f"https://doi.org/{item['doi']}" if item["doi"] else "no DOI", item["type"] or "type unknown"]
    if item["cited"] is not None:
        tail.append(f"cited {item['cited']}")
    if item["pdf"] or item["free"]:
        tail.append("free copy")
    print("   " + " | ".join(tail + ["+".join(item["places"])]))
    for line in warnings(item):
        print(f"   !! {line}")


def warnings(item):
    lines = []
    for kind, notice, when in item["notices"]:
        if kind in SERIOUS:
            lines.append(SERIOUS[kind] + (f" in {when}" if when else "") + (f", notice https://doi.org/{notice}" if notice else ""))
    if not lines and re.match(r"(retracted|withdrawn|removed)\b", item["title"], re.I):
        lines.append("title is marked " + item["title"].split(":")[0].split()[0].upper())
    return lines


def notes(item):
    return [f"{kind.replace('_', ' ')} published{f' {when}' if when else ''}: https://doi.org/{doi}"
            for kind, doi, when in item["notices"] if kind and kind not in SERIOUS]


# Commands

def do_search(args):
    chosen = args.places or list(PLACES)
    today, lists, down = datetime.date.today().isoformat(), [], []
    with ThreadPoolExecutor(len(chosen)) as pool:
        jobs = {name: pool.submit(PLACES[name], args.query, args.first, args.last, args.n) for name in chosen}
    print("For the search log in contexts/07_sources.md:")
    for name, job in jobs.items():
        try:
            total, items = job.result()
            lists.append(items)
            print(f"| {today} | {name} | {args.query} | {total} | |")
        except (Unreachable, KeyError, TypeError, ValueError, ElementTree.ParseError) as error:
            down.append(f"{name}: {error}")
    found = merge(lists)[:args.n]
    print(f"\n{len(found)} shown. These are leads: open each one before citing it.\n")
    for number, item in enumerate(found, 1):
        show(item, number)
    for line in down:
        print(f"\nNot searched, {line}")
    return 2 if down and not lists else 0


def bib_entries(text):
    """Entries of a .bib file as dicts. Handles nested braces and quoted values."""
    entries = []
    for head in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        if head.group(1).lower() in ("comment", "string", "preamble"):
            continue
        fields, at = {"key": head.group(2)}, head.end()
        while True:
            name = re.compile(r"\s*,?\s*([\w-]+)\s*=\s*").match(text, at)
            if not name:
                break
            at, depth, start = name.end(), 0, name.end()
            if text[at:at + 1] == '"':
                at = text.find('"', at + 1) + 1 or len(text)
            else:
                while at < len(text) and not (depth == 0 and text[at] in ",}"):
                    depth += {"{": 1, "}": -1}.get(text[at], 0)
                    at += 1
            value = text[start:at].strip().strip('"')
            fields[name.group(1).lower()] = re.sub(r"\s+", " ", re.sub(r"[{}]", "", value)).strip()
        entries.append(fields)
    return entries


def compare(claim, item):
    """Differences between what the bibliography says and what the registry says."""
    wrong = []
    if claim.get("title") and alike(claim["title"], item["title"]) < 0.85:
        wrong.append(f"title differs. Registry: {item['title']}")
    year = re.search(r"\d{4}", claim.get("year") or claim.get("date") or "")
    if year and item["year"] and abs(int(year.group()) - int(item["year"])) > 0:
        gap = abs(int(year.group()) - int(item["year"]))
        wrong.append(f"year differs. Registry: {item['year']}" + (" (may be online against print)" if gap == 1 else ""))
    if claim.get("author") and item["authors"]:
        first = plain(re.split(r"\s+and\s+", claim["author"])[0])
        if not set(plain(" ".join(item["authors"][0])).split()) & {w for w in first.split() if len(w) > 1}:
            wrong.append(f"first author differs. Registry: {' '.join(reversed(item['authors'][0])).strip()}")
    return wrong


def spoken_in(title, entry):
    """Share of the title's words found in a typed reference. 1 when all are there."""
    words, there = plain(title).split(), set(plain(entry).split())
    return sum(w in there for w in words) / len(words) if words else 0.0


def compare_entry(entry, item):
    """Like compare, for a reference typed as plain text."""
    wrong, title = [], re.sub(r"^(retracted|withdrawn)( article)?:\s*", "", item["title"], flags=re.I)
    main = re.split(r"[:?]\s", title)[0]
    if spoken_in(title, entry) < 0.8 and not (len(plain(main).split()) > 2 and spoken_in(main, entry) == 1):
        wrong.append(f"title differs. Registry: {item['title']}")
    years = re.findall(r"\b(?:19|20)\d\d\b", re.sub(r"(https?://|doi:?\s*|10\.)\S+", "", entry, flags=re.I))
    if years and item["year"] and str(item["year"]) not in years:
        near = any(abs(int(y) - int(item["year"])) == 1 for y in years)
        wrong.append(f"year differs. Registry: {item['year']}" + (" (may be online against print)" if near else ""))
    names = [w for w in plain(" ".join(item["authors"][0])).split() if len(w) > 1] if item["authors"] else []
    if names and not set(names) & set(plain(entry).split()):
        wrong.append(f"first author differs. Registry: {' '.join(reversed(item['authors'][0])).strip()}")
    return wrong


def check_entry(entry):
    """check_one for a reference typed as plain text."""
    label = entry if len(entry) <= 90 else entry[:87] + "..."
    doi = re.search(r"10\.\d{4,9}/[^\s,;]+|arxiv[:./]\S*\d{4}\.\d{4,5}", entry, re.I)
    if doi:
        _, status, item, lines = check_one({"doi": doi.group(), "key": label})
        wrong = compare_entry(entry, item) if item else []
        return label, "problem" if wrong else status, item, wrong + lines
    try:
        words = re.sub(r"https?://\S+|[\[\]()]", " ", entry)
        _, items = search_crossref(words[:400], None, None, 3)
    except Unreachable as error:
        return label, "unknown", None, [f"not checked, {error}"]
    close = [i for i in items if len(plain(i["title"]).split()) > 2 and not compare_entry(entry, i)]
    if close:
        return label, "unknown", close[0], warnings(close[0]) + [
            f"no DOI given. Likely https://doi.org/{close[0]['doi']}, confirm it"]
    return label, "unknown", None, ["no DOI, and no match in Crossref. Open the page itself: books, theses, "
                                    "reports, and local journals are often not registered"]


def check_one(claim):
    """(label, status, record, lines). Status: ok, problem, unknown."""
    doi = bare_id(claim.get("doi") or claim.get("url") or claim.get("eprint") or "")
    label = claim.get("key") or doi or claim.get("title", "?")
    try:
        if not doi:
            if not claim.get("title"):
                return label, "unknown", None, ["no DOI and no title to look for"]
            _, items = search_crossref(f"{claim['title']} {claim.get('author', '')}"[:300], None, None, 5)
            close = [i for i in items if alike(claim["title"], i["title"]) >= 0.9]
            if close:
                return label, "unknown", close[0], [f"no DOI given. Likely https://doi.org/{close[0]['doi']}, confirm it"]
            return label, "unknown", None, ["no DOI, and no close title in Crossref. Open the page itself: "
                                            "books, theses, and local journals are often not registered"]
        item = lookup(doi)
        if item is None:
            return label, "problem", None, [f"DOI {doi} is not registered at Crossref or DataCite. "
                                            f"Try https://doi.org/{doi}: if that fails too, the reference is wrong"]
        bad = warnings(item) + compare(claim, item)
        return label, "problem" if bad else "ok", item, bad + notes(item)
    except Unreachable as error:
        return label, "unknown", None, [f"not checked, {error}"]


def do_check(args):
    claims = [{"doi": text, "key": text} for text in args.ids]
    for path in args.bib:
        claims += bib_entries(Path(path).read_text(encoding="utf-8", errors="replace"))
    entries = []
    for path in args.draft:
        import citecheck
        found = citecheck.split_list(citecheck.read(Path(path)))[1]
        if not found:
            sys.exit(f"No reference list found in {path}. Expected a heading such as References or Daftar Pustaka.")
        entries += found
    if not claims and not entries:
        sys.exit("Give DOIs, --bib file.bib, or --draft file.docx")
    if len(claims) + len(entries) > 2:
        look_ahead([bare_id(c.get("doi") or c.get("url") or c.get("eprint") or "") for c in claims]
                   + [bare_id(m.group()) for e in entries if (m := re.search(r"10\.\d{4,9}/[^\s,;]+", e))])
    slow = sum(not re.search(r"10\.\d{4,9}/|arxiv", e, re.I) for e in entries)
    if slow > 5:
        print(f"{slow} references have no DOI and are searched by title, about {slow * 4} seconds.", file=sys.stderr, flush=True)
    with ThreadPoolExecutor(3) as pool:
        results = list(pool.map(check_one, claims)) + list(pool.map(check_entry, entries))
    words = {"ok": "OK", "problem": "PROBLEM", "unknown": "NOT CONFIRMED"}
    for label, status, item, lines in results:
        print(f"[{words[status]}] {label}")
        if item:
            print(f"   {item['title']}\n   {people(item)} | {item['year']} | {item['venue'] or item['publisher'] or 'no venue'}")
        for line in lines:
            print(f"   - {line}")
    count = {s: sum(r[1] == s for r in results) for s in words}
    print(f"\n{count['ok']} fine, {count['problem']} with a problem, {count['unknown']} not confirmed.")
    print("This shows the paper exists and matches. Whether it supports your sentence, only reading it shows.")
    return 1 if count["problem"] else 2 if count["unknown"] else 0


def file_name(item):
    first = plain(item["authors"][0][0]).replace(" ", "-") if item["authors"] else "unknown"
    return f"{first or 'unknown'}-{item['year'] or 'nd'}-{'-'.join(plain(item['title']).split()[:5])}.pdf"


def do_get(args):
    missed = 0
    for text in args.ids:
        doi = bare_id(text)
        if not doi:
            print(f"{text}: not a DOI or arXiv number")
            missed += 1
            continue
        try:
            item = lookup(doi)
            if item is None:
                raise LookupError("DOI is not registered")
            for line in warnings(item):
                print(f"!! {line}")
            links = []
            if doi.startswith("10.48550/arxiv."):
                links.append((f"https://arxiv.org/pdf/{doi.split('arxiv.')[1]}", "", "preprint"))
            else:
                data = fetch_json(openalex_url(f"/doi:{urllib.parse.quote(doi, safe='/')}")
                                  .replace("best_oa_location", "best_oa_location,locations")) or {}
                places = [data.get("best_oa_location")] + (data.get("locations") or [])
                for place in places:
                    if not place or not place.get("is_oa"):
                        continue
                    link = (place.get("pdf_url") or "", place.get("landing_page_url") or "",
                            VERSIONS.get(place.get("version"), "version not stated"))
                    if link not in links:
                        links.append(link)
                links.sort(key=lambda link: link[2] != "published version")
        except (Unreachable, LookupError) as error:
            print(f"{doi}: {error}")
            missed += 1
            continue
        print(f"{item['title']}\n   {people(item)} | {item['year']} | https://doi.org/{doi}")
        if not links:
            print("   No free copy found. Ask the user to fetch it through their library, then save it as")
            print(f"   {file_name(item)}")
            missed += 1
            continue
        for pdf, page, version in links:
            print(f"   free, {version}: {pdf or page}")
        if args.save and not save(item, [link for link in links if link[0]], Path(args.save)):
            print("   Could not download it by script. Open a link above in a browser.")
            missed += 1
    return 1 if missed else 0


def save(item, links, folder):
    target = folder / file_name(item)
    if target.exists():
        print(f"   already there: {target}")
        return True
    for link, _, version in links:
        if not link.lower().startswith(("https://", "http://")):
            continue
        try:
            reply = fetch(link, "application/pdf", MAX_PDF)
        except Unreachable:
            continue
        if reply and reply[0][:1024].lstrip().startswith(b"%PDF") and len(reply[0]) <= MAX_PDF:
            folder.mkdir(parents=True, exist_ok=True)
            target.write_bytes(reply[0])
            print(f"   saved, {version}: {target}")
            if version != "published version":
                print("   Page numbers and wording can differ from the published article. Check before quoting.")
            return True
    return False


BIB_TYPES = {"journal-article": "article", "article": "article", "proceedings-article": "inproceedings", "book": "book",
             "monograph": "book", "book-chapter": "incollection", "dissertation": "phdthesis", "report": "techreport"}
RIS_TYPES = {"article": "JOUR", "inproceedings": "CPAPER", "book": "BOOK", "incollection": "CHAP", "phdthesis": "THES",
             "techreport": "RPRT", "misc": "GEN"}


def key_for(item, taken):
    word = next((w for w in plain(item["title"]).split() if len(w) > 3), "untitled")
    first = plain(item["authors"][0][0]).replace(" ", "") if item["authors"] else "anon"
    base = key = f"{first}{item['year'] or 'nd'}{word}"
    suffix = ord("b")
    while key in taken:
        key, suffix = base + chr(suffix), suffix + 1
    return key


def as_bib(item, key):
    kind = BIB_TYPES.get(item["type"], "misc")
    names = " and ".join(f"{family}, {given}" if given else f"{{{family}}}" for family, given in item["authors"])
    venue = {"article": "journal", "inproceedings": "booktitle", "incollection": "booktitle"}.get(kind, "howpublished")
    fields = [("title", f"{{{item['title']}}}"), ("author", names), ("year", item["year"]), (venue, item["venue"]),
              ("volume", item["volume"]), ("number", item["issue"]), ("pages", item["pages"].replace("-", "--")),
              ("publisher", item["publisher"]), ("doi", item["doi"])]
    body = ",\n".join(f"  {name} = {{{str(value).replace('&', chr(92) + '&') if name != 'doi' else value}}}"
                      for name, value in fields if value)
    return f"@{kind}{{{key},\n{body}\n}}\n"


def as_ris(item):
    kind = BIB_TYPES.get(item["type"], "misc")
    lines = [("TY", RIS_TYPES[kind])] + [("AU", ", ".join(filter(None, a))) for a in item["authors"]]
    first, _, last = item["pages"].partition("-")
    lines += [("TI", item["title"]), ("PY", item["year"]), ("T2", item["venue"]), ("VL", item["volume"]), ("IS", item["issue"]),
              ("SP", first), ("EP", last), ("PB", item["publisher"]), ("DO", item["doi"])]
    return "\n".join(f"{tag}  - {value}" for tag, value in lines if value) + "\nER  - \n"


def do_export(args):
    target = Path(args.to)
    if target.suffix.lower() not in (".bib", ".ris"):
        sys.exit("--to needs a file ending in .bib or .ris")
    old = target.read_text(encoding="utf-8") if target.exists() else ""
    there = {doi.lower() for doi in re.findall(r"(?:doi\s*=\s*[{\"]|^DO  - )\s*([^}\"\n]+)", old, re.M | re.I)}
    taken, added, failed = set(re.findall(r"@\w+\{([^,\s]+)", old)), [], 0
    for text in args.ids:
        doi = bare_id(text)
        if doi and doi in there:
            print(f"already in the file: {doi}")
            continue
        try:
            item = lookup(doi) if doi else None
        except Unreachable as error:
            print(f"not added, {error}: {text}")
            failed += 1
            continue
        if item is None:
            print(f"not added, unknown DOI: {text}")
            failed += 1
            continue
        for line in warnings(item):
            print(f"!! {doi}: {line}")
        key = key_for(item, taken)
        taken.add(key)
        there.add(doi)
        added.append(as_bib(item, key) if target.suffix.lower() == ".bib" else as_ris(item))
        print(f"added {key}: {item['title']}")
    if added:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("a", encoding="utf-8", newline="\n") as out:
            out.write(("\n" if old else "") + "\n".join(added))
    print(f"{len(added)} added to {target}")
    return 1 if failed else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="look in several places at once")
    search.add_argument("query")
    search.add_argument("--from", dest="first", type=int, help="oldest year")
    search.add_argument("--to", dest="last", type=int, help="newest year")
    search.add_argument("--n", type=int, default=10, help="how many to show")
    search.add_argument("--places", nargs="+", choices=list(PLACES))
    search.set_defaults(run=do_search)
    check = commands.add_parser("check", help="does it exist, does it match, is it retracted")
    check.add_argument("ids", nargs="*", help="DOI, DOI link, or arXiv number")
    check.add_argument("--bib", nargs="+", default=[], help=".bib files to compare")
    check.add_argument("--draft", nargs="+", default=[], help=".docx, .md, .txt, or .tex with a reference list")
    check.set_defaults(run=do_check)
    get = commands.add_parser("get", help="find a legal free copy")
    get.add_argument("ids", nargs="+")
    get.add_argument("--save", metavar="FOLDER", help="download the PDF here")
    get.set_defaults(run=do_get)
    export = commands.add_parser("export", help="add to a .bib or .ris file")
    export.add_argument("ids", nargs="+")
    export.add_argument("--to", required=True)
    export.set_defaults(run=do_export)
    args = parser.parse_args()
    sys.exit(args.run(args))


if __name__ == "__main__":
    main()
