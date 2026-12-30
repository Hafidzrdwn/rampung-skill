# rampung

**An AI crew that runs your work from folder to finish. You direct, it does the rest of the asking.**

[Documentation](https://rampung.hafidzrdwn.dev/?lang=en) | [Bahasa Indonesia](README.id.md)

*Rampung* is Indonesian for finished, all wrapped up. Install this skill, open a folder, and type one sentence:

> read this folder and start the project

The agent surveys the folder, asks only what it could not find out, suggests a plan, puts the right specialist on each task, checks the work, and keeps notes in your project. Switch from Claude to Gemini to GPT tomorrow, type "continue", and the next one picks up where the last one stopped.

## What it covers

| Area | Examples |
|---|---|
| Software and data | Web, mobile, PWA, API, going live and monitoring, data analysis, machine learning, data warehouse, game, ERP, UI/UX |
| Academic | Thesis, papers, coursework, finding and checking sources, method and statistics, revisions, defense slides |
| Learning and teaching | Study plans, quizzes, question sets, modules, books |
| Content and fiction | Captions, copy, blogs, short stories, novels, scripts, video briefs |
| Diagrams | Flowchart, swimlane, BPMN, use case, sequence, ERD, DFD, architecture, star schema, Gantt, fishbone |
| Presentations | Pitches, seminars, demos, talks, business reviews |
| Competitions | Business case, business plan, web, UI/UX, data |
| Office and events | Letters, SOPs, minutes, proposals, event reports, CVs |

It works on an empty folder, a half-done project, inherited work, or something finished that needs improving. Small requests skip the ceremony.

## Install

With Node.js 22.20 or newer and Git installed, run:

```
npx skills add Hafidzrdwn/rampung-skill -g
```

Leave out `-g` to install it in the current project only. Update later with `npx skills update rampung`.

To pick the tool yourself, add `-a` with its name: `claude-code`, `antigravity-cli` (Antigravity app and CLI), `antigravity` (Antigravity IDE), or `codex`.

### By hand

The skill is the folder `skills/rampung`. Copy that whole folder to the place your tool looks in.

| Tool | All your projects | One project |
|---|---|---|
| Claude Code | `~/.claude/skills/rampung` | `.claude/skills/rampung` |
| Claude app | Compress `skills/rampung` into a ZIP and upload it where you manage skills | |
| Antigravity app and CLI | `~/.agents/skills/rampung` | `.agents/skills/rampung` |
| Antigravity IDE | `~/.gemini/config/skills/rampung` | `.agents/skills/rampung` |
| Codex | `~/.agents/skills/rampung` | `.agents/skills/rampung` |

On Windows, `~` is `C:\Users\<you>`. Locations follow each tool's documentation in December 2026.

## Start

| Tool | Type |
|---|---|
| Claude Code, Antigravity | `/rampung read this folder and start` |
| Codex | `$rampung read this folder and start` |

Claude and Antigravity can also pick the skill up from a plain sentence. Recent Codex CLI versions show the model only skill names, so call it by name there.

Later, in any new chat: `continue`.

## How it behaves

- **You decide.** Choices come as options with a recommendation and a reason.
- **It looks before it asks.** What the folder already says is confirmed, not asked again.
- **It proves claims.** "Works" means it was run. Sources are opened. Numbers come from files.
- **It asks before** deleting, installing, spending, or publishing.
- **It answers in your language,** and so does the work.
- **It stays small.** The core is about 2,500 tokens. The rest loads only when a task needs it.

## What appears in your project

Only what you approve. For work that spans several sessions, usually `AGENTS.md`, short `CLAUDE.md` and `GEMINI.md` pointers, and a `contexts/` folder with status, facts, decisions, and a session log. Larger work can add requirements, specs, a design system, or a test plan.

`contexts/01_people.md` can hold names. If your repository is public, keep it out. Rampung will ask.

## How proven is it?

Version 0.3.0 is an early release. Web, data, data warehouse, audit, and academic report workflows are distilled from finished projects. Other fields, marked *Docs* in [fields.md](skills/rampung/references/fields.md), rest on common practice and official documentation. Reports from real use are the most helpful contribution.

Rampung follows the rules of your school, employer, or competition about AI. It helps you disclose when that is required, and it will not answer a timed exam for you.

## Requirements

An agent that can open a folder. The helper scripts need Python 3.9 or newer and are optional. The one that finds and checks papers sends your search words, DOIs, and reference entries to public services such as Crossref and OpenAlex, with no account needed. Reading PDF, Word, or PowerPoint in parts uses `pymupdf`, `python-docx`, and `python-pptx`, installed only with your permission. Diagrams are Mermaid text by default, or any tool you prefer. Turning them into images needs a renderer, which Rampung asks about first.

## Contributing and testing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/testing.md](docs/testing.md).

## License

[MIT](LICENSE)
