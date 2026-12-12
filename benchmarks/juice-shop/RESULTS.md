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
