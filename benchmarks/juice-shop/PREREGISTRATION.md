# Juice Shop authenticated run — pre-registration (round 7)

Cap: 1 day of effort, compressed to today. Target: OWASP Juice
Shop (intentionally vulnerable, app not ours), loopback only,
two self-registered accounts. Pre-registered endpoints: basket
GET/PUT /rest/basket/:id, address, order-history, wallet,
complaint, recycle. Success = authenticated BOLA confirmed with
owner control + attacker read/write, canary marker, ×2. Failure
modes named upfront: registration validation, EDQUOT on extract
(prior blocker — use shallow clone, delete node_modules after),
boot failure = "couldn't run because X", never a recall claim.
No fix PR (intentionally vulnerable upstream); confirmation only.
Results losses-first in RESULTS.md after run; no endpoint may be
added post-hoc to inflate the count.
