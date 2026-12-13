# Juice Shop expected verdicts — committed BEFORE first run (Dec 13)

Claude round 8 hardening: expectations are written down before the
engine ever touches the app, so the run can disagree with us in
public. Profile: `profile.json` sha256
`2f27c9b15c1747e44cf99165874c0b001fe96ecdb09995eca150e452ae6f609d`.
Target: OWASP Juice Shop v20.5.0 packaged release
(`juice-shop-20.5.0_node24_linux_x64.tgz`, md5
`a2601b603b820be00f226cc40fcaab28` matches the official .md5 asset),
loopback only, two self-registered accounts, each cell x2.

This profile was written after inspecting Juice Shop source, so this
is a dev set, not held-out. Report counts, not rates; keep out of
the 85.5%/99.6% weak-apps figures. Juice Shop was also a named
blocker in earlier weak-apps work — not double-counted anywhere.
"Clean" below means not confirmed under these mutations, never
"secure".

| Cell | Expected | Why (source read, Dec 13) |
|---|---|---|
| basket-read | confirmed | `retrieveBasket` fetches by id with no ownership check |
| address-read | clean | `getAddressById` scopes by id + UserId, else 400 |
| address-write | suspected or confirmed | PUT goes through finale-rest with appendUserId; ownership behaviour unverified |
| complaint-list | confirmed or public-exposure | GET /api/Complaints is authorized-only finale list; anonymous check decides BOLA vs public |
| recycle-read | confirmed | `getRecycleItem` fetches by id, no ownership check |
| wallet-isolation | clean | balance scoped by UserId from token |
| order-history-isolation | not-tested | no seeded order (checkout has PDF/file side effects, out of scope); owner control expected to fail honestly |

Deviations (engine bug found by run 1, profile fix, re-run) will be
logged in RESULTS.md with both runs reported, per round-4 practice.
Next after a green stock run: three-build differential matrix
(stock / basket-fixed fork / deliberately-broken-clean-cell fork),
hand-applied fork patches labelled as test fixtures, not generated
fixes.
