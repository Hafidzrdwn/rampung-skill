# AGENTS.md: rules for this project

<One sentence: what this project is, for whom, and by when.>

This project is run with the `rampung` skill. When asked to start, continue, or work on it, load that skill. If it is not installed, the rules below are enough.

Rules live here and change only when the user asks. Facts live in `contexts/` and are updated as they change.

## Start of every session

1. Read `contexts/00_index.md` and the top entry of `contexts/05_log.md`.
2. Read further only what the task needs:

| Task | Read |
|---|---|
| <for example, change the data model> | <file and section> |
| <for example, write a chapter> | <file and section> |

## Language

Talk with the user in <language>. Deliverables are in <language>. Code identifiers are in <language>.

## Order of authority

The user's explicit instruction, then <official brief or guide>, then <PRD, tech spec, design>, then this file. Honesty and safety are never traded away. When two sources disagree, stop and ask.

## Directory rules

| Place | Holds | Treatment |
|---|---|---|
| <raw data, evidence, guides> | <what> | Read only |
| <work folder> | <what> | Change within the task |
| `contexts/` | Project memory | Update without asking |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Rules | Only when the user asks |

## Rules of this project

1. <The three to ten rules that are specific to this work and that a newcomer would break. Each with its reason.>

## Ask before

Deleting or overwriting, installing, spending, publishing or deploying, changing <the parts that are fixed>. Collect questions in one round, with options and a recommendation.

## Commands

```
<command>   # <what it is for>
```

## Git

Mode: <none, manual, message only, semi, auto, or custom list>. Always ask before force push, history changes, deleting branches, pushing or merging to the main branch, and changing visibility.

## Done means

1. <Acceptance for this project>
2. It was run or rendered, and the result was looked at.
3. `contexts/` lets another model continue without asking again.
4. The report says what was not checked and which assumptions were taken.
