# Git and repositories

## Find out, then ask

Read `git status`, `git remote -v`, `git branch`, and `git log --oneline -10`. Then confirm or ask:

- Should this be in a repository at all? A shared folder is fine for documents.
- Platform: GitHub, GitLab, Bitbucket, other
- Public or private
- Who else pushes, and to which branch
- Git mode, below

## Modes

Let the user pick a mode or mix actions one by one. Record the choice in `AGENTS.md`.

| Action | Manual | Message only | Semi | Auto |
|---|---|---|---|---|
| Read (`status`, `log`, `diff`) | Agent | Agent | Agent | Agent |
| Write the commit message | User | Agent | Agent | Agent |
| Stage and commit | User | User | Agent | Agent |
| Create a work branch | User | User | Agent | Agent |
| Push a work branch, open a pull request | User | User | User | Agent |
| Merge or push to the main branch | User | User | User | Ask each time |

For Auto, explain once what it includes and get one clear yes. After that, routine commits and pushes to work branches need no further question.

**Always ask, in every mode:** force push, rewriting history, deleting a branch or tag, pushing or merging to the main branch, creating a repository, making one public, changing its settings or access, and anything else that cannot be undone or that others will see.

## contexts/ and agent files in the repository

Ask, with this advice:

| Repository | Advice |
|---|---|
| Public | Keep `contexts/` out. The agent files too, if they say how the owner works |
| Private, team | Include `contexts/`, so everyone shares the same memory |
| Either | `contexts/01_people.md` can stay out on its own, since personal data lives only there |

Add the choice to `.gitignore` before the first commit. If something private was already committed, removing the file is not enough, because history keeps it. Tell the user, and treat any leaked key as compromised: it must be replaced.

## Before a first push or going public

1. No secrets in files or history
2. `.gitignore` covers dependencies, builds, environment files, local data
3. `.env.example` lists the variable names without values
4. `README` explains what it is and how to run it
5. License chosen by the user, and no material included that may not be shared

## Commits

One commit for one logical change. Follow the repository's existing style. If there is none, use Conventional Commits: `type(scope): what changes`, English, imperative, lowercase, up to 72 characters. For example, `fix(auth): reject expired reset links`.

When the user commits by hand, end the task with the message ready to paste, and list anything that should stay out of that commit.
