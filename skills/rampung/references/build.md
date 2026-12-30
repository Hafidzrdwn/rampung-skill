# Building software, data, and digital products

Use this with the matching section of `fields.md` for the kind of product, and `quality.md` for checks.

## Contents

1. The path
2. Starting point: empty, half-done, legacy, finished
3. Choosing the method
4. Choosing the stack
5. Design input
6. Specs that can be built from
7. Writing code
8. Release and hosting
9. Documentation and showcase
10. Supporting files

## 1. The path

Understand, define, design, plan, build in slices, test, release, improve. Each stage ends with something the user can look at. Ask a stage's questions when it begins.

Build in vertical slices: one small thing that works end to end, then the next. The first slice should prove the riskiest assumption.

## 2. Starting point

| State | First moves |
|---|---|
| Empty | Goal, users, main flow, must-have list, then method and stack |
| Half-done | Run it as it is. List finished, broken, and missing against the goal. Confirm the order |
| Legacy | Run it, map entry points and data flow, record current behavior, make a restore point. Change the least that solves the problem |
| Finished, improving | Measure first (speed, errors, usability, coverage), agree on what "better" means, then change one thing at a time |

Before proposing a rewrite of legacy work, show the evidence that fixing it costs more.

## 3. Choosing the method

Suggest one, say why, let the user choose.

| Method | Fits when |
|---|---|
| Spec-driven (SDD): specs per module, reviewed, then code | Many modules, a team, a strict guide, or several AI sessions |
| Prototype first | The idea or the interface is still uncertain |
| Iterative slices with a light PRD | Small or medium products, changing needs |
| Test-first (TDD) | Core logic with clear right answers: calculation, rules, parsing |
| Design to code | A finished design exists and must be matched |
| Notebook flow, such as CRISP-DM | Data study where the steps are the result |

## 4. Choosing the stack

If the project has a stack, keep it. If the user has a preference, check it against the need and say plainly if it will hurt.

If neither, offer two or three options with one recommendation. Compare: fit to the main need, what the user already knows, cost to run, hosting, how long it must live, and how easily someone else can take over. Prefer common, well-documented tools for beginners and for anything handed over.

Before writing code against a library, check its current official documentation or a documentation tool. Versions and defaults change, and memory does not notice.

## 5. Design input

Ask in this order and stop at the first that exists:

1. A design file, design system, or brand guide, and a tool connection to read it
2. References: links or screenshots, and what exactly they like about each
3. Nothing yet: offer two or three clearly different directions in words (mood, color, type, density), or quick mockups, and let them choose

Then write the tokens (color, type, spacing, radius, motion) in one place and use only those. Cover for each screen: loading, empty, error, success, long content, small screen, keyboard use.

For design to code: build one part at a time, compare the render with the design at the same width, and list each remaining difference with its reason.

## 6. Specs that can be built from

A module spec states: purpose, in and out of scope, files touched, data and function contracts, behavior and edge cases, interface states, texts, numbered acceptance criteria (`AC-03-2: Given ..., when ..., then ...`), which test covers which criterion, open questions, change history. Template: `assets/templates/docs/spec-module.md`.

Put proposals under open questions instead of writing them in as if agreed. Status moves from draft to approved to done, and code starts at approved. If building shows the spec is wrong, pause, propose the change, update the spec, then the code.

Draw the diagrams that settle an argument (main flow, ERD, architecture) before code, following `diagrams.md`.

## 7. Writing code

**Style:** follow the code that is there. In a new project the default is few comments, clear names, small functions, early returns, and files with one job. Ask the user which they want: minimal comments, short explanations, or teaching-level comments for someone who is learning.

- Keep calculation and business rules in pure functions, separate from interface and data access.
- Keep each value, text, and rule in one place.
- Extract shared code on the third repetition. Add an abstraction when a current feature needs it.
- Validate input where it enters. Give errors a message that tells the reader what to do.
- Finish by removing dead code, debug output, and unused dependencies.

**Bugs:** reproduce, find the cause with evidence, fix the cause, add a check that would have caught it, look for the same mistake elsewhere.

## 8. Release and hosting

Ask what they have, what they can pay, and who will maintain it. Then suggest.

| Need | Look at |
|---|---|
| Static site or front end | Static or edge hosts such as Vercel, Cloudflare, Netlify |
| Full-stack framework app | The framework's native host, or a platform such as Railway, Render, Fly |
| Long-running process, custom runtime | Container on a platform service, or a VPS |
| Full control, on-premises, or data location rules | VPS or own server with Docker |
| Managed database, auth, storage | Supabase, Firebase, or a managed SQL service |
| Notebook or data app | Streamlit, Hugging Face Spaces, or a scheduled job |
| Mobile | App stores, internal testing tracks, or direct install for a demo |

Check current limits and prices on the provider's own page before recommending. Before release: environment values set, database migrated with a backup, a way to roll back, errors visible somewhere, domain and HTTPS, and a smoke test on the live address from a clean browser.

Deploying is a public action, so it needs a yes. If other people will depend on it, continue with `operations.md`: pipeline, threat model, monitoring, rollback, backup.

## 9. Documentation and showcase

Choose by reader, then confirm:

| Reader | Document |
|---|---|
| Developer | README, architecture note, API reference (OpenAPI with Swagger UI, Postman collection) |
| User | Guide with screenshots, FAQ, short video |
| Manager or client | Summary, status, handover PDF, slides |
| Lecturer | Report by the course guide (`documents.md`) |
| Public | Landing page, case study, demo video, posts |

For video, settle the purpose first (trailer, walkthrough, tutorial, promotion, closing a deal, build story), then follow `content.md`. Record only a product that really runs.

## 10. Supporting files

Create what the stack needs and no more: `.gitignore`, `.env.example`, `README`, license, formatter and linter settings, container files, CI. Never read or print the real `.env`. List for the user which values to fill, where to get them, and how to check they work.
