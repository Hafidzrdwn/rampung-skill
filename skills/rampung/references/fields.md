# Field notes

Open only the section that fits. Each one lists what to ask, what usually goes wrong, and what proves it works.

**Basis** tells you how far to trust a section. *Practice* means the pattern was used in finished projects. *Docs* means it is common knowledge not yet proven through this skill: read the current official documentation before relying on a detail, and tell the user it is unproven here.

## Contents

Web front end, Slicing, Backend and API, Full-stack, PWA, Mobile, Data analysis and visualization, Machine learning and deep learning, Text and language data, AI features, Data warehouse and BI, Game, ERP and SAP, Integration, UI/UX, Product, IT audit

## Web front end
*Basis: practice*
- **Ask:** pages, main action per page, static or dynamic content, who edits it, languages, browsers and devices.
- **Goes wrong:** states other than success are missing, layout breaks with long text, too much script for a simple page, colors typed directly instead of tokens, animation that ignores reduced motion.
- **Proof:** render at small, medium, and wide widths, light and dark if offered, keyboard only, console free of errors, Lighthouse on a production build.

## Slicing (design to code)
*Basis: practice*
- **Ask:** design source, breakpoints given or not, which parts are interactive, tolerance for difference.
- **Goes wrong:** guessing spacing from a picture, fixed heights, fonts not loaded, only the drawn width works.
- **Proof:** side-by-side comparison per section at the design width, measured spacing, then the in-between widths.

## Backend and API
*Basis: docs*
- **Ask:** consumers, data and its owner, roles, expected load, existing database, versioning needs.
- **Goes wrong:** permission checked only in the interface, missing validation, N+1 queries, no pagination, error messages that leak internals, no idempotency on payments or retries.
- **Proof:** request tests for success, invalid, unauthorized, forbidden, and not found. Migration runs on an empty and on an existing database. API reference matches behavior.

## Full-stack
*Basis: practice*
- **Ask:** the front end and backend lists, plus who hosts what.
- **Goes wrong:** the same rule written twice and drifting, server data copied into local state, secrets in the browser bundle, open database policies left from a demo.
- **Proof:** end-to-end run of the main flow, search the built bundle for keys, test data access as another user.

## PWA
*Basis: practice*
- **Ask:** what must work offline, install prompt or not, notifications, target phones.
- **Goes wrong:** old version stuck in cache, offline claims never tested, data lost on update.
- **Proof:** install on a real phone, airplane mode, update from the previous version.

## Mobile
*Basis: docs*
- **Ask:** Android, iOS, or both, native or cross-platform, device features, store release or demo, developer accounts and their cost.
- **Goes wrong:** only tested on an emulator, permissions requested too early, keyboard covers inputs, no offline or slow network handling, store rules read too late.
- **Proof:** real device, low-end device, rotated screen, interrupted network, release build rather than debug build.

## Data analysis and visualization
*Basis: practice*
- **Ask:** the decision or question, data origin and permission, period, definitions of each measure, who reads the result.
- **Goes wrong:** charts before the question, incomplete periods compared with full ones, averages of averages, duplicates, missing values filled silently, cause claimed from correlation.
- **Proof:** row counts before and after each cleaning step, totals matched to the source, each chart answers a stated question, numbers in the text taken from result files.

## Machine learning and deep learning
*Basis: practice for classical models, docs for deep learning*
- **Ask:** what decision the prediction supports, cost of each error type, label origin and quality, class balance, baseline, compute available.
- **Goes wrong:** leakage (fit before split, duplicates across split, target hidden in a feature), accuracy on imbalanced data, test set used for tuning, several changes at once, random seeds not fixed.
- **Rules:** remove duplicates, split, then fit inside a pipeline. One changed factor per comparison. Same folds and metric for all. Open the test set once, at the end. Write the hypothesis before the run.
- **Proof:** beats a simple baseline by more than the spread across folds, error analysis on real mistakes, rerun gives the same numbers, limits stated.

## Text and language data
*Basis: practice*
- **Ask:** language and dialect mix, slang, source, labeling guide, number of annotators, privacy of authors.
- **Goes wrong:** cleaning that removes the signal, labels made by the same keywords the model then learns, identity left in the data, help from a language model in labeling not reported.
- **Proof:** agreement between annotators on a shared sample, examples of errors, exact description of how labels were made.

## AI features
*Basis: docs*
- **Ask:** what happens when the model is wrong, data allowed to leave, budget per use, latency.
- **Goes wrong:** key in the browser, no limit on usage, output trusted without validation, user text able to change instructions, no evaluation set.
- **Proof:** a small set of real cases with expected results run after each change, structured output validated, cost measured, fallback shown.

## Data warehouse and BI
*Basis: practice*
- **Ask:** business questions first, grain of each fact, history needed or not, load schedule, source systems, tool for reports.
- **Goes wrong:** grain never written down, ratios summed, dimensions that change without history rules, loads that double when run twice, different definitions in SQL, cube, and dashboard.
- **Rules:** state the grain in one sentence, mark each measure additive, semi-additive, or non-additive, one definition per measure everywhere, source data never edited.
- **Proof:** run the same load twice and compare, reconcile counts and totals from source to dashboard, explain every difference and rejected row, save the "before" evidence.

## Game
*Basis: docs*
- **Ask:** the ten seconds of play that must feel good, platform, controls, solo or multiplayer, art and sound source, performance target.
- **Goes wrong:** content before the core loop is fun, physics tied to frame rate, heavy assets, unlicensed assets, scope growth.
- **Proof:** a playable core loop with placeholder art, stable frame time on the weakest target device, someone who has never seen it plays without help.

## ERP and SAP
*Basis: docs*
- **Ask:** module and process, current process as it really happens, organization structure, standard or custom, authorizations, test system, who signs off.
- **Goes wrong:** customizing where the standard would do, master data ignored, go-live without migration rehearsal, roles tested only as administrator.
- **Rules:** map the process as it is and as it should be, list fit and gap, prefer configuration to custom code. Never change a production system directly.
- **Proof:** scenario tests across modules with real roles, reconciled migrated data, key-user sign-off. Transaction codes, table names, and settings are checked in official help for the exact version.

## Integration
*Basis: docs*
- **Ask:** systems and owners, direction, trigger, volume, limits, what happens when one side is down.
- **Goes wrong:** no retry or endless retry, duplicates on retry, silent partial failure, time zones, field meaning assumed from its name.
- **Proof:** contract or sample payloads agreed, tests for timeout, duplicate, and wrong data, a log that shows one record's whole path.

## UI/UX
*Basis: practice for interface, docs for research*
- **Ask:** users and tasks, evidence available, constraints, deliverable (flow, wireframe, prototype, design system, study).
- **Goes wrong:** personas invented as if researched, beauty before the flow, only ideal content, one direction shown.
- **Proof:** a few real people attempt the main tasks, results written as observed, contrast and touch targets measured. Interview quotes and test results come only from real sessions.

## Product
*Basis: docs*
- **Ask:** problem and who has it now, how they solve it today, riskiest assumption, how success is measured.
- **Goes wrong:** feature list instead of outcome, market numbers without sources, building before testing demand.
- **Proof:** an experiment with a pass mark set in advance, decisions tied to its result.

## IT audit
*Basis: practice*
- **Ask:** framework and version, scope, evidence access and permission, capability target, report structure.
- **Goes wrong:** findings without evidence, criteria quoted from memory, scope limits hidden, optimistic ratings.
- **Rules:** each finding has condition, criteria, cause, effect, recommendation. Trace every rating to evidence. Rate conservatively when evidence is limited and say so. Test only systems the owner has given written permission for.
- **Proof:** each finding opens to its evidence, each criterion to a page in the framework.
