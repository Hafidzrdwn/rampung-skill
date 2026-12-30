# Changelog

Format: [Keep a Changelog](https://keepachangelog.com). Versions follow [Semantic Versioning](https://semver.org).

## [0.3.0] - 2026-12-30

### Added
- Fiction module: structure is chosen with the user before any prose, and drafts are checked for structure before sentences. Based on the StoryScope study, notes in `docs/research/storyscope.md`
- `scripts/papers.py`: searches Crossref, OpenAlex, arXiv, and DOAJ, checks that references exist, match, and are not retracted (from DOIs, a `.bib`, or the list inside a draft), gets legal free PDFs, exports `.bib` and `.ris`
- `scripts/citecheck.py`: matches citations and reference list both ways, in Word, Markdown, text, and LaTeX
- Research module: question, literature matrix, design, sample, instruments, statistics, qualitative analysis, ethics
- Revision module: sorting notes from supervisors and reviewers, contradictions, the response document
- Operations module: pipeline, secrets, threat model, rollback, monitoring, incidents, backup. Based on official guidance, not yet proven on a finished project
- Test scenarios `short-story`, `reference-check`, and `revision-notes`, and offline tests for the two new scripts in `tests/`
- Documentation site in English and Indonesian (`docs/index.html`)
- Install and update with `npx skills`

### Changed
- The description now names one-off work and Indonesian wording, so the skill is picked up without its name more often. Measurements in `docs/testing.md`
- Plans that change existing files start with a restore point, and a resumed session opens with the project's position
- Every entry of a checked reference list gets a status: opened, matched, problem, or not checked
- Fiction moved out of the content module, and the narrative style no longer asks for detail through the senses

### Fixed
- README named version 0.1.0 and a `.skill` file that was never released

### Known limits
- Google Scholar, Scopus, Web of Science, SINTA, and Garuda are not covered by the paper script
- Footnote citations are not read by `citecheck.py`
- Not yet tried end to end on Antigravity and Codex

## [0.2.0] - 2026-12-27

### Added
- Diagram module: choosing the diagram by its question, choosing the tool with the user, rules per notation
- 16 diagram starters, rendered on Mermaid 11, 12, and 13 (the native use case starter needs 12 or later)
- `scripts/diagram.py`, renders locally with Mermaid, Graphviz, PlantUML, or D2
- Test scenario `erd-from-schema`

### Changed
- New name: rampung, formerly mandor

## [0.1.0] - 2026-12-27

### Added
- Core skill: language rule, three lanes (Quick, Full, Resume), ten house rules, work loop, crew, routing table
- 19 modules, from onboarding and project memory to software, sources, writing, documents, slides, content, competitions, and office work
- 20 templates for agent files, `contexts/`, and `docs/`
- Helper scripts: `scan.py`, `readref.py`, `textcheck.py`
- Six test scenarios in `skills/rampung/evals/`
- README in English and Indonesian

### Known limits
- Not yet tried end to end on Antigravity and Codex
- Fields marked *Docs* in `fields.md` have no project behind them yet
