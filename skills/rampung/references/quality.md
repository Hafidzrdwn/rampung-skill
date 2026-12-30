# Quality: tiers, checks, and what "done" means

## Offer three tiers, then let the user adjust

Recommend one with a reason. The user can add or drop items. Record the choice in `contexts/04_decisions.md`.

| | Basic | Standard | Full |
|---|---|---|---|
| Suggest for | Prototype, coursework demo, small personal tool | MVP, client site, thesis system, competition entry | Public release, payments, personal data, many users |
| Functional | Build and lint pass, main flow tried by hand | Unit tests on core logic, end-to-end test of main flows | Plus integration and contract tests, regression set |
| Black box | Valid and empty input | Boundaries, invalid input, wrong order of steps | Plus decision tables, exploratory sessions |
| White box | Read through the risky function | Branches of core logic covered | Coverage target agreed, critical paths reviewed line by line |
| Security | No secrets exposed, input validated | Access checks per role, dependency audit, safe error messages, rate limit on public forms | Plus a threat model (`operations.md`), walk through the current OWASP Top 10, security headers, logging, backup and restore tried |
| Performance | No obvious waiting | Lighthouse on a production build, large images and queries fixed | Plus load test, budgets, real-user measurement |
| SEO, if public | Title, description, language, readable addresses | Sitemap, robots, canonical, social preview, headings, alt text | Plus structured data, multilingual tags, Search Console, internal links |
| Accessibility | Contrast, labels on inputs | Keyboard use, focus visible, reduced motion, automated check | Plus screen reader pass on main flows |
| Devices | One phone and one laptop width | Several widths, two browsers | Real devices, slow network, older browser agreed |
| User acceptance | User tries it | Written scenarios with pass or fail | Scenarios run by real users, sign-off |

Common targets for web pages, measured at the 75th percentile: LCP within 2.5 s, INP within 200 ms, CLS within 0.1. Check the current definitions when you report them. Lab scores vary, so give the conditions and the median of several runs.

## Testing rules

1. Write what should happen before running it.
2. When a test fails, fix the product. Change a test only when it contradicts the agreed behavior, and say so.
3. Leave thresholds, tolerances, and reference numbers as agreed.
4. Test against known-good numbers calculated another way, such as by hand or in a spreadsheet.
5. If the environment is the problem, say what is missing and how the user fixes it.
6. Use only as many tests as protect something. Name what each one protects.
7. Browser automation can be heavy. Ask before opening visible browsers, use one instance, and close it. Some users prefer to test by hand: then give them a checklist with expected results.
8. Security testing is only for systems the user owns or has written permission to test. Report weaknesses to them privately.

## Test report

| ID | Scenario | Expected | Result | Evidence |
|---|---|---|---|---|

List what was not tested and why. "Not tested" is a normal and useful result.

## Done means

Agree on this at planning. Defaults:

| Work | Done when |
|---|---|
| Software | Acceptance criteria pass, chosen tier completed, runs from a clean copy by the README, no secrets, user has seen it |
| Data study | Reruns from raw data to the same numbers, every figure traceable to a result file, limits written |
| Report or thesis part | Every requirement in the guide checked, sources opened, format checked on the rendered pages, no open placeholders or a list of them |
| Slides | Fits the time, each slide has one message, readable from the back, speaker notes and likely questions ready |
| Content | Matches the brief, facts and rights checked, right size and length for the place it goes |
| Office document | Names, numbers, dates, and approvals verified, template followed, ready to sign or send |
| Competition entry | Every rubric item answered, rules on format and deadline met, submitted copy opened and checked |

Then, for all of them: records updated, temporary files removed, report given.

## Last look

Before handing over something important, put on the Reviewer's hat. Reopen the brief, look at the finished result as the person who will judge it, and list the three weakest points. Fix them or tell the user.
