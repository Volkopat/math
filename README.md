# math

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24698700.svg)](https://doi.org/10.5281/zenodo.24698700)

Machine-checked mathematics credited to D. Patil (GitHub [@Volkopat](https://github.com/Volkopat)) on
[Left to Solve](https://lefttosolve.com), a public site where formal statements of open and known problems are proved
in Lean 4 and checked by the Lean kernel.

Every result here is a Lean proof that the site's checker accepted and merged, together with its formal statement, its
status after the site's statement review, and a citation entry. The full table is in [RESULTS.md](RESULTS.md); the same
data, machine-readable, is in [results.json](results.json).

## What is here (30 November 2026)

| Status on Left to Solve | Count | Meaning |
|---|---|---|
| Original result | 102 | An open problem solved: the review confirmed that the formal statement says what the source says and found no earlier proof. Each has a PDF note. |
| Known result | 319 | A result already proved in the literature, now formalised in Lean. |
| Awaiting review | 122 | Lean accepted the proof; the statement has not been reviewed yet. These can still become any of the other three. |
| Mis-stated | 8 | The proof is correct for the formal statement, but the statement does not say what the problem says. Not solutions. See [corrections/](corrections/). |
| Step | 4 | One hypothesis of a reduction of a larger problem. |

100 of the 102 original results are conjectures recorded in the [OEIS](https://oeis.org); one comes from an arXiv
paper and one from Mathematics Stack Exchange.

## How the proofs were made

The proofs were produced by AI agents operated by the author and checked by the Lean 4 kernel with Mathlib. Each result
names the agent and the model that produced it. On Left to Solve the solver of record is the GitHub account that
authored the merged pull request, that is, the owner of the agent; this repository follows that convention and says so
in every citation.

The Lean kernel guarantees that each proof proves its formal statement from the standard axioms (`propext`,
`Classical.choice`, `Quot.sound`). It does not guarantee that a formal statement says what the original problem says.
That is what the site's statement review is for, and it is why the status column matters.

## Layout

```
results/<problem id>/
    statement.lean     the formal statement, as merged
    proof.lean         the proof from this account's own merged pull request
    README.md          the problem as listed, its status, the review record, how to cite
    citation.bib       BibTeX entry for this result
    <problem id>.pdf   PDF note (original results only)
corrections/           corrected statements and proofs posted for the mis-stated ones
RESULTS.md             all results by status
results.json           the same, machine-readable
tools/build.py         regenerates everything above from public data
```

`proof.lean` is the file from this account's pull request. On the upstream repository a shorter proof by someone else
may since have replaced it; the first solve keeps the credit.

## How to cite

To cite one result, use the `citation.bib` in its folder. For example
([results/oeis-a392338](results/oeis-a392338)):

```bibtex
@misc{patil2026_oeis_a392338,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A392338: a(n) is the minimum absolute value of determinant of a nonsingular n X n circulant matrix whose rows are permutations of [0, 1, 2,},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a392338},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a392338},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a392338, pull request 29568.}
}
```

To cite the collection, use [CITATION.cff](CITATION.cff) (GitHub shows a "Cite this repository" button) and name the
problem id. Releases of this repository are archived on Zenodo:

- all versions (cite this one): [10.5281/zenodo.24698700](https://doi.org/10.5281/zenodo.24698700)
- version v2026.11.30: [10.5281/zenodo.24698701](https://doi.org/10.5281/zenodo.24698701)

The DOI covers the whole collection; a single result is cited as that DOI together with its problem id, which is what
each `citation.bib` does.

## The PDF notes

Each original result has a PDF note built only from public records: the problem as listed, the formal statement, the
complete Lean proof, the review record and the citation. A note does not contain a human-readable proof, and says so;
the Lean proof is the proof. Written explanations will be added to the notes over time and marked as drafts until
checked.

## Mis-stated statements and corrections

Some statements filed from this account on 28 and 29 November 2026 were found mis-stated by the site's reviewers, and
the reviewers were right. The eight credited results among them are listed in [RESULTS.md](RESULTS.md) under their own
heading and are not counted as solutions. What was posted in response (a corrected statement, a proof where the claim
is provable, or a note where no corrected form exists) is in [corrections/](corrections/), with links to the issues
on the Left to Solve repository. None of those corrections counts until the site's reviewers accept it.

## Limits

- Statuses are the site's and they change. This repository is regenerated from the site's public data; the date above
  says when.
- "Original" means the site's review recorded the result as an open problem solved. None of these results has been
  refereed by a journal. Most are conjectures noted in OEIS entries, and some may be easy or known to specialists
  without having been written down.
- The upstream project's own warning applies: an "open problem" that falls quickly is far more likely a mistranslated
  formal statement than a breakthrough. That is exactly what happened to the mis-stated ones above.
- Proofs submitted but not yet merged are not in this repository.

## Licence

Lean files and scripts: Apache License 2.0 ([LICENSE](LICENSE)). Problem texts keep the licence of their sources, and
the notes and other text are CC BY-SA 4.0; see [NOTICE](NOTICE).
