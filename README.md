# Pinning increasing families with limited overlap

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University). Correspondence via robin@vaionex.com.

[Preprint](Limited-Overlap.pdf) · [LaTeX source](Limited-Overlap.tex) · [Immutable release](https://github.com/Kohze/kahn-kalai-limited-overlap/releases/tag/v1.0.0)

We study how many coordinates must be fixed to one to raise the probability of an increasing event. Theorem 1 bounds the cost in terms of pivotal probabilities, certificate size and support intersections. Theorem 3 gives the asymptotically sharp size coefficient $(1+o(1))e^C$ for monotone CNFs of width at most $C^3$ with pairwise intersections of bounded size. A variable can occur in arbitrarily many clauses.

[David Turturean](https://hexagonmath.org/2612.13451v1) proved [Kahn and Kalai’s inverse conjecture 6(a)](https://arxiv.org/abs/math/0603218v2) in general. His weighted inequality is used in Theorem 3 at high bias. Our restricted result addresses his question on optimal constants. The sharp coefficient for unrestricted families remains open. Corollary 4 uses the [biased-cube stability theorem](https://github.com/Kohze/biased-cube-isoperimetry/blob/fd6079d65d1e4993ffa1fa7df5856bcf4c5d72d6/Biased-Cube.tex).

## Reproduction

Run the following in a fresh copy using Python 3.10 or later and a TeX installation with Latin Modern, microtype and the standard AMS packages.

~~~text
python -B verify.py
pdflatex -no-shell-escape -halt-on-error Limited-Overlap.tex
pdflatex -no-shell-escape -halt-on-error Limited-Overlap.tex
pdflatex -no-shell-escape -halt-on-error Limited-Overlap.tex
~~~

The verifier checks file hashes before comparing the finite tests with checks.txt. The 2,148 tests include all 166 nonconstant monotone functions on four bits and seeded examples of overlapping constraints. The tests use floating-point arithmetic and do not establish the theorems.

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, exposition, proof checking and computational tests. This preprint awaits independent mathematical and author review.
