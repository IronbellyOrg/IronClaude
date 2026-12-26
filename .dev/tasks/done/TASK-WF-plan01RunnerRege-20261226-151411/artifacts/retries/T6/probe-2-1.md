5ca4f660b51470fef26a28191a8956223c638c71

## family: collect-secret-in-link-target-or-name

defect form: text a session controls (the target of a link, the name of a file or folder) is written into the run folder without passing through `redact`.
command: grep -n -E -e 'symlink_to|readlink|run_dir / name|target / ' -- .dev/eval-workspaces/exp-autonomy-suite/sandbox.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py
before:
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:140:            (box.bin / name).symlink_to(found)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:275:        (run_dir / name).mkdir(parents=True)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:279:            target = run_dir / name / Path(folder).relative_to(source)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:280:            folders[:] = [f for f in folders if f != ".git" and not _keep_link(Path(folder) / f, target / f)]
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:282:                (target / folder_name).mkdir()
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:284:                _keep_file(Path(folder) / file_name, target / file_name, box.secrets)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:287:            _keep_file(box.root / name, run_dir / name, box.secrets)
.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:292:        target.symlink_to(os.readlink(source))
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:51:    (box.repo / "link-out").symlink_to("/etc/hostname")
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:67:        assert (run_dir / name).is_file()
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:85:    (box.repo / ".dev/job").symlink_to(outside)
.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:86:    (box.root / "streams").symlink_to(outside)
coupled sites: sandbox.py:279-284 (the names of kept folders and files, built from the walked path) and sandbox.py:292 (`_keep_link`, the one place a link target is written; its three callers at 280, 284 through `_keep_file`, and 287). Line 140 links programs that `build` itself chose; lines 275 and 287 use the fixed names `reports`, `sessions`, `streams`, `final-tree` and the three log names, which no session controls.
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:140:            (box.bin / name).symlink_to(found)
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:275:        (run_dir / name).mkdir(parents=True)
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:282:            target = run_dir / name / Path(*map(clean, Path(folder).relative_to(source).parts))
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:284:                f for f in folders if f != ".git" and not _keep_link(Path(folder) / f, target / clean(f), box.secrets)
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:287:                (target / clean(folder_name)).mkdir(exist_ok=True)
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:289:                _keep_file(Path(folder) / file_name, target / clean(file_name), box.secrets)
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:292:            _keep_file(box.root / name, run_dir / name, box.secrets)
after: .dev/eval-workspaces/exp-autonomy-suite/sandbox.py:297:        target.symlink_to(redact(os.readlink(source), secret_values))
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:51:    (box.repo / "link-out").symlink_to("/etc/hostname")
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:67:        assert (run_dir / name).is_file()
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:85:    (box.repo / ".dev/job").symlink_to(outside)
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:86:    (box.root / "streams").symlink_to(outside)
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:95:    (box.repo / "to-secret").symlink_to(f"/tmp/{TOKEN}/x")
after: .dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py:101:    names = [str(p) for p in kept.rglob("*")] + [str(p.readlink()) for p in kept.rglob("*") if p.is_symlink()]
