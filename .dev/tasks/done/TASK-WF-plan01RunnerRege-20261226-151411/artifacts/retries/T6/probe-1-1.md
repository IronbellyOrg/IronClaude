5ca4f660b51470fef26a28191a8956223c638c71

## family: collect-redaction-skipped-on-bad-utf8

defect form: a kept file is written without passing through `redact` because decoding it failed.
command: grep -n -E -e 'decode\(' -- .dev/eval-workspaces/exp-autonomy-suite/sandbox.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py
before:
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:187:        raise SandboxError("E-WORKFLOW-COMMIT", archive.stderr.decode(errors="replace").strip())
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:194:            raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:256:    files = {f"suite/{name}": suite_dir / name for name in listed.stdout.decode().split("\0") if name}
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:299:        data = redact(data.decode("utf-8"), secret_values).encode("utf-8")
coupled sites: sandbox.py:299-302 only (`_keep_file`, the one place a kept file is written). Lines 187 and 194 decode an error message of git and line 256 a list of file names; none of them writes a kept file.
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:187:        raise SandboxError("E-WORKFLOW-COMMIT", archive.stderr.decode(errors="replace").strip())
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:194:            raise SandboxError("E-PATCH", applied.stderr.decode(errors="replace").strip())
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:256:    files = {f"suite/{name}": suite_dir / name for name in listed.stdout.decode().split("\0") if name}
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:300:    text = source.read_bytes().decode("utf-8", "surrogateescape")

## family: collect-follows-source-link

defect form: a folder that is itself a link, or is reached through a link, is walked and its target copied.
command: grep -n -E -e 'os\.walk|is_symlink|rglob' -- .dev/eval-workspaces/exp-autonomy-suite/sandbox.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py
before:
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:214:        for path in (claude / folder).rglob("*.md"):
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:258:    files.update({f"repo/suite/{p.relative_to(owned).as_posix()}": p for p in owned.rglob("*")})
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:276:        for folder, folders, names in os.walk(source):  # links are kept as links, never followed
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:289:    if source.is_symlink():
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:291:    return source.is_symlink()
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:309:    if not re.fullmatch(r"job-[0-9a-f]{8}", root.name) or root.is_symlink() or not made:
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:64:    assert (run_dir / "final-tree/link-out").is_symlink()
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:68:    kept = [p for p in run_dir.rglob("*") if p.is_file() and not p.is_symlink()]
coupled sites: sandbox.py:276 (the walk of the four source folders and its comment) and the three log files copied at sandbox.py:283-284 (`_keep_file` already keeps a linked file as a link). Line 214 walks the workflow copy that `build` itself wrote before any session ran; line 258 hashes what a path under `repo/suite/` reaches, where following a link is wanted (a changed target must change the hash); line 309 already refuses a linked job folder.
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:214:        for path in (claude / folder).rglob("*.md"):
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:258:    files.update({f"repo/suite/{p.relative_to(owned).as_posix()}": p for p in owned.rglob("*")})
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:276:        if any(p.is_symlink() for p in (source, *source.parents) if box.root in p.parents):
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:278:        for folder, folders, names in os.walk(source):  # a link inside the folder is kept as a link, not followed
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:291:    if source.is_symlink():
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:293:    return source.is_symlink()
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:308:    if not re.fullmatch(r"job-[0-9a-f]{8}", root.name) or root.is_symlink() or not made:
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:64:    assert (run_dir / "final-tree/link-out").is_symlink()
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:68:    kept = [p for p in run_dir.rglob("*") if p.is_file() and not p.is_symlink()]
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:88:    kept = [p for p in (tmp_path / "run-4").rglob("*") if p.is_file() and not p.is_symlink()]
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:91:    assert (tmp_path / "run-4/final-tree/.dev/job").is_symlink()
