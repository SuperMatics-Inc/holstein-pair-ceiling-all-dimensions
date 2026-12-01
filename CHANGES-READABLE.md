# Readable revision record

Revision date: 30 November 2026. Baseline: `origin/main` at
`82eacfb380df9d64a846879c3216326a9198b2d3`.

The deposited manuscript had 15 pages, size 160763 bytes and SHA-256
`3dfdcf009cd20cf115b32570c195ef86dc07b74a3994e01eebad204d35f6108c`. The readable
revision has 17 pages, size 205500 bytes and SHA-256
`4aeb59e29692e834aa5fc0394fbd2c1ae489803e7d2a5d218044bfc146c7980a`. The revision is
local and has not been deposited; the preprint and replay DOIs continue to identify their
original deposits.

## Manuscript organization

The opening Overview and Results at a glance table state the central results and their
conditions in plain language. The exact cubic and general-dimensional theorem statements and
the canonical-limit corollary remain in the main text under “Model, statements and
comparison”; the short “Proof idea and scope” subsection gives the route and appendix
pointers. The full derivations and proofs remain in Appendices A through J. All 15
theorem-like statements, including eight lemmas and four propositions, are preserved under
the normalized comparison below.

## Figures and sources

- `paper/figures/argument-map.pdf` is the schematic proof roadmap. Its nodes and order follow
the argument and appendix structure in `paper/main.tex`; it introduces no measured or
simulated values.
- `paper/figures/dimension-ceilings.pdf` plots the exact formulas
  `C_all(d) = 5750 d^3` and `C_even(d) = 4600 d^3` from the general-dimensional theorem, and
  the earlier all-size formula `C_old(d) = 442368 d^2 (d + 1)^2`, for integer `d = 1,...,8`.
  These are theorem bounds, not measurements. The caption cites the theorem, formula and
  source. `paper/figures/dimension-ceilings.png` is the README export of that plot.
- `paper/figures/make_figures.py` generates the two vector PDFs and the PNG export from the
  source proof structure and exact formulas.

## Protected statement comparison

Command, run from the repository root:

```sh
python -B - <<'PY'
import collections
import re
import subprocess
from pathlib import Path

names = ('theorem', 'lemma', 'proposition', 'corollary', 'conjecture')
env = re.compile(r'\\begin\{(' + '|'.join(names) + r')\}(.*?)\\end\{\1\}', re.S)
refs = re.compile(r'\\(?:label|ref|eqref)\s*\{[^}]*\}')
ranged_refs = re.compile(r'\\eqref\{eq:generalparams\}\s*(?:--|through)\s*\\eqref\{eq:generalsource\}')

def statements(text):
    out = []
    for kind, body in env.findall(text):
        body = ranged_refs.sub('equation-range', body)
        out.append((kind, ' '.join(refs.sub('', body).split())))
    return out

def counts(items):
    return collections.Counter(kind for kind, _ in items)

origin = subprocess.check_output(['git', 'show', 'origin/main:paper/main.tex'], text=True)
readable = Path('paper/main.tex').read_text(encoding='utf-8')
old_statements = statements(origin)
new_statements = statements(readable)
assert collections.Counter(old_statements) == collections.Counter(new_statements)

ai_pattern = re.compile(r'\\section\*\{AI assistance\}.*?(?=\\section|\\appendix|\\end\{document\})', re.S)
assert ai_pattern.search(origin).group(0) == ai_pattern.search(readable).group(0)
disclosure = re.compile(r'(?m)^This preprint has not been peer reviewed\.$')
assert disclosure.findall(origin) == disclosure.findall(readable) == ['This preprint has not been peer reviewed.']

for label, items in (('origin', old_statements), ('readable', new_statements)):
    summary = ', '.join(f'{kind}={counts(items)[kind]}' for kind in sorted(counts(items)))
    print(f'{label} counts: {summary}')
print(f'normalized statement comparison: PASS ({len(old_statements)} statements match)')
print('AI assistance block: byte-identical')
print('peer-review sentence: exactly once and byte-identical')
PY
```

Output:

```text
origin counts: corollary=1, lemma=8, proposition=4, theorem=2
readable counts: corollary=1, lemma=8, proposition=4, theorem=2
normalized statement comparison: PASS (15 statements match)
AI assistance block: byte-identical
peer-review sentence: exactly once and byte-identical
```

The comparison extracts every theorem, lemma, proposition, corollary and conjecture
environment from `origin/main:paper/main.tex` and the readable source. It normalizes
whitespace and `\label`, `\ref` and `\eqref` commands before comparing the full
statement multiset. In the dimension-free joint-budget proposition, one equation-reference
range uses the word `through` instead of TeX `--` to avoid an en dash; the comparison
normalizes that specific reference range only. Its inequalities, conditions and hypotheses
are otherwise unchanged. The AI assistance block and peer-review sentence are checked
separately without normalization.
