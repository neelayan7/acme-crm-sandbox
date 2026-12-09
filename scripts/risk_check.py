"""Decide if a change is LOW or HIGH risk from the files it touches. Fails closed.

Usage:
  python scripts/risk_check.py <file> [<file> ...]
  git diff --name-only main...HEAD | python scripts/risk_check.py -

LOW  -> Product Managers and designers may ship it; one approval, can auto-merge.
HIGH -> an engineer must review (CODEOWNERS asks them automatically).
Pattern adapted from Aakash Gupta's Ship to Production Kit (MIT).
"""
import fnmatch
import sys

# Product Manager / designer zone: what users see, nothing about who sees what.
LOW = ["app/ui/labels.json", "app/ui/*.html", "app/ui/*.css", "docs/*", "plans/*", "*.md"]
# Engineer zone. Anything here, or anything not listed at all, is HIGH.
HIGH = ["app/permissions/*", "app/billing/*", "app/db/*", "infra/*", ".github/*",
        "CODEOWNERS", ".claude/*", "scripts/*"]

files = [l.strip() for l in (sys.stdin if sys.argv[1:] == ["-"] else sys.argv[1:]) if l.strip()]
if not files:
    print("HIGH (no files listed: failing closed)")
    sys.exit(1)

reasons = []
for f in files:
    f = f.replace("\\", "/")
    if any(fnmatch.fnmatch(f, p) for p in HIGH):
        reasons.append(f"{f}: engineer zone")
    elif not any(fnmatch.fnmatch(f, p) for p in LOW):
        reasons.append(f"{f}: not in the Product Manager zone (unknown = HIGH)")

if reasons:
    print("HIGH - needs an engineer's review")
    for r in reasons:
        print("  " + r)
    sys.exit(1)
print(f"LOW - {len(files)} file(s), all in the Product Manager zone")
