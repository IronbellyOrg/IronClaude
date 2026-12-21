"""Throwaway measurement for issue 1153 (diagnosis only; never part of the suite).

Runs entirely inside pytest's tmp_path against a local bare repository (no network, no
remote of this project). Measures what `ls-remote` prints and exits with for:
  A) the exact branch present,
  B) the exact branch deleted but a decoy ref `refs/heads/refs/heads/<branch>` present,
  C) the branch deleted and nothing else present.
The result is printed with `-s` and returned through assertions on the three claims the
Tier 2 cards disagree about.
"""

import json
import os
import subprocess


def _run(args, cwd, env):
    p = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True)
    return {"rc": p.returncode, "out": p.stdout, "err": p.stderr}


def test_ls_remote_tail_match_and_exit_codes(tmp_path):
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.invalid",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.invalid",
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_SYSTEM": "/dev/null",
    }
    origin = tmp_path / "origin.git"
    work = tmp_path / "work"
    _run(["git", "init", "--bare", str(origin)], tmp_path, env)
    _run(["git", "init", str(work)], tmp_path, env)
    (work / "f").write_text("x")
    _run(["git", "add", "f"], work, env)
    _run(["git", "commit", "-m", "c"], work, env)
    _run(["git", "remote", "add", "origin", str(origin)], work, env)

    ver = _run(["git", "--version"], work, env)
    pat = "refs/heads/fix/x"

    _run(["git", "push", "origin", "HEAD:refs/heads/fix/x"], work, env)
    a_plain = _run(["git", "ls-remote", "origin", pat], work, env)
    a_exit = _run(["git", "ls-remote", "--exit-code", "origin", pat], work, env)

    _run(["git", "push", "origin", "--delete", "fix/x"], work, env)
    c_plain = _run(["git", "ls-remote", "origin", pat], work, env)
    c_exit = _run(["git", "ls-remote", "--exit-code", "origin", pat], work, env)

    decoy = _run(["git", "push", "origin", "HEAD:refs/heads/refs/heads/fix/x"], work, env)
    b_plain = _run(["git", "ls-remote", "origin", pat], work, env)
    b_exit = _run(["git", "ls-remote", "--exit-code", "origin", pat], work, env)

    result = {
        "git_version": ver["out"].strip(),
        "A_present": {"plain": a_plain, "exit_code": a_exit},
        "C_deleted_nothing_else": {"plain": c_plain, "exit_code": c_exit},
        "B_deleted_decoy_present": {"decoy_push_rc": decoy["rc"], "plain": b_plain, "exit_code": b_exit},
    }
    print("MEASURE " + json.dumps(result))

    assert a_exit["rc"] == 0 and "refs/heads/fix/x" in a_plain["out"]
    assert c_exit["rc"] == 2 and c_plain["out"] == ""
    # The question under test: does the decoy satisfy the pattern (tail match)?
    print("DECOY_MATCHES_PATTERN=" + str("refs/heads/refs/heads/fix/x" in b_plain["out"]))
    print("DECOY_EXIT_CODE_RC=" + str(b_exit["rc"]))
