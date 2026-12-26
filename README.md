# Erdős Problem #877 — exact maximal sum-free counts f_m(48..62)

> **Correction / citation update (2026-12-26).** OEIS A121269 has a linked b-file through n=80 (Cariboni), and n=48..62 were already tabulated (submission 1yvq3x). Novelty wording below is reworded/withdrawn: this is a confirmation in that range, not a new tabulation.  This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


Finite partial result only. Problem #877 (Cameron–Erdős) asks to estimate
f_m(n), the number of maximal sum-free subsets A of {1,...,n} (no a=b+c in A,
b=c allowed, maximal under inclusion), and whether f_m(n)=o(2^(n/2)).
This is proved classically: Łuczak–Schoen, and Balogh–Liu–Sharifzadeh–Treglown
f_m(n)=2^((1/4+o(1))n), sharpened to (C_n+o(1))2^(n/4). No new asymptotic,
no complete solution, no prize claim.

## Result
Exact values computed by exhaustive backtracking (main.c, increasing order,
blocked-set pruning; see results.txt for n=40..62 with node counts):
f_m(48..62) = 424991, 539362, 672812, 854008, 1077912, 1360982, 1695845,
2135658, 2679654, 3382913, 4195342, 5279639, 6601246, 8287391, 10245197.
Ratios f_m(n)/2^(n/4) at n=48,52,56,60 are about 103.8, 131.6, 163.6,
201.5 (still rising toward the BLST constants; descriptive only).

## Novelty check (2026-12-26, before computing)
OEIS A121269 has a linked b-file through n=80 (Cariboni); n=48..62 were already tabulated (see correction above);
Links/Crossrefs checked. Erdős Problem a Day problem page lists no reader
submission; web/Zenodo/DataCite searches located no December-2026 claim for
exact f_m values. A Palomar Lean formalisation of the Łuczak–Schoen bound
(22 Dec 2026) is declared prior work, not used. This is a dated search, not
a priority proof; the problem is not untouched in substance.

## Verification
`./run.sh` recompiles, recomputes n=40..62 under nice -n 10, and runs
verify.py: brute-force subsets n<=20, an independent descending-order
backtrack n<=26, OEIS overlap n=40..47 exact, monotonicity and a tamper
negative control. Adversarial note: the pruning only discards a branch when
an excluded x is unblocked and no future element can block it (future a
blocks x only via a=x+b or a=2x); the conservative test was cross-checked
against brute force and the OEIS range.
