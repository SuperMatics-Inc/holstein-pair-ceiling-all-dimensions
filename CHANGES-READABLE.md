# Readable revision record

Revision date: 30 November 2026. Baseline: `origin/main` at
`82eacfb380df9d64a846879c3216326a9198b2d3`.

The deposited manuscript had 15 pages, size 160763 bytes and SHA-256
`3dfdcf009cd20cf115b32570c195ef86dc07b74a3994e01eebad204d35f6108c`. The readable
revision has 18 pages, size 208622 bytes and SHA-256
`1b73c61f3aedd42879f0652dddd825861c4410b419d186994c2bb836cff3e97b`. The revision is
local and has not been deposited; the preprint and replay DOIs continue to identify their
original deposits.

## Manuscript organization

The Overview and results table identify the finite-volume correlator as grand-canonical,
give its prefactors and decay rate, and express the ceilings in energy units as bounds on
`k_B T_pair`. The canonical row limits both kinds of canonical states to translation-invariant
thermodynamic limits at interior density. The Overview defines the notation before the table
and uses an Organisation paragraph to point to the proofs. The exact theorems and corollary
remain under “Model, statements and comparison”; “Proof idea and scope” gives the proof sketch.
The full derivations and proofs remain in Appendices A through J. All 15 theorem-like
statements, including eight lemmas and four propositions, match under the comparison below.

The model defines phonon momentum, phonon displacement, oscillator mass and spin-resolved
site occupancy before the Hamiltonian. The README defines its notation before stating the
bounds and defines the plot coefficient before the plot. It keeps the exact cubic comparison
ratios and marks their decimals as approximations.

## Figures and sources

- `paper/figures/argument-map.pdf` is the schematic proof roadmap. Its nodes and order follow
  the argument and appendix structure in `paper/main.tex`; the arrow from dimensional bounds
  leads to the polymer criterion. It introduces no measured or simulated values.
- `paper/figures/dimension-ceilings.pdf` plots the exact general-dimensional bounds
  `C_all(d) = 5750 d^3` and `C_even(d) = 4600 d^3` at integers `d = 1,...,8`, not the
  sharper cubic bounds. The earlier all-size formula `C_old(d) = 442368 d^2 (d + 1)^2`
  applies to integer `d >= 3` and is plotted only at integers `d = 3,...,8`. These are
  theorem bounds, not measurements. The caption cites the theorem, formula and source.
  `paper/figures/dimension-ceilings.png` is the README export of that plot.
- `paper/figures/make_figures.py` generates the two vector PDFs and the PNG export from the
  source proof structure and exact formulas.

## Bibliography and build checks

Page ranges render with “to”; the Lang-Firsov title uses a hyphen. No bibliographic facts
changed. CI checks the tracked and rebuilt PDF text and public source prose for en and em
dashes. Both CI jobs retain their exact-byte pins for the current manuscript artifacts;
the existing replay pins and assertions are unchanged.

Review r3: the CI paper artifact now includes `figures/argument-map.pdf` and
`figures/dimension-ceilings.pdf` alongside `main.pdf`, `main.tex`, and `refs.bib`. A clean
scratch tree containing exactly those five files compiled with Tectonic 0.17.0 and
`SOURCE_DATE_EPOCH=1795132800` (exit 0). The output was byte-identical to `paper/main.pdf`.
No manuscript, figure, citation, or replay pins changed; the manifest pins the updated
workflow and build documentation. No hosted CI or artifact upload ran for this check.

## Statement corrections

In Proposition “Dimension-free joint budget,” the sole change is punctuation in an inclusive
equation range:

- Old: `\eqref{eq:generalparams}--\eqref{eq:generalsource}`
- New: `\eqref{eq:generalparams} through \eqref{eq:generalsource}` (line-wrapped in source).

Both endpoints and the inclusive range are unchanged. No mathematical correction was made.
The README omits the punctuation-only note; the deposit provenance and disclosures are unchanged.

## Protected statement comparison

Command, run from the repository root:

```sh
python -B - <<'PY'
import collections
import re
import subprocess
from pathlib import Path

names = ('theorem', 'lemma', 'proposition', 'corollary', 'conjecture', 'definition')
env = re.compile(rb'\\begin\{(' + b'|'.join(name.encode() for name in names) + rb')\}(.*?)\\end\{\1\}', re.S)
refs = re.compile(rb'\\(?:label|ref|eqref)\s*\{[^}]*\}')
ranged_refs = re.compile(rb'\\eqref\{eq:generalparams\}(?:--| through\s+)\\eqref\{eq:generalsource\}')

def statements(source, *, allow_range_punctuation=False):
    out = []
    for kind, body in env.findall(source):
        if allow_range_punctuation and kind == b'proposition' and body.startswith(b'[Dimension-free joint budget]'):
            body, count = ranged_refs.subn(b'equation-range', body)
            assert count == 1
        out.append((kind.decode(), b' '.join(refs.sub(b'', body).split())))
    return collections.Counter(out)

def baseline(path):
    return subprocess.check_output(['git', '-C', '.', 'show', f'origin/main:{path}'])

origin = baseline('paper/main.tex')
readable = Path('paper/main.tex').read_bytes()
old_statements, new_statements = map(statements, (origin, readable))
before = sum((old_statements & new_statements).values())
assert before == 14
assert statements(origin, allow_range_punctuation=True) == statements(readable, allow_range_punctuation=True)

ai = re.compile(rb'\\section\*\{AI assistance\}.*?(?=\\appendix)', re.S)
assert ai.search(origin)[0] == ai.search(readable)[0]
disclosure = b'This preprint has not been peer reviewed.'
assert origin.count(disclosure) == readable.count(disclosure) == 1
heading = b'## Review and AI assistance\n'
assert baseline('README.md').split(heading, 1)[1] == Path('README.md').read_bytes().split(heading, 1)[1]

for label, items in (('origin', old_statements), ('readable', new_statements)):
    counts = collections.Counter(kind for kind, _ in items.elements())
    assert sum(counts.values()) == 15
    summary = ', '.join(f'{kind}={counts[kind]}' for kind in names)
    print(f'{label} counts: {summary}')
print(f'normalized match before the punctuation exception: {before}/15')
print('normalized match after the punctuation exception: 15/15')
print('manuscript and README disclosure blocks: byte-identical')
PY
```

Output:

```text
origin counts: theorem=2, lemma=8, proposition=4, corollary=1, conjecture=0, definition=0
readable counts: theorem=2, lemma=8, proposition=4, corollary=1, conjecture=0, definition=0
normalized match before the punctuation exception: 14/15
normalized match after the punctuation exception: 15/15
manuscript and README disclosure blocks: byte-identical
```

The comparison normalizes whitespace and `\label`, `\ref` and `\eqref` commands and compares
the statement multiset. The second pass normalizes only the range in “Dimension-free joint
budget.” The disclosure blocks are compared as bytes without normalization.
