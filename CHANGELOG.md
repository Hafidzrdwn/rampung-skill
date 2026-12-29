# Changelog

Format: [Keep a Changelog](https://keepachangelog.com). Versions follow [Semantic Versioning](https://semver.org).

## [0.3.0] - 2026-12-30

### Added
- Fiction module: structure is chosen with the user before any prose, and drafts are checked for structure before sentences. Based on the StoryScope study, notes in `docs/research/storyscope.md`
- Test scenario `short-story`
- Documentation site in English and Indonesian (`docs/index.html`)
- Install and update with `npx skills`

### Changed
- Fiction moved out of the content module, and the narrative style no longer asks for detail through the senses

### Fixed
- README named version 0.1.0 and a `.skill` file that was never released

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
