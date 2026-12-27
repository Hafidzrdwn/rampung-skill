# Project memory: contexts/

`contexts/` is the project's only memory. Users switch models and tools, so notes kept in a tool's private memory are lost to the next one. If it is not written here, treat it as gone.

Rules live in `AGENTS.md`. Facts live in `contexts/`. A rule changes only when the user asks. A fact is updated whenever it changes.

## The files

| File | Holds | Create |
|---|---|---|
| `00_index.md` | Status, task board, open questions, list of the other files | Always |
| `01_people.md` | User, team, roles, plan, preferences, corrections | Always |
| `02_project.md` | Goal, scope, audience, deadline, rules from outside, environment | Always |
| `03_map.md` | What each folder and important file is for, where key information sits, tools available | Always |
| `04_decisions.md` | Numbered decisions with reasons | Always |
| `05_log.md` | One entry per session | Always |
| `06_guidance.md` | Words of a lecturer, client, or committee, quoted | When such a person exists |
| `07_sources.md` | Every source checked and what it supports | When anything is cited |

Add another file only when nothing here fits, then list it in the index. Templates are in `assets/templates/contexts/`.

## Resume

For "continue", "lanjut", or any request in a folder that has an index:

1. Read `00_index.md` and the top entry of `05_log.md`. Do not repeat onboarding.
2. Check that the notes still match reality: does the last changed file exist, did anything change since (git status or file dates)? If they differ, trust the files, say what moved, and correct the notes.
3. Open other context files only as the task needs them.
4. Tell the user in two or three lines: where the project stands, what is next, what is waiting for them. Then start, or ask if the next step needs their decision.

If the last session stopped in the middle, finish or undo that piece before starting something new.

**A memory in another layout** (other file names, order, or rules, for example from an earlier workflow): use it as it is. Match its files to the table above in your head, follow its own writing rules, and suggest only the pieces that are missing. Reshape it only when the user asks.

## When to write

| Event | Write to |
|---|---|
| A task ends, or a session is about to stop | `05_log.md`, and `00_index.md` if the status changed |
| The user states a fact or changes one | `02_project.md` or `01_people.md`, right away |
| The user corrects you | "Corrections" in `01_people.md`, as a rule you can follow next time |
| A choice is made that a later model might question | `04_decisions.md` |
| Someone with authority gives direction | `06_guidance.md`, quoted, with your reading of it marked as a reading |
| You find where something important is | `03_map.md` |

Save progress before a long or risky step, so a cut-off session loses little.

## How to write

1. Give every fact its origin: "from the user, 2026-01-31", a file and page, or the command that produced it. Mark guesses "(guess)" and gaps "(unknown)".
2. Keep each fact in one file. Others point to it.
3. Update in place and note the old value: "(updated 2026-01-31, was ...)".
4. A replaced decision stays, marked "replaced by D-014".
5. Summarize and point to the source. Never paste long documents.
6. Leave out secrets. Name the variable, not its value.

**Limits keep it cheap to read:** status in the index up to 15 lines, a log entry up to 10 lines, newest on top. When `05_log.md` passes 200 lines, move the oldest entries to `contexts/archive/`.

Log entry:

```
### YYYY-MM-DD | <task> | <model or tool>
- Done: <result that matters>
- Files: <created or changed>
- Checked: <passed, partly, or not yet> (<how>)
- Next: <next step, or exactly where it stopped>
```

Decision:

```
### D-001: <the decision in one sentence>
- Status: active | proposed | replaced by D-xxx
- Why now: <what raised the question>
- Options: <what was considered>
- Reason: <brief, data, test result, or the user's preference>
```

## When the user changes their mind

1. Say what the change touches: files, finished work, deadline, other decisions.
2. Offer the choices, including keeping part of the old direction.
3. After the yes, update the spec or `02_project.md` and add a decision. Then change the work.

A bug fix that keeps the agreed behavior skips this and goes straight to the fix.

## Teams

- `00_index.md` carries an ownership table: part, owner, state. Work inside the current user's parts. For someone else's part, report findings and ask first.
- Put the person's name in the log entry title.
- Two people editing `contexts/` at once causes conflicts. Agree on one keeper, or let each person log to `contexts/log/<name>.md`.
- Before work leaves the folder (shared drive, repository, submission), check that it does not depend on anyone's private paths or settings.

## Handing over to another model

The index and the top log entry must be enough. Before stopping, read them as if you knew nothing: can you tell the goal, the state, the next action, and the limits? If not, fix them.
