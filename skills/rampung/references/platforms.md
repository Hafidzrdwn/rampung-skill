# Platform notes

Checked December 2026. Tools change often, so your actual tool list always beats this table.

| | Claude Code, Cowork | Antigravity | Codex, ChatGPT |
|---|---|---|---|
| Call by name | `/rampung` | `/rampung` | `$rampung` in Codex, `@rampung` in ChatGPT |
| Found without the name | By description | By description | Recent Codex CLI lists only skill names by default, so call it by name |
| Popup question | `AskUserQuestion`, up to 4 questions | `ask_question`, if present | `request_user_input`, often limited to Plan mode |
| Task list | Built-in to-do tools | Task artifact (a checklist file) | Built-in plan |
| Separate agents | Subagent tool | Subagents | Depends on version and settings |
| Project rules loaded | `CLAUDE.md`, which imports `AGENTS.md` | `AGENTS.md` and `GEMINI.md`, both | `AGENTS.md` |

## Asking without a popup

```
1. <Question> (<why it matters>)
   a. <Option> (recommended: <reason>)
   b. <Option>: <what it leads to>
   c. Something else, just write it
```

Invite a short answer such as "1a 2b". Then stop and wait.

## Project files per platform

- `CLAUDE.md` starts with `@AGENTS.md` on its own line. Notes for Claude go below.
- `GEMINI.md` does not import `AGENTS.md`, because Antigravity already loads both and would read the rules twice. It says to read `AGENTS.md` if it is not in context yet, which also covers Gemini CLI.
- `AGENTS.md` names this skill, so a platform that hides skill descriptions still learns to load it.

## Private memory

Auto memory, Knowledge Items, and similar features cannot be read by other platforms. Project facts go to `contexts/`.

## Shell differences

- Windows: prefer PowerShell syntax unless the user says otherwise. Set `PYTHONIOENCODING=utf-8` before printing non-ASCII text from Python. Python may be `py` or `python`.
- macOS and Linux: `python3`.
- Use relative paths in anything you save into the project.

## Plan or approval modes

If the platform drafts a plan for approval, use that plan as step 3 of the work loop instead of writing a second one. Write it in the user's language.
