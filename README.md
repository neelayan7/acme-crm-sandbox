# Pitchwala sandbox (SAMPLE)

A tiny fake app used in the C-560 video to show how a Product Manager's change gets
reviewed. Two branches are ready:

| Branch | What changes | Risk |
|---|---|---|
| `change/team-filter-label` | The words "Team" → "My team only" on the deals page | LOW: goes in automatically |
| `change/team-visibility-rule` | Reps see only their own team's deals | HIGH: goes to the engineer |

Try it locally:

```bash
git diff --name-only main...change/team-filter-label | python scripts/risk_check.py -
git diff --name-only main...change/team-visibility-rule | python scripts/risk_check.py -
```

On GitHub: push this repo, turn on "Allow auto-merge" and branch protection for `main`
(require 1 review and the `risk-check` check, require CODEOWNERS review), then open one
pull request per branch.
