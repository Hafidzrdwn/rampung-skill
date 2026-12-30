# Which files to create

Every file costs tokens to write, read, and keep true. Propose the smallest set that lets the work continue without re-explaining. The user can add or remove any of them.

## Start from the size of the job

| Size | Typical | Foundation |
|---|---|---|
| Quick | One sitting | None |
| Small | A few sessions, one person, clear brief | `contexts/` core (00 to 05) and the agent files |
| Medium | Several parts, some unknowns, or a strict reader | Small, plus the one or two documents the work rests on |
| Large | Many modules, a team, or a public release | Medium, plus specs per module and a test plan |

**Agent files:** `AGENTS.md` holds the rules. `CLAUDE.md` and `GEMINI.md` are short pointers to it with platform notes. Create all three unless the user is sure they will stay on one platform. They are small, and they let the project move between models. Their templates end in `.template.md`, because some platforms load any `AGENTS.md` or `CLAUDE.md` they come across. Save them without that part.

## Catalogue

Create when the reason in the middle column is true for this project. Templates are in `assets/templates/`.

| File | Create when | Template |
|---|---|---|
| `docs/PRD.md` | People need to agree what is being built and for whom | `docs/PRD.md` |
| `docs/TECH_SPEC.md` | Architecture, data model, or contracts must be fixed before code | `docs/TECH_SPEC.md` |
| `docs/DESIGN.md` | More than one screen or page must look like one product | `docs/DESIGN.md` |
| `docs/specs/NN-name.md` | Spec-driven work: one contract per module | `docs/spec-module.md` |
| `docs/PROMPTS.md` | The user wants to run the build prompt by prompt | `docs/PROMPTS.md` |
| `docs/BUSINESS.md` | A business flow, model, or case drives the work | `docs/BUSINESS.md` |
| `docs/TEST_PLAN.md` | Testing goes past the Basic tier | `docs/TEST_PLAN.md` |
| `docs/BRIEF.md` | Writing, slides, video, or campaign work needs one agreed brief | `docs/BRIEF.md` |
| `docs/OUTLINE.md` | A long document, where structure is approved before prose | `docs/OUTLINE.md` |
| `docs/LITERATURE.md` | Sources must be compared to find a gap | Matrix in `research.md` |
| `docs/REVISIONS.md` | More than about ten notes came back, or a second round is likely | Table in `revision.md` |
| `docs/RUNBOOK.md` | Someone else will run the live system | Section 8 of `operations.md` |
| `CHANGELOG.md` | Something has versions that other people receive | Keep a Changelog style |
| `README.md` | Someone other than the user will open the folder | Write for that reader |
| `.gitignore`, `.env.example` | The project uses git, or needs secrets | Write for the stack |
| `docs/diagrams/` | A diagram will be edited or reused | Starters in `assets/diagrams/` |
| `references/` | The user or you collect material to consult | Folder |
| `tools/` | A helper script will be used again in this project | Folder |

Merge instead of multiplying: functional and non-functional needs belong in the PRD, system flow and architecture belong in the tech spec, user flow belongs with the design. Split one out only when it grows past what a reader can take in at once.

## Order of authority between documents

Write this order into `AGENTS.md` when the project has more than one: official brief, then PRD, then tech spec, then DESIGN, then module specs, then PROMPTS. When two disagree, stop and ask, then fix the lower one.

## PROMPTS.md: suggest, let the user choose

| Situation | Suggest |
|---|---|
| Large build from zero, or the user wants to learn or stay in control | Full step-by-step prompts |
| Clear foundation, uncertain rest | Prompts for the foundation only |
| Continuing, fixing, or improving existing work | No file, work from requests |

Each prompt in the file carries: references to read, goal, tasks, files, acceptance criteria, verification command, commit message. Prompt 0 is orientation without changes. Specs come before code, with a review stop between them.

## Keep them true

A document that no longer matches the work misleads the next model. When a change makes one wrong, fix it in the same task. If nobody will maintain a document, do not create it.
