"""Match the citations in a draft with its reference list, both ways.

python citecheck.py thesis.docx
python citecheck.py paper.tex --bib refs.bib
python citecheck.py chapter2.md --list references.md     when the list is in another file

Reads .docx, .md, .txt, .tex. Standard library only. Understands [1], [2, 4-6], (Name, 2020),
Name et al. (2020), Name dkk. (2020), \\cite{key}, and [@key]. Footnote citations are not read.
It lists candidates, and the writer decides.

Exit code: 0 everything matches, 1 something does not, 2 the list or the citations were not found.
"""
import argparse
import re
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree

WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
HEADING = re.compile(r"^[#*\s\d.]*(references|reference list|bibliography|works cited|literature cited|"
                     r"daftar pustaka|daftar rujukan|daftar referensi|referensi)[*:\s]*$", re.I)
AFTER = re.compile(r"^[#*\s]*(appendix|appendices|lampiran|biodata|curriculum vitae|riwayat hidup)\b.{0,60}$", re.I)
YEAR = r"(?:1[89]\d\d|20\d\d)[a-z]?"
CAP = r"[A-ZÀ-ÖØ-Þ][\w'’\-À-ÿ]*"
ALSO = r"(?:\s+(?:et al\.?|dkk\.?|and others))"
NARRATIVE = re.compile(rf"({CAP}(?:(?:\s+|,\s+|\s*&\s*|\s+(?:and|dan)\s+){CAP}){{0,5}}{ALSO}?),?\s*[(\[]({YEAR}(?:\s*,\s*{YEAR})*)(?:[,:]\s*[^)\]]*)?[)\]]")
NOT_NAMES = set("""januari februari maret april mei juni juli agustus september oktober november desember january february
march may june july august october december tahun pada tabel gambar table figure versi version semester angkatan periode
edisi edition bab chapter in on the di dari menurut according to dan and""".split())


def read(path):
    """Paragraphs as strings."""
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as archive:
            body = ElementTree.fromstring(archive.read("word/document.xml"))
        return ["".join(n.text or "" if n.tag == f"{WORD}t" else " " for n in p.iter() if n.tag in (f"{WORD}t", f"{WORD}tab", f"{WORD}br"))
                for p in body.iter(f"{WORD}p")]
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".tex":
        text = re.sub(r"(?<!\\)%.*", "", text)
    return text.splitlines()


def plain(text):
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()


def split_list(lines):
    """(text before the list, entries). The last matching heading wins, since a table of contents also names it."""
    starts = [n for n, line in enumerate(lines) if HEADING.match(line.strip())]
    if not starts:
        return lines, None
    start = starts[-1]
    end = next((n for n in range(start + 1, len(lines)) if AFTER.match(lines[n].strip())), len(lines))
    return lines[:start] + lines[end:], entries_from(lines[start + 1:end])


def entries_from(lines):
    marked = re.compile(r"^\s*(?:\[\d+\]|\d+[.)]\s|[-*]\s)")
    blocks, wrapped = [], False
    for before, line in zip([""] + lines, lines):
        if not line.strip():
            continue
        new = not before.strip() or marked.match(line) or not blocks
        if new:
            blocks.append([line.strip()])
        else:
            blocks[-1].append(line.strip())
            wrapped = True
    # One entry per line, without blank lines between them: each line carries its own year
    if wrapped and not any(marked.match(b[0]) for b in blocks):
        flat = [l for b in blocks for l in b]
        if sum(bool(re.search(YEAR, l)) for l in flat) > 0.7 * len(flat):
            return flat
    return [" ".join(b) for b in blocks]


def numbers_in(text):
    """Numeric citations in order: [1], [2, 4-6], [1]-[3]."""
    text = re.sub(r"\[(\d{1,3})\]\s*[-–]\s*\[(\d{1,3})\]", r"[\1-\2]", text)
    found = []
    for match in re.finditer(r"(?<![\w\]])\[(\d{1,3}(?:\s*[-–,;]\s*\d{1,3})*)(?:,\s*(?:p|pp|hlm|hal)\.?[^\]]*)?\](?!\()", text):
        for part in re.split(r"[,;]", match.group(1)):
            ends = [int(n) for n in re.findall(r"\d+", part)]
            found += range(ends[0], ends[-1] + 1) if ends[-1] - ends[0] < 100 else ends
    return found


def tidy(name):
    name = re.sub(r"\[[^\]]*\]", "", name)
    name = re.sub(r"^(?:(?:see also|see|e\.g\.|cf\.|lihat|misalnya|dalam|as cited in|menurut|according to|in|and|dan)[,\s]+)+", "", name.strip(), flags=re.I)
    words = name.split()
    while words and plain(words[0]).strip(".,") in NOT_NAMES:
        words.pop(0)
    return " ".join(words).strip(" ,.&")


def names_in(text):
    """Author and year citations: list of (name as written, year)."""
    found = []
    for match in re.finditer(r"[(\[]([^()\[\]]*(?:\[[^\]]*\][^()\[\]]*)?)[)\]]", text):
        inside = match.group(1)
        if not re.search(YEAR, inside):
            continue
        for part in inside.split(";"):
            years = re.findall(rf"\b{YEAR}\b", part)
            if not years:
                continue
            name = tidy(part[:part.index(years[0])])
            if re.match(rf"{CAP}", name) and len(name) < 90 and plain(name).split()[-1] not in NOT_NAMES and not re.search(r"\d", name):
                found += [(name, y) for y in years]
    for match in NARRATIVE.finditer(text):
        name = tidy(match.group(1))
        if name:
            found += [(name, y) for y in re.findall(YEAR, match.group(2))]
    once = {}
    for name, year in found:
        once.setdefault((plain(re.sub(r"\s*(?:&|\band\b|\bdan\b)\s*", " & ", name)), year), (name, year))
    return list(once.values())


def first_author(name):
    """Words that must appear among the authors of the entry."""
    name = re.split(rf"{ALSO}|\s*&\s*|\s+and\s+|\s+dan\s+|,", name)[0]
    return [w for w in re.findall(r"[a-z0-9]+", plain(name)) if len(w) > 1]


def match_names(cites, entries):
    """(citations without an entry, entries without a citation, citations that fit several entries)."""
    parts = []
    for entry in entries:
        year = re.search(rf"\b{YEAR}\b", entry)
        head = entry[:year.start()] if year and year.start() > 3 else entry[:160]
        parts.append((set(re.findall(r"[a-z0-9]+", plain(head))), set(re.findall(rf"\b{YEAR}\b", entry))))
    used, missing, several = set(), [], []
    for name, year in cites:
        words = first_author(name)
        hits = [n for n, (heads, years) in enumerate(parts) if year in years and words
                and (set(words) <= heads or words[-1] in heads)]
        if not hits:
            missing.append(f"({name}, {year})")
        elif len(hits) > 1:
            leading = [n for n in hits if words[-1] in re.findall(r"[a-z0-9]+", plain(entries[n]))[:len(words) + 1]]
            hits = leading or hits
            if len(hits) > 1:
                several.append(f"({name}, {year}) fits entries {', '.join(str(n + 1) for n in hits)}")
        used.update(hits)
    return missing, [n for n in range(len(entries)) if n not in used], several


def twins(entries):
    seen, pairs = {}, []
    for number, entry in enumerate(entries, 1):
        doi = re.search(r"10\.\d{4,9}/[^\s,;}]+", entry)
        key = doi.group().lower().rstrip(".") if doi else re.sub(r"[^a-z0-9]", "", plain(re.sub(r"^\W*\d+\W+", "", entry)))[:90]
        if key in seen:
            pairs.append(f"entries {seen[key]} and {number} look the same")
        seen.setdefault(key, number)
    return pairs


def report(title, items):
    print(f"\n## {title}: {len(items)}")
    for item in items:
        print(f"- {item}")
    return len(items)


def short(entry):
    return entry if len(entry) <= 130 else entry[:127] + "..."


def check_keys(text, bib_paths):
    cites = []
    for match in re.finditer(r"\\(?:no)?[a-zA-Z]*cite[a-zA-Z]*\*?(?:\[[^\]]*\]){0,2}\{([^}]+)\}", text):
        cites += [k.strip() for k in match.group(1).split(",")]
    for match in re.finditer(r"(?<![\w.])@([\w][\w:.#$%&+?<>~/-]*)", text):
        cites.append(match.group(1).rstrip(".,:;?"))
    keys = []
    for path in bib_paths:
        source = Path(path).read_text(encoding="utf-8", errors="replace")
        keys += [k for kind, k in re.findall(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", source) if kind.lower() not in ("comment", "string", "preamble")]
    print(f"{len(set(cites))} keys cited, {len(keys)} entries in the .bib")
    if not cites or not keys:
        return 2
    if "*" in cites:
        print(r"\nocite{*} prints every entry, so unused ones are not reported.")
    bad = report("Cited, not in the .bib", sorted(set(cites) - set(keys) - {"*"}))
    bad += report("In the .bib, never cited", [] if "*" in cites else sorted(set(keys) - set(cites)))
    bad += report("Key used twice", sorted({k for k in keys if keys.count(k) > 1}))
    return 1 if bad else 0


def check_text(body, entries):
    text = "\n".join(body)
    numeric, named = numbers_in(text), names_in(text)
    if not numeric and not named:
        print("No citations recognised. Footnote styles need a check by hand.")
        return 2
    if len(set(numeric)) >= len(named):
        print(f"Numeric style: {len(set(numeric))} numbers cited, {len(entries)} entries")
        printed = [re.match(r"\s*(?:\[(\d+)\]|(\d+)[.)]\s)", e) for e in entries]
        if all(printed):
            labels = [int(m.group(1) or m.group(2)) for m in printed]
        else:
            labels = list(range(1, len(entries) + 1))
            print("The list has no printed numbers (Word numbers it by itself), so entries are counted in order.")
        bad = report("Cited, not in the list", [f"[{n}]" for n in sorted(set(numeric) - set(labels))])
        bad += report("In the list, never cited", [f"[{n}] {short(e)}" for n, e in zip(labels, entries) if n not in numeric])
        first = list(dict.fromkeys(numeric))
        if first != sorted(first):
            place = next(i for i, (a, b) in enumerate(zip(first, sorted(first))) if a != b)
            print(f"\nNumbers do not appear in order of first use: [{first[place]}] comes before [{sorted(first)[place]}]. "
                  "IEEE and Vancouver number by first use, some other styles by alphabet.")
    else:
        print(f"Author and year style: {len(named)} citations, {len(entries)} entries")
        missing, unused, several = match_names(named, entries)
        bad = report("Cited, not in the list", missing)
        bad += report("In the list, never cited", [f"{n + 1}. {short(entries[n])}" for n in unused])
        if several:
            report("Fits more than one entry, add a letter such as 2020a", several)
    bad += report("Listed twice", twins(entries))
    return 1 if bad else 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", help="the draft, in one or more files")
    parser.add_argument("--bib", nargs="+", default=[], help=".bib files, for LaTeX or Pandoc keys")
    parser.add_argument("--list", dest="listing", help="file that holds only the reference list")
    args = parser.parse_args()

    lines = []
    for name in args.files:
        path = Path(name)
        if not path.is_file():
            sys.exit(f"File not found: {path}")
        if path.suffix.lower() not in (".docx", ".md", ".txt", ".tex"):
            sys.exit("Supported: .docx, .md, .txt, .tex")
        lines += read(path) + [""]

    if args.bib:
        code = check_keys("\n".join(lines), args.bib)
    else:
        body, entries = split_list(lines)
        if args.listing:
            other = read(Path(args.listing))
            entries = split_list(other)[1] or entries_from(other)
        if not entries:
            print("No reference list found. Expected a heading such as References or Daftar Pustaka, or use --list or --bib.")
            sys.exit(2)
        code = check_text(body, entries)
    print("\nA match means the entry is there. It does not show that the source says what the sentence claims.")
    sys.exit(code)


if __name__ == "__main__":
    main()
