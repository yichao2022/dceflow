# Golden values

This directory holds published-estimate benchmarks used as regression tests:
one JSON per benchmark paper, with coefficient tables, log-likelihood and
sample sizes transcribed from the publication (never raw survey data).

Rule: no human-subject row-level data is committed here or anywhere in the
repo until the corresponding data-availability decision is documented.

First target: the Wuhan vaccination DCE (JPAM), design matrix public,
row-level data private — tests read the design + simulated choices when the
published coefficients cannot be re-estimated from public inputs alone.
