# Research and sources

A reference is a promise that the reader can open it and find what you said. Every entry in a bibliography has been opened and matched.

## Ask first

1. Are sources needed, and how many? Does a guide set a minimum?
2. Do they already have files, a library, or a list to start from?
3. What counts: journal article, proceedings, systematic review, book, thesis, standard, official statistics, news, blog
4. Oldest year allowed, for journals and for books separately
5. Quality mark required, such as Scopus, Web of Science, SINTA, or peer review only
6. Languages and regions
7. Citation style, and whether they use Zotero, Mendeley, EndNote, or type references by hand
8. Should you search, or will they supply everything?

If the guide answers some of these, show it and confirm.

## Search

1. Turn the question into concepts, synonyms, and terms in both the local language and English.
2. Search several places. Useful starting points: Google Scholar, Crossref, OpenAlex, Semantic Scholar, DOAJ, PubMed, arXiv, IEEE Xplore, publisher sites, and for Indonesia Garuda, SINTA, Neliti, and university repositories. For facts and figures: statistics offices, ministries, standards bodies, company filings.
3. Follow good papers backward through their references and forward through who cited them.
4. Record queries, dates, and counts. A systematic review also needs inclusion and exclusion criteria set before screening, and a flow of how many were kept at each step.

**Start with the script** when Python and a connection are available:

```
python scripts/papers.py search "<words>" --from 2021 --n 15
```

It asks Crossref, OpenAlex, arXiv, and DOAJ at once, joins doubles, and prints the rows for the search log. Run it again with synonyms and in the other language. The search words, and any entries you check, go to those services, so leave out names and confidential details. Relevance ranking is rough: read titles and abstracts, and drop what does not fit.

It does not cover Google Scholar, Scopus, Web of Science, SINTA, or Garuda. Reach those with web search, a scholarly connector, or a browser. If a site refuses automated access, give the user the link and the query.

## Check each source

| Check | How |
|---|---|
| It exists | Open the page. Resolve the DOI at `https://doi.org/...` and compare title, authors, year, journal |
| It says so | Read the relevant part, and note the page or section that supports your claim |
| It is sound | Method fits the claim, sample and limits considered, not retracted, publisher not predatory |
| It is allowed | Matches year, type, and index rules. Confirm an index status on the index's own site |
| It is primary | Prefer the original over someone quoting it |

The first three rows have a quick pass: `python scripts/papers.py check <doi> ...`, `check --bib refs.bib`, or `check --draft thesis.docx`, which reads the reference list in the draft itself. It finds DOIs that do not exist, titles, authors, or years that do not match, and retractions. Run it on every list that came from the user, another AI, or an old draft, before building on it. Read its three answers exactly:

- **OK:** the paper exists and matches. Whether it supports the sentence still takes reading.
- **Problem:** show the user what differs. Correct the entry from the source page, or replace the source.
- **Not confirmed:** nobody has checked it yet. Books, theses, and many local journals have no DOI, so open the page itself.

When you report on a list, give every entry one of these: opened, matched in the registry, problem, or not checked. An entry that only looks right from memory is not checked. Without a connection that can be all of them, so say so first and hand over the command or the links.

A search summary, a citation inside another paper, or your own memory is a lead, not a source.

## Getting the full text

Download open-access copies: publisher open access, institutional repository, preprint, author page. `python scripts/papers.py get <doi> --save references` lists the legal free copies and saves one under the right name. If it is a preprint, quote and give page numbers only after comparing with the published version. For paid material, give the user the exact title, DOI, and link, and ask them to fetch it through their library or access, then put it in `references/`. Do not go around a paywall. Until the full text is read, mark the entry "abstract only" and keep it out of the bibliography.

Save files as `references/<firstauthor>-<year>-<short-title>.pdf`.

## Keep the register

`contexts/07_sources.md` has one row per source: key, full reference, DOI or link, date opened, type, index, what it supports, page, status (used, read, abstract only, rejected and why). While writing, each claim that needs support points to a key in the register. At the end, everything cited is in the bibliography and everything in the bibliography is cited: run `python scripts/citecheck.py <draft>`, with `--bib` for LaTeX, and settle each line it prints. Footnote styles are checked by hand.

To compare sources and find the gap, continue with the matrix in `research.md`.

## Citing

- Follow the guide's style. If none is given, ask. Do not guess details that the source page does not show.
- With a citation manager: produce a `.bib` or `.ris` file for import with `python scripts/papers.py export <doi> ... --to references/refs.bib`, check capital letters in the titles, and mark citation points clearly in the draft. Live citation fields in Word must be inserted by the user's plugin unless you have a tool that does it, so say which one you delivered.
- Paraphrase in the document's own language. Quote only when the wording itself matters, with the page number.
- Figures and tables taken from elsewhere carry their source, and need permission when published.
- If evidence is thin or divided, write that. A gap found honestly can be the contribution.

## Hand over

Report how many sources were found, opened, used, and rejected, what could not be reached, and which claims still lack support.
