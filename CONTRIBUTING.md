# Contributing to Circuit

## Workflow
1. Pick an issue from the board (To do) and assign yourself.
2. Move it to **Doing**.
3. Create a branch from an up-to-date `main`.
4. Commit and push often.
5. Open a PR into `main`, fill in the template, and write `Closes #<issue>`.
6. Get 1 approval, then merge. The card moves to Done automatically.

Never push directly to `main`. It is protected.

## Branch names
`type/short-description`, lowercase, hyphens:
- `feat/map-view`
- `fix/login-redirect`
- `chore/update-deps`
- `docs/api-contract`

## Commit messages (Conventional Commits)
`type: short description in the present tense`

| Type | Use for |
|---|---|
| feat | a new feature |
| fix | a bug fix |
| docs | documentation only |
| chore | tooling, config, dependencies |
| refactor | code change with no behaviour change |
| test | adding or fixing tests |

Example: `feat: add /health endpoint`

## Pull requests
- Keep PRs small: one issue per PR.
- Pull `main` into your branch before opening the PR if it is behind.
- Reviewers: check that it runs, it is readable, and no secrets are committed.

## Secrets
Never commit `.env` files or API keys. Add new variable **names** to `.env.example`.

## Local setup
See the README in each folder: `backend/`, `frontend/`, `data/`.