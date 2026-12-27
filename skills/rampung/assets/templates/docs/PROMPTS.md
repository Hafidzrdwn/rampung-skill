# Step-by-step prompts

How to use: send one prompt at a time, in order. Move on when its check passes and the result is saved or committed.

| # | Focus | Result | Your manual step |
|---|---|---|---|
| 0 | Orientation | Questions answered | Answer them |

## Prompt 0: orientation, no changes

```text
Read AGENTS.md, contexts/00_index.md, and <documents>.
Change nothing.
1. Summarize the goal, scope, limits, and order of work in up to 15 points.
2. Report the real state of the folder.
3. List anything unclear or contradictory.
Wait for my answers.
```

## Prompt <N>: <focus>

```text
Read: <files and sections>
Goal: <what is true when this is finished>
Tasks:
1. <...>
Files: <...>
Accepted when:
- <check>
Verify: <command, or what to look at>
Manual for me: <...>
Commit message: <type(scope): change>
```

## Prompt for changes, any time

```text
There is a change or problem: <describe>.
Find what it touches, propose the update to the spec, and wait for my yes.
Then update the spec, change the work, verify, and report.
If it is a bug that keeps the agreed behavior, fix it directly.
```
