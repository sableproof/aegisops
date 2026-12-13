# Juice Shop prep result (12 Dec 2026)

Losses first: authenticated run NOT yet executed. Prep done same
day: shallow clone v20.5.0 succeeded (55MB, prior EDQUOT blocker
gone), static reader over the tree: 253 endpoints read, 1 static
candidate (DELETE /rest/passkey/credentials/:id), 0 suppressed —
the reader sees routes but Juice Shop auth is JWT middleware
shapes it mostly does not link, so static tier is weak here;
dynamic two-account confirmation per PREREGISTRATION.md is the
real test. Clone deleted after capture. Next step: npm install
+ boot loopback + register two accounts + pre-registered basket/
address/wallet cells ×2 with controls.

## Round 8 update (13 Dec 2026)

Losses first: authenticated run STILL not executed. What changed:
declarative profile engine shipped (aegisops/app_profile.py, 18
tests incl. sabotage suite), profile.json (7 cells, attacker
positive controls, anonymous public-exposure guard) and EXPECTED.md
expected verdicts committed before first run (1c7fbfd). Packaged
release juice-shop-20.5.0_node24_linux_x64.tgz downloaded
(62,722,709 bytes, md5 a2601b603b820be00f226cc40fcaab28 = official
.md5 asset; sha256 555199de...). Blocker: VM file quota under
parallel bug-bounty wave load stopped extraction at 9,933/17,995
files; resume with `tar xzf juice.tgz --skip-old-files` in work/,
then `node build/app` (PORT env) and
`python3 benchmarks/juice-shop/run_juice.py <port>`.
Route facts verified from source before the run (dev set, not
held-out): basket/recycle fetch by id without ownership; address
read is owner-scoped (400); complaint object route is denyAll so
the cell is the authorized list; wallet balance is token-scoped and
top-up needs a card paymentId; order-history has no seeded order
(checkout PDF side effects out of scope) so that cell is expected
not-tested. Next: stock run, then three-build differential matrix
(Claude round 8) with hand-applied fork patches labelled fixtures.
