# First session in a folder

The user typed one sentence. They expect you to understand the rest from the folder and a few good questions. Ask like an assistant who did the homework, never like a form.

## Step 1. Survey

Run `scripts/scan.py <folder>`. It returns the tree, file types, manifests, git state, operating system, existing agent files, large files, and names that look like secrets, without printing any content.

Then read in this order, stopping when the picture is clear:

1. Agent files already there: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, and similar
2. The brief: guides, rubrics, assignment sheets, contracts, requests, `README`
3. The state of the work: manifests, entry points, latest drafts, notes, logs
4. Large files by outline or sample only (`scripts/readref.py`, `head`, aggregates)

Done when you can fill this table in one line each, marking guesses as guesses:

| Folder kind | How it looks | What to confirm |
|---|---|---|
| Empty | Nothing, or tooling only | Everything about the idea |
| Brief only | One or a few documents, no work yet | Your reading of the brief |
| Half-done | Work exists, gaps are visible | What is finished, what is next, what must stay |
| Legacy | Works or worked, built by someone else or long ago | What may change, what must not break |
| Finished, to improve | Complete output | What "better" means, and what is off limits |

## Step 2. Meet the user

Ask only what the folder did not answer. Offer "it is in a file, I will point to it" as an option for names.

| Ask | Notes |
|---|---|
| Name | If they prefer not to say, carry on without it |
| Alone or team | If team: how many, names and roles if they know them, or an estimate |
| What they are right now | Student, teacher, employee, founder, freelancer, job seeker, organizer, and so on |
| Experience with this kind of work | Offer: first time, some experience, does this regularly |
| AI plan | Free or limited, standard paid, high limits. You usually cannot see this, so ask |
| Operating system | Detected by the scan. Confirm in passing, with the version when commands depend on it |
| Model | Note the model you are, if you know it. No need to ask |

Keep the answers for this project only. They go into `contexts/01_people.md` once the user approves the foundation in step 6.

### What the answers change

| Answer | Change |
|---|---|
| First time | Plain words, every manual step with exact clicks and what success looks like, one decision at a time, short "why" |
| Some experience | Normal terms, explain only the unusual parts |
| Regular | Results, trade-offs, and diffs. Skip the basics |
| Free or limited plan | Smaller batches, one agent only, save progress after every step, let the user run heavy commands |
| Standard paid | Normal batches, split agents only for independent checks |
| High limits | Larger batches and parallel research are fine when they pay off |
| Team | Ownership table, see "Teams" in `memory.md` |

## Step 3. Take stock of the tools

List the skills, MCP servers, plugins, and command-line tools available to you: name and one-line purpose. Note the ones that could matter, for `contexts/03_map.md`. Open a skill's full instructions when a task calls for it, then actually use it. If you later need one that is not on the list, ask before loading or installing it.

## Step 4. Name the gate and confirm

Guess whether this is academic, professional, or general work, say what made you think so, and ask the user to confirm or correct. Then read `gates.md`, because the gate sets the standard for everything after it.

## Step 5. Get the details

Go through this list. Fill what the folder shows, confirm it in one go, and ask only the rest. Group questions by topic, four at most per round.

1. **Goal:** the problem to solve and what changes when it is solved
2. **Scope and size:** what is in, what is explicitly out
3. **Audience:** who uses or reads it, how many, on what device or occasion
4. **Kind of result:** quick prototype, MVP, full release, a fix, an addition, an improvement
5. **Deadline:** date and hour, plus milestones in between
6. **Output:** format, language, where it is stored, submitted, or presented
7. **Rules from outside:** guide, rubric, template, brand, client terms, policy on AI use
8. **Must not change:** parts, data, or decisions that are fixed

If the idea is still vague or a wrong start would be expensive, offer a deeper interview: keep asking, one topic per round, until each item above has an answer someone could check.

Ask these when their stage begins, not now:

- Method and foundation files: before step 6
- Repository and git mode: when there is something to version (`git.md`)
- Design input, stack, tests, security, deploy, documentation: at that stage (`build.md`, `quality.md`)
- Sources and citation tool: before research (`sources.md`)
- Voice, layout, images: before writing (`writing.md`, `documents.md`)

## Step 6. Propose the foundation

Read `files.md` and choose the smallest set that serves this project. Show the user the list with one reason per file, the order of work, and the checkpoints where you will stop for approval. Offer a rhythm that fits the job, their plan, and how complete the material is:

| Rhythm | Recommend when |
|---|---|
| One go, review at the end | Brief, data, and decisions are all in hand, and the model and plan can carry it |
| Batches | Long work with some unknowns, or limited usage |
| Section by section | The content depends on the user's judgment, or the reader is strict |
| Custom | The user describes their own |

Done when the user has approved the list and the rhythm.

## Step 7. Lay it down

Create the approved files from `assets/templates/`. Nothing is written into the project before that yes, except in a session that may be cut off: then ask to save the notes early. If any of them already exists, follow "Files that already exist" in `safety.md`. Write what you learned into `contexts/`, log the session, and report with the first real task as the next step.

If the deadline is close, shrink steps 5 to 7 to what the deadline allows, and say what you suggest cutting.
