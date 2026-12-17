"""Copy the read inspected runner into a fresh task-owned evidence directory."""
from pathlib import Path
import os
root = Path.cwd().resolve()
old = root / '.dev/issues/1162/own-environment-verification-20261208-2124/full-verification'
out = Path(__file__).resolve().parent / 'validation'
out.mkdir(exist_ok=False)
runner = (old / 'run_checks.py').read_text()
assert runner.count('assert root == out.parents[4]') == 1
runner = runner.replace('assert root == out.parents[4]', 'assert root == out.parents[5]')
launch = (old / 'launch.sh').read_text()
old_rel = '.dev/issues/1162/own-environment-verification-20261208-2124/full-verification'
new_rel = str(out.relative_to(root))
assert launch.count(old_rel) == 1
launch = launch.replace(old_rel, new_rel)
for name, text in [('run_checks.py', runner), ('launch.sh', launch),
                   ('make-shell.sh', (old / 'make-shell.sh').read_text())]:
    with (out / name).open('x') as stream:
        stream.write(text)
    if name.endswith('.sh'):
        os.chmod(out / name, 0o755)
print(out)
