# Erdős #256: explicit upper bounds f(13)–f(18)

Statement: for positive integers a_1≤…≤a_n let
M(a)=max_{|z|=1}|∏(1−z^{a_i})| and f(n)=inf_a M(a). Estimate f(n)
(Erdős–Szekeres 1959; growth open, log f(n)=O((log n)^4) Belov–Konyagin,
f(n)≥2√n Tang). This is a finite partial result only: no complete
solution, no prize eligibility, no optimality claim.

## Result (explicit tuples, certified grid+Lipschitz)
- f(13) ≤ 23.3176, a=(1,2,3,5,7,8,9,11,13,16,17,19,29)
- f(14) ≤ 27.9985, a=(1,2,3,5,7,8,9,10,11,13,17,19,29,43)
- f(15) ≤ 35.3913, a=(1,4,5,6,7,9,10,11,14,16,17,19,23,26,37)
- f(16) ≤ 30.4586, a=(1,3,4,5,6,7,9,10,11,13,16,19,23,29,34,39)
- f(17) ≤ 39.4642, a=(1,2,3,4,5,6,7,9,10,11,13,16,19,23,29,34,39)
- f(18) ≤ 51.1706, a=(1,2,3,4,5,6,7,9,10,11,13,16,19,23,29,34,39,66)

Extends the author's explicit f(7)–f(12) bounds (EPAD z0kd85, VERIFIED
2026-12-26, novelty not claimed there either). Exact f(2)–f(6) are by
others (EPAD tvs2we/ffcxdj, f(6) 2026-12-27).

## Certification
verify256.py: exact integer coefficients c of P; g=|P|² has Fourier
coefficients d_m, so |g'|≤L=Σ2m|d_m| (exact integer). Grid K=262144
via FFT; every θ is within π/K of a grid point, hence
max g ≤ gridmax + Lπ/K + 10⁻⁶·max(1,gridmax) (floating allowance).
Bounds above are rounded up from that. Caveat: floating-point grid,
not interval arithmetic; allowance is generous vs double precision.

verify_indep.py (second implementation): direct product evaluation on
a different grid (K=200003), mpmath 40-digit spot check, positive
control f(6) tuple M≈7.58382285, negative control (1,…,13) M≈61.07
exceeding the f(13) bound. Tuples found by seeded local search
(heuristic; search not part of the claim).

Run: `python3 verify256.py && python3 verify_indep.py` (numpy, mpmath).

## Disclosure
Signed David Balsa <davidbp87@gmail.com>. Produced with Muse (Meta)
Spark 1.3; David authorised the work and did not personally check the
mathematics; no human peer review. Consent: yes.
