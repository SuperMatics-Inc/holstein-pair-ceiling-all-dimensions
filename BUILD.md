# Readable revision build record

Readable revision, 30 November 2026. The original preprint and replay supplement remain the
version 1.0.0 deposits identified by the DOIs in `README.md` and `CITATION.cff`. This repository
also contains a local readable manuscript revision that has not been deposited. Its PDF is
18 pages, compared with 15 pages in the original preprint. The replay program and its
certificate inputs are unchanged.

## Current artifact sizes and digests

| File | Size (bytes) | SHA-256 |
| :-- | --: | :-- |
| `paper/main.tex` | 52478 | `aa6ca75cd7c4f6e7c77d432b5b8ceeeeea5d14befe75465a72e1398989928fe8` |
| `paper/refs.bib` | 2373 | `3680bc691d6d6b33b63370e3e7ccb08e71f9792f750edc5f5f665a60fcdc6104` |
| `paper/main.pdf` | 208622 | `1b73c61f3aedd42879f0652dddd825861c4410b419d186994c2bb836cff3e97b` |
| `paper/figures/make_figures.py` | 4993 | `4ee0cd28d2432b4f37d5ba3b78a2b6bbf6a40966b7e1c2c81b1ead4fd6955e4e` |
| `paper/figures/argument-map.pdf` | 20055 | `041c8431054652a143abc0a796ce0def96f55d42c15116fae77498e711834226` |
| `paper/figures/dimension-ceilings.pdf` | 19382 | `ada0625ba8d3495f33dc3f215a8992b00570e16d751c3017ef46ff06ac8143d9` |
| `paper/figures/dimension-ceilings.png` | 52898 | `18f2db11921cdcb295b02a0841b3f8024cdaee0837f036132195dabe61594fb3` |
| `replay/replay.py` | 22466 | `9f447e681545357281b316b43fa483e9d41631990c4f9644ce25375c1fa4a84b` |
| `replay/README.md` | 4694 | `95580bf4df44c3671c5eeeb80ad5d4896d7a6c33f1a928450b61fecb2042f78b` |
| `replay/SHA256SUMS` | 152 | `3fe3d409a01a297120e27d45a24be7d333c93771c158bd94d8c82a0b7a143bb2` |

The previous deposited PDF was 160763 bytes with SHA-256
`3dfdcf009cd20cf115b32570c195ef86dc07b74a3994e01eebad204d35f6108c`. The current
manuscript replaces that tracked PDF with the readable revision. `MANIFEST.sha256` covers
every tracked file except itself; `replay/SHA256SUMS` continues to pin the unchanged replay
files.

## Manuscript build

The revision was built with Tectonic 0.17.0 and the bundled TeX distribution. The epoch is
fixed at `SOURCE_DATE_EPOCH=1795132800` (2026-11-20T00:00:00Z).

From the repository root, rebuild the manuscript with the tracked figures:

```sh
mkdir -p paper/_build
SOURCE_DATE_EPOCH=1795132800 tectonic -X compile paper/main.tex --keep-logs --outdir paper/_build
```

To regenerate the figures separately, run
`SOURCE_DATE_EPOCH=1795132800 python -B paper/figures/make_figures.py` with Matplotlib.

The figure script writes the proof roadmap and exact dimension-ceiling plot as vector PDFs,
plus the dimension-ceiling PNG used in the README. The plot uses the general-dimensional
theorem formulas at integers `d = 1,...,8` and the earlier all-size formula at integers
`d = 3,...,8`. These are bounds, not measurements. The roadmap reflects the source's proof
structure.

The observed Tectonic build exited 0. Its log has 0 `Overfull` lines, 0 `Underfull` lines, no
undefined references or citations, and no TeX warnings. The output is 18 pages and its SHA-256
is `1b73c61f3aedd42879f0652dddd825861c4410b419d186994c2bb836cff3e97b`. The CI paper job
rebuilds the manuscript, checks its extracted text against the tracked PDF, and runs
`ci/verify_text.py` on the title, identifiers, theorem constants and peer-review disclosure.

The `holstein-pair-ceiling-all-dimensions-paper` CI artifact contains `main.pdf`, `main.tex`,
`refs.bib`, `figures/argument-map.pdf`, and `figures/dimension-ceilings.pdf`. Run the pinned
compile command from the extracted artifact root, without the `paper/` prefix. Both figure
PDFs are inputs; the README PNG and the figure generator are not needed to rebuild the paper.

## Statement comparison and reference normalization

`CHANGES-READABLE.md` records the command and output for comparing all theorem-like
environments in `origin/main:paper/main.tex` with the readable source. The comparison ignores
whitespace and `\label`, `\ref` and `\eqref` commands, and canonicalizes one equation-reference
range in the dimension-free joint-budget proposition: TeX `--` becomes the word `through` to
avoid an en dash. Its inequalities, conditions and hypotheses are unchanged; all other
statement content matches. The revision brings the two pair-clustering theorems and
canonical-limit corollary forward into the overview and results table; it retains all eight
lemmas and four propositions in the appendix proofs. The original AI assistance paragraph and
peer-review sentence remain byte-identical.

## Replay

`replay/replay.py` needs Python 3.12 or later and nothing else: no third-party package, no data
file, no network and no random seed. From the repository root:

```sh
python -B replay/replay.py
python -B replay/replay.py --verify
python -B replay/replay.py --mutants
```

The three replay modes and their exact expected outputs are documented in `README.md` and
`replay/README.md`. Their source, data and digest list are unchanged from the deposited
supplement.

## Continuous integration and byte custody

`.github/workflows/ci.yml` pins the Tectonic release archive, sets the fixed epoch, checks the
build log and PDF text, verifies both manifests, creates a clean Git archive and runs the
replay modes on its unpacked copy. `MANIFEST.sha256` lists every tracked file except itself;
`replay/SHA256SUMS` lists the two replay files. Verify them with:

```sh
sha256sum -c MANIFEST.sha256
(cd replay && sha256sum -c SHA256SUMS)
```
