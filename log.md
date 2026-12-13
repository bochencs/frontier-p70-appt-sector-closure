# Research and replay notes

Compared the supplied Problem 70 description and accepted issue bodies
#428–431. The unrestricted bound in #429 was improved to 135/199 by
#430. The endpoint proofs in #430 and #431 concern different restrictions:
simultaneous signs, and the rank-one rectangle, respectively. The latter
is an input only to the combined theorem, not independently reverified.

Exploratory search (not used by the proof): in each of 3 by 3 and 3 by 4,
optimized linear objectives on normalized ordered spectra under both
Hildebrand matrices with CVXPY/Clarabel, starting with the top-four sum
then Gaussian directions. Used NumPy generator seed 710 separately for
the real and complex batches, with SciPy Haar bases. Eight real and four
complex trials per size, six extension solves each, including repeated
spectra. Maximized t with marginal rho-tI of a positive extension on
Sym²(C³) tensor C^d, requiring PPT on a qutrit copy and on the last
party. Replaced the eigenbasis by ascending eigenvectors of the marginal
dual oriented to positive trace. SCS tolerance 1e-6, cap 3500 iterations.
No negative value larger in magnitude than 1e-6 was seen. One complex
batch spectrum solve warned of possible inaccuracy. Neither feasibility
nor dual separation was certified by this experiment; the search is not
exhaustive and is not a test of the theorem.

The constructive route instead paired a common local lower bound for
the rectangle and its transpose with a filtered singular-value expansion
on the wings. A scalar lower bound loses the endpoint. The corner estimate
uses the direction of the off-diagonal column of a projector rather than
only its norm. The final replay uses only exact rational field arithmetic.
Run `python3 -I -S verify_certificate.py` (without `-O`/`-OO`) and compare with
the recorded output.
