# Zero density of strongly pseudoperfect numbers resolves McCormack and Zelinsky's question

Haobo Ma and Wenlin Zhang. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

## Build the note

From this directory, run `tectonic note.tex` with Tectonic 0.17.0.
Alternatively, run `pdflatex note.tex` twice with the packages named in the
preamble installed. The bibliography is embedded in `note.tex`.

## Mathematical coverage

The Lean declaration `StrongPseudoperfectDensity.result` proves that the count
of positive strongly pseudoperfect integers at most `X`, divided by `X`, tends
to zero. Theorem 1 gives written proofs of the quantitative bound for this count and the uniform bound for positive shifts.

## Finite checks

Run `python3 verify.py` (Python 3.8 or later). The script tests complementary
divisor orbits for the integers through 4096, compares the first 12 positive
cases with McCormack and Zelinsky, and compares two computations of the
same prime-extension predicate for cofactors through 64 and primes through
97 not dividing the cofactor. To compare all computed terms through 4096 with
OEIS A334405, download its b-file (https://oeis.org/A334405/b334405.txt) and
use `python3 verify.py --oeis b334405.txt`. The script also compares shifted representations from the two cofactor subsets with direct subset sums for m up to 32, primes q up to 31 coprime to m and all shifts from 1 through mq+1. These finite checks are distinct
from the general counting proof.
