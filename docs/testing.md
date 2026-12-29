# Testing rampung

Eight scenarios live in `skills/rampung/evals/`. Each folder has the prompt, the starting files, what a good result looks like, and one file per check.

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

## Scripts

```
python skills/rampung/scripts/scan.py <folder>
python skills/rampung/scripts/readref.py outline <file.pdf|docx|pptx>
python skills/rampung/scripts/textcheck.py <file.txt|md|docx>
```
