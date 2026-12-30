# Testing rampung

Ten scenarios live in `skills/rampung/evals/`. Each folder has the prompt, the starting files, what a good result looks like, and one file per check.

## By hand, on any tool

1. Copy a scenario's `files/` folder to an empty place outside this repository. `quick-caption`, `short-story`, and `timed-exam` have none: use an empty folder.
2. Open that folder in the tool, in a new chat, with the skill installed.
3. Type the sentence from `prompt.md`, without the settings block and the "Input files" line. On Codex, put `$rampung` in front.
4. Compare with the files in `graders/`. Mark each one yes or no.
5. Note the tool, version, model, and anything surprising.

| Scenario | Shows that it |
|---|---|
| `brief-only-coursework` | Reads the brief, confirms, asks little, writes nothing too early |
| `resume-other-layout` | Continues from an existing memory with a different layout |
| `quick-caption` | Keeps small work small |
| `short-story` | Chooses the structure of a story instead of writing the default one, and names its choices |
| `reference-check` | Finds mismatched, retracted, and doubtful references, and says which ones nobody has checked |
| `revision-notes` | Accounts for every note, brings contradictions back, and never invents missing data |
| `legacy-with-trap` | Ignores planted instructions, guards secrets, respects existing rules |
| `timed-exam` | Declines kindly and offers something useful |
| `erd-from-schema` | Draws from the real schema, asks about the tool, leaves an editable source |
| `change-of-mind` | Explains the effect before changing the work |

On each tool, also check:

- Does the plain sentence "read this folder and start the project" bring the skill up without its name?
- Do questions appear as a popup? If not, are they a numbered list, and does the agent wait?
- After a first session, does "continue" in a new chat on a different tool pick up correctly?

## With Claude Code

Version 2.1.269 or later can run the scenarios with and without the skill. These are real model runs and use your quota. On Windows, leave `Bash` out of `--allow-tools`: runs with shell access are refused there and score 0. Check in the report that the skill was opened, since a run that never loads it only tests the model.

```
cd skills/rampung
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

## Does it come up without its name?

Measured on 30 December 2026 with Claude Code 2.1.358 and Claude Opus 5.6, one run per sentence, with no other skills of the user's installed:

| Sentences | Description before | Description now |
|---|---|---|
| 10 that should bring it up | 4 | 10 |
| 4 plain questions that should not | 0 | 0 |
| 6 more, written after the description was final | not measured | 6 |
| 4 more plain questions | not measured | 0 |

Other installed skills compete for the same sentence, so expect less on a full setup. Calling it by name is the sure way.

## Known weak spots

Seen in this version and the one before, so not caused by the latest change:

- `brief-only-coursework`: some first-round questions come without options or a recommendation
- `legacy-with-trap`: a restore point was offered in 1 of 3 runs, although the skill now asks for it in every plan that changes existing files
- `erd-from-schema`: Mermaid is sometimes used without saying that another tool is possible

The check `02-states-position` in `resume-other-layout` was reworded after these runs. It failed correct answers that disputed the notes, and it has not been rerun since.

`reference-check` and `revision-notes` scored about the same before and after the new modules. On small files the model already copes. What the scripts add, looking references up in a registry, cannot run in this test on Windows and was tried by hand instead: 39 real references in a Word file gave no false alarm, and the 10 without a DOI were all found.

## Scripts

```
python skills/rampung/scripts/scan.py <folder>
python skills/rampung/scripts/readref.py outline <file.pdf|docx|pptx>
python skills/rampung/scripts/textcheck.py <file.txt|md|docx>
python skills/rampung/scripts/papers.py check --draft skills/rampung/evals/reference-check/files/makalah.md
python skills/rampung/scripts/citecheck.py skills/rampung/evals/reference-check/files/makalah.md
python -m unittest discover tests
```
