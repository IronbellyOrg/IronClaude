"""Reuse the inspected identity/outcome parser without touching historical outputs."""
from pathlib import Path
root = Path.cwd().resolve()
old = root / '.dev/issues/1162/own-environment-verification-20261208-2124/full-verification/verify_evidence.py'
out = Path(__file__).resolve().parent / 'validation/verify_evidence.py'
text = old.read_text()
assert text.count('root = out.parents[4]') == 1
with out.open('x') as stream:
    stream.write(text.replace('root = out.parents[4]', 'root = out.parents[5]'))
print(out)
