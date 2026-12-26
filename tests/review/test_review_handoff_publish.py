"""Tests for /sc:handoff publication, growth handling and crash recovery.

Every run is synthetic and lives under tmp_path. No complete secret literal lives in
this file: the canary token is built at run time from a prefix and a random suffix.
Crash points are made by a child process that replaces ``os.replace`` for OUT only;
the product code has no switch for them. Nothing here calls a model or the network.
"""

from __future__ import annotations

import hashlib
import json
import re
import secrets
import stat
import string
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from pathlib import Path

import pytest

from superclaude.cli.review.handoff import publish as publish_module
from superclaude.cli.review.handoff.contract import MODEL_SECTIONS, check
from superclaude.cli.review.handoff.facts import Facts
from superclaude.cli.review.handoff.intake import capture, rehash_prefix
from superclaude.cli.review.handoff.publish import (
    GIT_COMMANDS,
    Run,
    publish,
    rerun_result,
    result_line,
    unchanged_rerun,
)
from superclaude.cli.review.handoff.runstate import RunState, load, save

ALNUM = string.ascii_letters + string.digits
FROZEN = 200
OLD = b"old handoff, written by an earlier run\n"
POLICY = "ab" * 32
GENERATED = "2026-12-23T00:00:00Z"
CRITICAL = [
    {"kind": "latest_goal", "ln": 150, "text": "finish the report"},
    {"kind": "next_requested_action", "ln": 150, "text": "write the tests"},
]


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fake_assembler(extra: str = "") -> str:
    """A draft of the nine model sections, as the assembler would write it."""
    lines: list[str] = []
    for section in MODEL_SECTIONS:
        lines.append(section.heading)
        if section.heading == "## Goal and current status":
            lines += [f"- {c['text']} (observed) [L{c['ln']}]" for c in CRITICAL]
            if extra:
                lines.append(f"- {extra} (reported) [L10]")
        elif section.heading == "## Standing instructions from the person":
            lines.append("- none (unknown) [L1-200]")
        else:
            lines.append("- nothing noted (unknown) [L1-200]")
    return "\n".join(lines) + "\n"


def reviewers(*lenses: str) -> list[dict]:
    return [
        {"reviewer_id": f"r{i}", "requested_model": f"m{i}", "lens": lens,
         "completion": "complete"}
        for i, lens in enumerate(lenses, 1)
    ]  # fmt: skip


ALL_LENSES = reviewers("support", "coverage", "operations")


def make_world(
    tmp_path: Path,
    *,
    old: bytes | None = OLD,
    draft: str | None = None,
    rounds: list[dict] | None = None,
) -> Run:
    """A reviewed run: a log of 200 lines, a draft, an OUT (or none) and a saved state."""
    log = tmp_path / "log.jsonl"
    log.write_bytes(b"".join(f"log line {n}\n".encode() for n in range(1, FROZEN + 1)))
    cap = capture(log)
    out = tmp_path / "out" / "handoff.md"
    out.parent.mkdir()
    if old is not None:
        out.write_bytes(old)
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    (run_dir / "draft-1.md").write_text(
        draft if draft is not None else fake_assembler(), encoding="utf-8"
    )
    data = {
        "human_prompts": [],
        "branches": [{"name": "feature/x", "first_ln": 1, "last_ln": 150}],
        "cwds": [{"name": "/work/tree", "first_ln": 1, "last_ln": 150}],
        "files_edited": [],
        "commands": [],
        "critical": CRITICAL,
    }
    (run_dir / "facts.json").write_text(json.dumps(data), encoding="utf-8")
    facts = Facts(data=data, path=run_dir / "facts.json", redactions={})
    state = RunState(
        run_id="hf-20261223T000000Z-abcd1234-42",
        state="reviewed",
        out=str(out),
        out_at_prepare={"exists": old is not None, "sha256": sha(old) if old else None},
        source={
            "path": cap.path,
            "covered_end": cap.covered_end,
            "covered_sha256": cap.covered_sha256,
            "captured_size": cap.captured_size,
            "pending_tail_bytes": cap.pending_tail_bytes,
            "frozen_lines": FROZEN,
            "type_histogram": {},
            "invalid_lines": 0,
        },
        policy_sha256=POLICY,
        chunks=[
            {"id": f"c{i:02d}", "ln_start": i * 10 - 9, "ln_end": i * 10,
             "fidelity": "F0", "state": "accepted"}
            for i in range(1, 17)
        ],  # fmt: skip
        rounds=rounds
        or [{"n": 1, "reviewers": ALL_LENSES, "verdict": {"decision": "accept",
                                                          "blocking_ids": []}}],
        assembler={"repair_used": False, "fallback_used": False},
    )  # fmt: skip
    save(run_dir, state)
    return Run(
        state=state,
        facts=facts,
        generated=GENERATED,
        run_dir=run_dir,
        draft=run_dir / "draft-1.md",
    )


def out_of(run: Run) -> Path:
    return Path(run.state.out)


def stored(run: Run) -> RunState:
    return load(Path(run.run_dir))


def no_tmp(run: Run) -> bool:
    return not list(out_of(run).parent.glob("*.tmp-*"))


# ---- the model path ----------------------------------------------------------


def test_a_draft_plus_the_code_built_parts_is_published(tmp_path):
    run = make_world(tmp_path)
    result = publish(run)
    assert (result.code, result.status, result.reused) == (0, "COMPLETE", False)
    text = out_of(run).read_text(encoding="utf-8")
    assert text.splitlines()[0].startswith("status:")
    assert all(command in text for command in GIT_COMMANDS)
    assert check(text, run.facts.data, FROZEN, CRITICAL, "final") == []
    headings = [line for line in text.splitlines() if line.startswith("## ")]
    assert headings[0] == "## Resume checks" and headings[-1] == "## Gaps"
    assert len(headings) == 11
    assert stat.S_IMODE(out_of(run).stat().st_mode) == 0o600
    assert no_tmp(run)
    done = stored(run)
    assert done.state == "published" and done.status == "COMPLETE"
    assert done.output_sha256 == done.publishing_sha256 == sha(out_of(run).read_bytes())
    assert not done.tail_pending and "tail_pending: false" in text
    last = result_line(result).splitlines()[-1]
    assert Path(last).is_absolute() and last == str(out_of(run))


def test_publication_works_when_out_did_not_exist(tmp_path):
    run = make_world(tmp_path, old=None)
    assert publish(run).code == 0
    assert out_of(run).read_text(encoding="utf-8").startswith("status: COMPLETE")


def test_a_draft_that_fails_check_final_ends_degraded_and_leaves_out(tmp_path):
    run = make_world(tmp_path, draft=fake_assembler().replace(" [L150]", ""))
    result = publish(run)
    assert (result.code, result.reason, result.output_unchanged) == (
        5,
        "degraded",
        True,
    )
    assert out_of(run).read_bytes() == OLD and no_tmp(run)
    fallback = Path(run.run_dir) / "degraded-handoff.md"
    assert result.diagnostic == fallback
    text = fallback.read_text(encoding="utf-8")
    assert text.startswith("status: DEGRADED")
    assert check(text, run.facts.data, FROZEN, CRITICAL, "final") == []
    done = stored(run)
    assert (done.state, done.status) == ("degraded", "DEGRADED")
    line = result_line(result)
    assert "reason=degraded output_unchanged=true" in line
    assert line.endswith(f"diagnostic={fallback}")


def test_a_run_whose_status_is_degraded_is_not_published(tmp_path):
    one = [{"n": 1, "reviewers": reviewers("support"), "verdict": {"decision": "x"}}]
    run = make_world(tmp_path, old=None, rounds=one)
    assert publish(run).code == 5
    assert not out_of(run).exists()
    assert (Path(run.run_dir) / "degraded-handoff.md").exists()


# ---- the log changed under the run -------------------------------------------


@pytest.mark.parametrize("how", ["flip a byte", "truncate"])
def test_a_changed_prefix_is_exit_3_and_out_is_untouched(tmp_path, how):
    run = make_world(tmp_path)
    log = Path(run.state.source["path"])
    data = log.read_bytes()
    log.write_bytes(
        bytes([data[0] ^ 1]) + data[1:] if how == "flip a byte" else data[:-50]
    )
    result = publish(run)
    assert (result.code, result.reason) == (3, "prefix_changed")
    assert out_of(run).read_bytes() == OLD and no_tmp(run)
    assert stored(run).state == "failed"
    assert "reason=prefix_changed output_unchanged=true" in result_line(result)


def test_a_deleted_log_is_exit_3_source_missing(tmp_path):
    run = make_world(tmp_path)
    Path(run.state.source["path"]).unlink()
    result = publish(run)
    assert (result.code, result.reason) == (3, "source_missing")
    assert out_of(run).read_bytes() == OLD and no_tmp(run)


def test_appended_bytes_give_success_with_a_pending_tail(tmp_path):
    run = make_world(tmp_path)
    log = Path(run.state.source["path"])
    with open(log, "ab") as handle:
        handle.write(b"appended line one\nand a half line")
    size = log.stat().st_size
    result = publish(run)
    assert result.code == 0
    text = out_of(run).read_text(encoding="utf-8")
    assert "tail_pending: true" in text and f"size_at_finish: {size}" in text
    assert f"covered_sha256: {run.state.source['covered_sha256']}" in text
    assert "appended line" not in text  # the document covers the covered prefix only
    done = stored(run)
    assert done.tail_pending is True and done.size_at_finish == size
    assert done.size_at_finish > done.source["captured_size"]


# ---- a secret in the final text ----------------------------------------------


def test_a_secret_in_the_final_text_is_exit_4_and_nothing_is_written(tmp_path):
    token = canary()
    run = make_world(tmp_path, draft=fake_assembler(f"the token was {token}"))
    result = publish(run)
    assert (result.code, result.reason) == (4, "secret_left")
    assert out_of(run).read_bytes() == OLD and no_tmp(run)
    assert not (Path(run.run_dir) / "degraded-handoff.md").exists()
    assert token not in result_line(result)
    assert stored(run).state == "failed"


def test_an_assignment_form_in_the_final_text_is_exit_4(tmp_path):
    value = "".join(secrets.choice(ALNUM) for _ in range(40))
    extra = "it used " + "passphrase={v}".format(v=value)
    run = make_world(tmp_path, draft=fake_assembler(extra))
    result = publish(run)
    assert (result.code, result.reason) == (4, "secret_left")
    assert out_of(run).read_bytes() == OLD and no_tmp(run)
    assert value not in result_line(result)


@pytest.mark.parametrize("template", ['pwd=token: "{v}"', "secret={v}"])
def test_text_the_publish_step_cleaned_gives_no_hit_at_its_final_check(template):
    value = "".join(secrets.choice(ALNUM) for _ in range(20))
    cleaned = publish_module._redact(template.format(v=value))
    assert value not in cleaned
    assert not publish_module.redact_text(cleaned, source_label="t").hits


@pytest.mark.parametrize("template", ["secret=\n{v}", "passphrase: \n{v}"])
def test_safe_cleans_again_after_it_joins_the_lines(template):
    value = "".join(secrets.choice(string.ascii_letters) for _ in range(30))
    safe = publish_module._safe(template.format(v=value))
    assert value not in safe
    assert not publish_module.redact_text(safe, source_label="t").hits


# ---- OUT changed or edited ----------------------------------------------------


@pytest.mark.parametrize("old", [OLD, None])
def test_out_modified_after_prepare_is_exit_7_and_the_edit_is_kept(tmp_path, old):
    run = make_world(tmp_path, old=old)
    out_of(run).write_bytes(b"written by hand after prepare\n")
    result = publish(run)
    assert (result.code, result.reason, result.output_unchanged) == (
        7,
        "out_changed",
        True,
    )
    assert out_of(run).read_bytes() == b"written by hand after prepare\n"
    assert no_tmp(run)  # the temporary file does not stay behind
    assert stored(run).state == "failed"


def test_two_publishers_of_one_out_do_not_both_succeed(tmp_path, monkeypatch):
    (tmp_path / "a").mkdir(), (tmp_path / "b").mkdir()
    first, second = make_world(tmp_path / "a"), make_world(tmp_path / "b")
    second.state.out = first.state.out  # same OUT, same bytes at prepare
    save(Path(second.run_dir), second.state)
    # threads stand in for two processes: give each its own temporary file name
    monkeypatch.setattr(publish_module.os, "getpid", threading.get_native_id)
    hash_of = publish_module._sha256_of
    both_compared = threading.Barrier(2)

    def hash_then_wait(path):
        found = hash_of(path)
        try:  # hold each publisher between its comparison and its rename
            both_compared.wait(timeout=1)
        except threading.BrokenBarrierError:
            pass  # the other one is locked out: go on alone
        return found

    monkeypatch.setattr(publish_module, "_sha256_of", hash_then_wait)
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(publish, [first, second]))
    assert sorted((r.code, r.reason) for r in results) == [(0, ""), (7, "out_changed")]
    winner = first if results[0].code == 0 else second
    assert sha(out_of(first).read_bytes()) == stored(winner).output_sha256
    assert no_tmp(first)


# ---- crash recovery -----------------------------------------------------------

CHILD = """
import json, os, sys, time
from pathlib import Path
from superclaude.cli.review.handoff import publish as P
from superclaude.cli.review.handoff.facts import Facts
from superclaude.cli.review.handoff.runstate import load

run_dir, mode = Path(sys.argv[1]), sys.argv[2]
state = load(run_dir)
facts = Facts(
    data=json.loads((run_dir / "facts.json").read_text()),
    path=run_dir / "facts.json",
    redactions={},
)
run = P.Run(state=state, facts=facts, generated=sys.argv[3], run_dir=run_dir,
            draft=run_dir / "draft-1.md")
real = os.replace


def replace(src, dst):
    if str(dst) != state.out:  # run state files go through unchanged
        return real(src, dst)
    if mode == "after_rename":
        real(src, dst)
    print("READY", flush=True)
    time.sleep(120)


os.replace = replace
P.publish(run)
"""


def crash(tmp_path: Path, run: Run, mode: str) -> None:
    """Run ``publish`` in a child that stops at the rename and is killed there."""
    script = tmp_path / "crash_child.py"
    script.write_text(CHILD, encoding="utf-8")
    child = subprocess.Popen(
        [sys.executable, str(script), str(run.run_dir), mode, GENERATED],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        assert child.stdout is not None
        line = child.stdout.readline()
        assert line.strip() == "READY", line
    finally:
        child.kill()
        child.wait()


def again(run: Run) -> Run:
    """The same run, with the state the dead process left on disk."""
    return replace(run, state=stored(run))


def test_a_kill_before_the_rename_leaves_the_old_out_and_the_retry_finishes(tmp_path):
    run = make_world(tmp_path)
    crash(tmp_path, run, "before_rename")
    left = stored(run)
    assert left.state == "publishing" and left.publishing_sha256
    assert out_of(run).read_bytes() == OLD  # never a partial file
    tmps = list(out_of(run).parent.glob("*.tmp-*"))
    assert len(tmps) == 1 and stat.S_IMODE(tmps[0].stat().st_mode) == 0o600
    result = publish(again(run))
    assert (result.code, result.reused) == (0, False)
    done = stored(run)
    assert done.state == "published"
    assert sha(out_of(run).read_bytes()) == done.output_sha256


def test_a_kill_before_the_rename_with_no_old_out_leaves_no_out(tmp_path):
    run = make_world(tmp_path, old=None)
    crash(tmp_path, run, "before_rename")
    assert not out_of(run).exists()
    assert publish(again(run)).code == 0
    assert out_of(run).read_text(encoding="utf-8").startswith("status:")


def test_a_kill_after_the_rename_leaves_the_whole_new_out_and_the_commit_finishes(
    tmp_path,
):
    run = make_world(tmp_path)
    crash(tmp_path, run, "after_rename")
    left = stored(run)
    assert left.state == "publishing" and left.output_sha256 is None
    assert sha(out_of(run).read_bytes()) == left.publishing_sha256  # whole, not partial
    before = out_of(run).read_bytes()
    result = publish(again(run))
    assert (result.code, result.reused, result.status) == (0, False, "COMPLETE")
    done = stored(run)
    assert done.state == "published" and done.output_sha256 == left.publishing_sha256
    assert out_of(run).read_bytes() == before  # the commit does not write OUT again


@pytest.mark.parametrize("mode", ["before_rename", "after_rename"])
def test_a_crash_followed_by_an_edit_of_out_is_exit_7(tmp_path, mode):
    run = make_world(tmp_path)
    crash(tmp_path, run, mode)
    out_of(run).write_bytes(b"edited by hand\n")
    result = publish(again(run))
    assert (result.code, result.reason) == (7, "out_changed")
    assert out_of(run).read_bytes() == b"edited by hand\n"
    assert stored(run).state == "failed"


# ---- unchanged rerun ----------------------------------------------------------


def published_fixture(tmp_path: Path, status: str = "PARTIAL") -> tuple[Path, str]:
    """A stored published run with its output; returns (run folder, covered hash)."""
    out = tmp_path / "out.md"
    out.write_bytes(b"the published document\n")
    run_dir = tmp_path / "prior"
    covered = "cd" * 32
    save(
        run_dir,
        RunState(
            run_id="hf-prior",
            state="published",
            out=str(out),
            source={"covered_sha256": covered},
            policy_sha256=POLICY,
            output_sha256=sha(out.read_bytes()),
            status=status,
        ),
    )
    return run_dir, covered


def test_unchanged_rerun_is_true_for_a_stored_policy_hash(tmp_path):
    run_dir, covered = published_fixture(tmp_path)
    assert unchanged_rerun(run_dir, covered, POLICY) is True
    result = rerun_result(run_dir, covered, POLICY)
    assert result is not None and (result.code, result.reused) == (0, True)
    assert result_line(result).startswith(
        "handoff: success status=PARTIAL reused=true run=hf-prior"
    )


def test_unchanged_rerun_is_false_when_the_policy_or_the_covered_hash_changes(tmp_path):
    run_dir, covered = published_fixture(tmp_path)
    assert unchanged_rerun(run_dir, covered, "ef" * 32) is False
    assert unchanged_rerun(run_dir, "12" * 32, POLICY) is False
    assert rerun_result(run_dir, covered, "ef" * 32) is None


def test_an_edited_out_is_not_a_rerun_and_is_exit_7_out_edited(tmp_path):
    run_dir, covered = published_fixture(tmp_path)
    Path(load(run_dir).out).write_bytes(b"edited by hand\n")
    assert unchanged_rerun(run_dir, covered, POLICY) is False
    result = rerun_result(run_dir, covered, POLICY)
    assert result is not None and (result.code, result.reason) == (7, "out_edited")
    assert "reason=out_edited output_unchanged=true" in result_line(result)


def test_a_deleted_out_or_a_run_that_is_not_published_is_not_a_rerun(tmp_path):
    run_dir, covered = published_fixture(tmp_path)
    Path(load(run_dir).out).unlink()
    assert unchanged_rerun(run_dir, covered, POLICY) is False
    assert rerun_result(run_dir, covered, POLICY) is None
    assert unchanged_rerun(tmp_path / "no-such-run", covered, POLICY) is False
    (tmp_path / "w").mkdir()
    run = make_world(tmp_path / "w")  # state "reviewed"
    assert (
        unchanged_rerun(run.run_dir, run.state.source["covered_sha256"], POLICY)
        is False
    )


def test_a_published_run_is_a_rerun_of_itself(tmp_path):
    run = make_world(tmp_path)
    publish(run)
    assert unchanged_rerun(run.run_dir, run.state.source["covered_sha256"], POLICY)
    out_of(run).write_bytes(b"later edit\n")
    assert not unchanged_rerun(run.run_dir, run.state.source["covered_sha256"], POLICY)


# ---- intake.rehash_prefix -----------------------------------------------------


def test_rehash_prefix_returns_only_the_hash_of_the_covered_prefix(tmp_path):
    log = tmp_path / "log.jsonl"
    log.write_bytes(b"one\ntwo\nthree, no newline")
    cap = capture(log)
    assert cap.pending_tail_bytes > 0
    digest = rehash_prefix(log, cap.covered_end)
    assert isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest)
    assert digest == cap.covered_sha256
    with open(log, "ab") as handle:
        handle.write(b" and more\nlater lines\n")
    assert rehash_prefix(log, cap.covered_end) == cap.covered_sha256  # growth is fine
    log.write_bytes(b"ONE\ntwo\nthree")
    assert rehash_prefix(log, cap.covered_end) != cap.covered_sha256
    log.write_bytes(b"one\n")  # shorter than the covered end
    assert rehash_prefix(log, cap.covered_end) != cap.covered_sha256


def test_rehash_prefix_lets_a_missing_log_show(tmp_path):
    with pytest.raises(FileNotFoundError):
        rehash_prefix(tmp_path / "gone.jsonl", 10)


def test_only_the_run_state_module_names_the_run_state_file():
    source = Path(publish_module.__file__).read_text(encoding="utf-8")
    assert "run.json" not in source and "RUN_FILE" not in source
