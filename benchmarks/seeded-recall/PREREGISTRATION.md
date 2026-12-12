# Seeded recall n≥30 — pre-registration (round 7, 12 Dec 2026)

Committed BEFORE the run. Operators fixed: auth names
(requireAuth, verifyJWT, userChecker, validateUser, isLoggedIn,
checkJwt, protect, authGuard, validate, ensureSession — last two
are EXPECTED misses: generic validate is deliberately not auth;
ensureSession is an unrecognized idiom), methods get/put/delete/
patch, layouts inline/controller/router-file, resources
orders/invoices/notes/tickets/files. Deterministic stride sample
(every 15th of 600 combos), n=40 plants + 10 paired safe controls
(ownership check present; must NOT surface).

Metric: surfaced-as-candidate rate with misses named by operator.
This is synthetic seeded recall, never real-world recall. No
operator may be tuned on this set and re-claimed; fixes make it a
dev set. Generator: generator.py. Results appended below the run,
losses first.

## Result (12 Dec 2026, same day)
Losses first: 8/40 missed, ALL in the two pre-registered expected-
miss auth idioms (validate 4/4, ensureSession 4/4). Surfaced
32/40 = 80% synthetic seeded recall; safe controls 0/10 false
candidates. No tuning on this set claimed.
