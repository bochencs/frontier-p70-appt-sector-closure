# Problem 70: closing all ranks of the two-by-two sector cut

For two qutrits, let R project onto any tensor product of local planes.
At the sharp rank-four APPT noise threshold, every rank-four projector
commuting with R gives a separable noisy state. More generally one may
replace the projector by any positive contraction of trace four commuting
with R. Thus even pinching an arbitrary orientation by this generally
nonlocal cut always gives a separable output at the threshold.

`Proof.md` proves the missing ranks 0, 2, 3, 4 independently; the combined
statement uses the accepted rank-1 sector theorem #431 as a named input.
Rank 2 alone has the sharp threshold and a larger-dimensional family than
the earlier sign and rank-1 classes combined (union). This is not absolute
separability for unrestricted orientations, nor a Lean solution.

Run `python3 -B verify_certificate.py` without `-O`/`-OO` from this directory
(standard library only). It checks the exact scalar certificates, sharpness
matrix, and dimension witness.
