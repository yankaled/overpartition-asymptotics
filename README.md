# Asymptotics for overpartitions with parts separated by parity

[Manuscript](overpartitions.pdf) · [LaTeX](overpartitions.tex) · [Report a correction](https://github.com/yankaled/overpartition-asymptotics/issues/new)

An overpartition allows the first occurrence of a part size to carry a mark. Put all even parts below all odd parts, or reverse the order. Allow or forbid repetitions separately in each class. Finally, allow marks everywhere or only in unrestricted classes. These choices give sixteen counting rules.

Theorem 1 gives a common formula for [Bringmann, Cossaboom and Craig, §5, Question (1)](https://doi.org/10.4153/S0008439525101616). It uses their counting definitions. Page 2 explains discrepancies in three printed series. Two modified cases already reduce to ordinary counts.

## Why parity matters

Splitting at the largest lower part produces a sum of products. In Fourier inversion, contributions near both 1 and −1 can survive. In some families the leading factor therefore changes between even and odd indices. Section 4 also treats the two ordinary ratios in [Alanazi et al., Remark 10.6](https://arxiv.org/pdf/2611.38934v1#page=20).

## Reproduction

The first program computes integer counts and compares them with floating-point estimates. The second checks all sixteen rules against direct enumeration through size 16 and evaluates the two ratios through 2,401.

Run from the repository root with Python 3.11 or later and assertions enabled.

```sh
python3 check.py 3600
python3 verify.py
```

Build with a current TeX Live installation and latexmk.

```sh
latexmk -pdf -halt-on-error overpartitions.tex
```

## Acknowledgment and citation

This work was developed with assistance from OpenAI Codex (GPT-6.3 Astra). Corrections are welcome.

[*Asymptotics for overpartitions with parts separated by parity*](https://github.com/yankaled/overpartition-asymptotics/tree/v1.0.0). Research manuscript, version 1.0.0, 13 December 2026.
