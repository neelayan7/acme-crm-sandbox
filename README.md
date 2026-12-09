# Acme CRM sandbox (SAMPLE)

A tiny fake app used in the C-560 video to show how a Product Manager's change gets
reviewed. Acme CRM is a made-up company; every number here is sample data.

| Pull request | What changes | Risk | What happened |
|---|---|---|---|
| #1 `change/team-filter-label` | The words "Team" → "My team only" on the deals page | LOW | Went in automatically |
| #2 `change/team-visibility-rule` | Reps see only their own team's deals | HIGH | Waiting for the engineer |

Try it locally:

```bash
python scripts/risk_check.py app/ui/labels.json
git diff --name-only main...change/team-visibility-rule | python scripts/risk_check.py -
```

On GitHub: push this repo, turn on "Allow auto-merge" and branch protection for `main`
(require 1 review and the `risk-check` check, require CODEOWNERS review), then open one
pull request per branch.
