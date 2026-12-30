# Running it for real

For software that other people depend on: automatic checks and deployment, security by design, monitoring, incidents. Choosing a host is in `build.md`, test tiers in `quality.md`, git rules in `git.md`.

**Basis:** taken from official guidance (OWASP, GitHub, Google SRE), read in December 2026, and not yet proven on a finished project through this skill. Read the current page of the tool in use before relying on a detail, and tell the user.

## Contents

1. How much is enough
2. Pipeline
3. Secrets and environments
4. Threat model
5. Releases that can be undone
6. Knowing that it works
7. When it breaks
8. Backup and upkeep

## 1. How much is enough

| | Class project or demo | Small live product | Public, paid, or personal data |
|---|---|---|---|
| Pipeline | Build and lint on push | Plus tests, preview, automatic deploy from main | Plus approval for production, dependency and secret scanning |
| Security | Rules in `quality.md`, Basic | Threat model, one page | Threat model kept up to date, outside review |
| Monitoring | Look at the log | Uptime check and error tracking | Four signals, alerts, someone who answers |
| Recovery | Git | Rollback tried, daily backup | Restore rehearsed, agreed limits on loss and downtime |

Recommend one column with a reason. A pipeline nobody understands is a cost, so build only what the user can run after you leave.

## 2. Pipeline

Order the steps from fast to slow, so mistakes show early: install from the lockfile, lint and types, unit tests, build, integration or end-to-end tests, deploy, smoke test on the live address.

- Run on each pull request the same commands a person runs locally. Put them in the project's scripts, and let the pipeline call those.
- Build once and promote the same result from staging to production.
- A red pipeline blocks the merge. A test that fails at random is repaired or removed, not rerun until green.
- For GitHub Actions: set `permissions` to read by default and raise it per job. Pin outside actions to a full commit hash. Never place text from outsiders (a title, a branch name, a comment) directly inside a `run` script: pass it through an environment variable.
- Show the first run to the user and read its log together. A pipeline file that has never run is untested.

## 3. Secrets and environments

- Separate development, staging, and production: own database, own keys. Tests never touch production data.
- Secrets live in the host's or pipeline's secret store. Each has the smallest rights that work.
- **A secret that leaked is replaced first,** then removed from code and history. Deleting the line is not enough, since copies exist.
- Prefer short-lived sign-in between services, such as OIDC, over keys that never expire.

## 4. Threat model

Do this in design, for anything with accounts, money, files, or personal data. Four questions, one page in `docs/TECH_SPEC.md`:

1. **What are we building?** A data flow diagram (`diagrams.md`) with trust boundaries: where data passes from someone you do not control to something you do.
2. **What can go wrong?** Walk along each flow that crosses a boundary with STRIDE: pretending to be someone, changing data, denying an action, leaking data, stopping the service, gaining rights.
3. **What will we do about it?** For each: reduce, remove the feature, hand it to a service, or accept it. Accepting is the owner's decision and is written down.
4. **Did it work?** Each measure becomes an acceptance criterion with a test.

| Flow | What can go wrong | Likely, harm | Measure | Test |
|---|---|---|---|---|

Start with the plain question that finds the most: signed in as one user, can I open another user's record by changing the address or the ID? Broken access control is first in the OWASP Top 10:2025. New in that edition are the software supply chain (your dependencies and build) and mishandled errors, so include both.

Only on systems the owner has given permission to test (`quality.md`).

## 5. Releases that can be undone

- Know the way back before going forward: earlier version, feature switch, or both. Try it once while nothing is wrong.
- **Database changes in steps:** add the new part, write to both, move the old data, read from the new, and remove the old in a later release. Then the previous version of the code keeps working.
- Release small and often, at an hour when someone can watch.
- Large effect: give it to a few users first, compare errors, then widen.

## 6. Knowing that it works

Watch what users feel before what machines do. The four golden signals: **latency** (failed requests counted apart), **traffic**, **errors**, **saturation** (how full the tightest resource is).

- Start with three things: an outside check that the main page and one real action work, error tracking with the version number, and logs that can be searched.
- Logs are structured, with time, level, request ID, and user ID as a code. No passwords, tokens, or full personal data.
- An alert means a person must act now, and says what is wrong and where to look. Everything else goes on a dashboard. Alerts that are ignored get fixed or deleted.
- Agree on a target people care about, such as "99.5% of checkouts succeed in a month", and use it to decide between new features and repairs.
- Test the alarm: cause a harmless error and see that the message arrives.

## 7. When it breaks

1. **Say so.** One person leads, one place for notes with times. Tell users early in plain words.
2. **Stop the harm first:** roll back, switch off the feature, or limit traffic. Find the cause afterwards.
3. Save logs and evidence before restarting or deleting.
4. Actions on production need the user's yes, one at a time, with the way back stated.
5. **Personal data involved:** the owner may have a legal duty to report within a fixed time. Say this at once and point them to a lawyer or the authority.

Afterwards write one page without blame: what users noticed, timeline, cause and what let it through, what went well, and actions with an owner and date. At least one action makes the same failure impossible or visible sooner.

## 8. Backup and upkeep

- Ask how much data they can lose and how long they can be down. That sets the backup.
- Keep one copy outside the main account or host. **A backup counts once it has been restored:** try it, time it, compare row counts.
- Monthly: update dependencies, read security notices, check cost, certificates, domain expiry, and disk space, remove access for people who left.
- Hand over a runbook: start, stop, deploy, roll back, restore, where logs are, who to call. Test it by letting someone else follow it.
