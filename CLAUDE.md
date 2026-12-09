# Pitchwala app (SAMPLE sandbox for a YouTube demo)

Runs on fake data only: `app/data/sample_deals.json`. No backend, no logins.

## What a Product Manager or designer may change (low risk)
- Words on screen: `app/ui/labels.json`
- Layout and styles: `app/ui/*.html`, `app/ui/*.css`
- Plans and docs: `plans/`, `docs/`

## What only engineers change (high risk)
- Who can see what: `app/permissions/`
- Money: `app/billing/`
- Data and infrastructure: `app/db/`, `infra/`, `.github/`

## How every change goes in
1. Work on a new branch. Never commit to `main`.
2. Run `python scripts/risk_check.py <files>` before opening the change.
3. Open a pull request. The risk-check workflow labels it.
   Low risk can go in on its own. High risk waits for the engineer CODEOWNERS names.
4. Never merge your own high-risk change.
