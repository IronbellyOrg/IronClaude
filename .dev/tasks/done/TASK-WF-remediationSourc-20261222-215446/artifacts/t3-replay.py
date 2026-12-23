"""Replay the two refused owner replies of issue 1628 through the real ``asks answer`` entrypoint.

Read-only on every live file: the live coordinator transcript and ledger files are read only to make
copies in a temporary folder (a byte prefix of the size seen at copy time, since both are still
being appended to); everything the command writes goes to the copies. Run from the repository root:
    uv run python /tmp/impl-1628/replay.py
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_match as dm
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_fold import fold

REPO = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1628")
LIVE_COORD = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator")
SESSION = "9d81e243-524f-42ae-b05c-865bfd363a0c"
LIVE_TRANSCRIPT = (
    Path.home()
    / ".claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator"
    / f"{SESSION}.jsonl"
)
EXCHANGES = [
    ("exchange 1", "q-8f5f00", "c95bbd15-661c-4c5b-87bc-c167135db75c"),
    ("exchange 2", "q-be8830", "1058960e-2b57-458d-a4ae-31e1c47d5679"),
]
ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
# the commit this branch started from: the unchanged gate, whatever HEAD is later
BASE_COMMIT = "8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40"
failures: list[str] = []


def say(text: str = "") -> None:
    print(text, flush=True)


def check(ok: bool, what: str) -> None:
    say(f"  [{'ok' if ok else 'FAIL'}] {what}")
    if not ok:
        failures.append(what)


def prefix_of(path: Path) -> tuple[bytes, str, int]:
    """The bytes of ``path`` up to its size now (``stat``, the third value), cut at the last
    newline, and their sha256."""
    size = path.stat().st_size
    with open(path, "rb") as handle:
        data = handle.read(size)
    cut = data.rfind(b"\n") + 1
    data = data[:cut]
    return data, hashlib.sha256(data).hexdigest(), size


def sha_prefix(path: Path, length: int) -> str:
    h = hashlib.sha256()
    left = length
    with open(path, "rb") as handle:
        while left > 0:
            chunk = handle.read(min(left, 1 << 20))
            if not chunk:
                break
            h.update(chunk)
            left -= len(chunk)
    return h.hexdigest()


class FakeGit:
    def __init__(self, listing: str) -> None:
        self.listing, self.seen = listing, []

    def __call__(self, argv: list[str]) -> tuple[int, str]:
        self.seen.append(list(argv))
        assert argv[0] == "-C" and argv[1].startswith("/")
        if argv[2:] == ["worktree", "list", "--porcelain"]:
            return 0, self.listing
        assert argv[2:] == ["remote", "get-url", "origin"], argv
        return 0, ORIGIN


def live_listing() -> list[tuple[str, str | None]]:
    out = subprocess.run(
        ["git", "-C", str(LIVE_COORD), "worktree", "list", "--porcelain"],
        capture_output=True, text=True, check=True,
    ).stdout
    entries, cur = [], None
    for line in [*out.split("\n"), ""]:
        if line.startswith("worktree "):
            cur = {"path": line[9:], "branch": None, "bare": False}
        elif line == "" and cur is not None:
            entries.append(cur)
            cur = None
        elif cur is not None and line.startswith("branch "):
            cur["branch"] = line[7:].removeprefix("refs/heads/")
        elif cur is not None and line == "bare":
            cur["bare"] = True
    return [(e["path"], e["branch"]) for e in entries if not e["bare"]]


class Copy:
    """A temporary copy of the transcript, the decisions folder and every registered source."""

    def __init__(self, label: str) -> None:
        self.label = label
        self.tmp = Path(tempfile.mkdtemp(prefix=f"replay-1628-{label}-"))
        self.repo = self.tmp / "repo"
        self.coord = self.repo / "Coordinator"
        # live path -> what this copy recorded at the moment it copied that file
        self.live: dict[Path, dict] = {}
        self.entries: list[tuple[Path, str | None]] = []
        self._copy_all()
        self.git = FakeGit(self._porcelain())

    def _put(self, live: Path, dest: Path, rewrite: bool = False) -> None:
        data, digest, size = prefix_of(live)
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        length = len(data)
        replaced = 0
        if rewrite:
            old = f'"cwd":"{LIVE_COORD}"'.encode()
            new = f'"cwd":"{self.coord}"'.encode()
            replaced = data.count(old)
            data = data.replace(old, new)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        os.chmod(dest, 0o600)
        self.live[live] = {
            "copy": dest, "size": size, "len": length, "sha": digest, "at": stamp,
            "copy_size": len(data), "cwd_replaced": replaced,
        }

    def prefix_hashes(self) -> dict[Path, str]:
        """The sha256 of each live file's prefix of the length this copy recorded."""
        return {live: sha_prefix(live, rec["len"]) for live, rec in self.live.items()}

    def _copy_all(self) -> None:
        names: set[str] = set()
        for path, branch in live_listing():
            name = Path(path).name
            assert name not in names, f"two worktrees named {name}"
            names.add(name)
            root = self.repo / name
            root.mkdir(parents=True, exist_ok=True)
            self.entries.append((root, branch))
            source = Path(path) / ".dev/decisions" / f"{name}.jsonl"
            if name != "Coordinator" and source.is_file():
                self._put(source, root / ".dev/decisions" / f"{name}.jsonl")
        assert "Coordinator" in names
        for f in sorted((LIVE_COORD / ".dev/decisions").glob("*.jsonl")):
            self._put(f, self.coord / ".dev/decisions" / f.name)
        self.transcript = self.tmp / "projects/folder" / f"{SESSION}.jsonl"
        self._put(LIVE_TRANSCRIPT, self.transcript, rewrite=True)

    def _porcelain(self) -> str:
        blocks = []
        for root, branch in self.entries:
            tail = "detached" if branch is None else f"branch refs/heads/{branch}"
            blocks.append(f"worktree {root}\nHEAD 0123456789abcdef0123456789abcdef01234567\n{tail}")
        return "\n\n".join(blocks) + "\n"

    def ledger_files(self) -> list[Path]:
        return sorted(p for p in self.repo.rglob("*.jsonl") if ".dev/decisions" in str(p))

    def fold(self):
        world = dc._read_world(self.git, self.coord)
        return fold(world.pairs)


class Spy:
    """Wrap functions on a module and log each call's result; restores them on exit."""

    def __init__(self) -> None:
        self.log: list[tuple[str, object]] = []
        self.undo: list = []

    def wrap(self, module, name: str, label: str, show) -> None:
        original = getattr(module, name)
        spy = self

        def wrapper(*args, **kwargs):
            result = original(*args, **kwargs)
            spy.log.append((label, show(result, args)))
            return result

        setattr(module, name, wrapper)
        self.undo.append((module, name, original))

    def restore(self) -> None:
        for module, name, original in self.undo:
            setattr(module, name, original)
        self.undo.clear()


def run_pass(copy: Copy, command, argv_head: list[str], spy_on: object | None) -> list[dict]:
    outputs = []
    ds_default = ds.default_git_runner
    ds.default_git_runner = copy.git
    cwd = os.getcwd()
    os.chdir(copy.coord)
    try:
        for label, code, uuid in EXCHANGES:
            spy = Spy()
            spy.wrap(spy_on, "_owner_record", "owner check", lambda r, a: f"record {r[0].get('uuid')} session {r[0].get('sessionId')} cwd-ok")
            mr = {"n": 0, "machine": 0, "person": 0}
            original_machine = dm.refuse_machine_record
            if spy_on is dc:

                def counting(text, ask=None, _orig=original_machine, _mr=mr, _spy=spy):
                    result = _orig(text, ask)
                    _mr["n"] += 1
                    if _mr["n"] <= 2:  # the owner record, then the named ask
                        _spy.log.append(("machine-record check (call %d)" % _mr["n"], repr(result)))
                    else:  # the window reader's boundary scan
                        _mr["machine" if result else "person"] += 1
                    return result

                dm.refuse_machine_record = counting
                spy.wrap(dc, "_relays_before", "window reader", lambda r, a: f"outcome={r.outcome} candidates={[c['ask_id'][-30:] for c in r.candidates]} start={r.window_start_uuid} dropped={r.dropped} unresolved={r.unresolved}")
                spy.wrap(dm, "check_hash", "payload-hash check", lambda r, a: r.result)
            argv = [*argv_head, code, "--channel", "chat", "--transcript", str(copy.transcript), "--record", uuid]
            result = CliRunner().invoke(command, argv)
            dm.refuse_machine_record = original_machine
            if spy_on is dc and mr["n"] > 2:
                spy.log.append(("machine-record check (window boundary scan)", f"{mr['n'] - 2} calls: {mr['machine']} user records refused as machine text, {mr['person']} passed as a person's own words"))
            spy.restore()
            try:
                out = json.loads(result.output)
            except ValueError:
                out = {"raw": result.output}
            out["_exit"] = result.exit_code
            out["_log"] = spy.log
            outputs.append(out)
    finally:
        os.chdir(cwd)
        ds.default_git_runner = ds_default
    return outputs


def load_base_module(tmp: Path):
    src = subprocess.run(
        ["git", "show", f"{BASE_COMMIT}:src/superclaude/cli/asks/decision_commands.py"],
        capture_output=True, text=True, check=True, cwd=REPO,
    ).stdout
    path = tmp / "base" / "decision_commands_base.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(src, encoding="utf-8")
    name = "superclaude.cli.asks.decision_commands_base"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module, path, hashlib.sha256(src.encode()).hexdigest()


def status_report(copy: Copy, title: str):
    ledger = copy.fold()
    by_code = {r.code: r for r in ledger.rows}
    say(f"  {title}: {len(ledger.outstanding)} outstanding entries of {len(ledger.rows)} rows; fold complete={ledger.complete}; problems={len(ledger.problems)}")
    for _, code, _ in EXCHANGES:
        row = by_code.get(code)
        say(f"  {code}: {row.status if row else 'ABSENT'} (ask {row.ask_id if row else '-'})")
    return ledger, by_code


def main() -> int:
    say("# t3-replay.log: both refused replies of issue 1628 through the real asks answer entrypoint")
    say(f"date: {subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True).stdout.strip()}")
    say("")
    say("## 1. The live transcript (read only)")
    say(f"location: {LIVE_TRANSCRIPT}")
    exists = LIVE_TRANSCRIPT.is_file()
    check(exists, "the live transcript exists and is a regular file")
    if not exists:
        return 2
    size = LIVE_TRANSCRIPT.stat().st_size
    say(f"size at the existence check (not a copy-time size): {size} bytes")
    found = {}
    with open(LIVE_TRANSCRIPT, "rb") as handle:
        for n, raw in enumerate(handle, 1):
            for _, _, uuid in EXCHANGES:
                if uuid.encode() in raw and uuid not in found:
                    try:
                        rec = json.loads(raw)
                    except ValueError:
                        continue
                    if rec.get("uuid") == uuid:
                        found[uuid] = (n, rec.get("type"), rec.get("cwd"), rec.get("sessionId"))
    for label, code, uuid in EXCHANGES:
        check(uuid in found, f"the live transcript holds the owner record of {label} ({uuid}): {found.get(uuid)}")
    if len(found) != 2:
        say("STOP: a required owner record is missing; nothing was edited")
        return 2
    say("")
    say("## 2. Outstanding entries and the status of both asks (in the first copy)")
    forward = Copy("forward")
    ledger, by_code = status_report(forward, "first copy")
    check(all(by_code.get(c) and by_code[c].status == "open" for _, c, _ in EXCHANGES), "both asks are open in the copy")
    check(len(ledger.outstanding) >= 3, "at least 3 outstanding entries, so the sole-open rule cannot decide either sequential exchange")
    if failures:
        say("STOP: a precondition failed; the copy was not edited")
        return 2
    say("")
    say("## 3. The harness")
    say("an in-process run of `asks answer` (click CliRunner on the real asks_group) with a fake git runner, over copies of the transcript, every ledger source and every mirror, rooted at a temporary folder;")
    say("the real owner-record check stays on (cwd and sessionId); only the value of the cwd key is rewritten in the copy, no other byte")
    say(f"temporary root: {forward.tmp}")
    check(forward.tmp.resolve() in forward.coord.resolve().parents, "the Coordinator copy is under the temporary root")
    checkout = ds.coordinator_checkout(forward.git, forward.coord)
    check(not isinstance(checkout, ds.Failure) and checkout.root == forward.coord, f"coordinator checkout resolves to the copy: {getattr(checkout, 'root', checkout)}")
    dest = checkout.source_path
    check(forward.tmp.resolve() in dest.resolve().parents, f"checkout.source_path (the write target) is under the temporary folder: {dest}")
    reverted = Copy("reverted")
    say(f"second fresh copy for the reverted-gate pass: {reverted.tmp}")
    base, base_path, base_sha = load_base_module(reverted.tmp)
    say(f"base module: git show {BASE_COMMIT}:src/superclaude/cli/asks/decision_commands.py -> {base_path} (sha256 {base_sha})")
    say("")
    say("## 4. Each copy: sha256 of the copy, and each live file's size, copied prefix and sha256 at the moment of copying")
    for label, c in (("forward", forward), ("reverted", reverted)):
        say(f"{label} copy: transcript {c.transcript.name} sha256 {hashlib.sha256(c.transcript.read_bytes()).hexdigest()}")
        for f in c.ledger_files():
            say(f"{label} copy: {f.relative_to(c.repo)} sha256 {hashlib.sha256(f.read_bytes()).hexdigest()}")
        say(f"{label} copy: {len(c.ledger_files())} ledger files copied")
        say(f"{label} copy, the live files at copy time (path | size at copy time | prefix copied | copied at | sha256 of the prefix):")
        for live, rec in sorted(c.live.items(), key=lambda kv: str(kv[0])):
            extra = f" | on disk {rec['copy_size']} bytes after {rec['cwd_replaced']} cwd values were rewritten" if rec["cwd_replaced"] else ""
            say(f"  {live} | {rec['size']} bytes | {rec['len']} bytes | {rec['at']} | {rec['sha']}{extra}")
    t_f, t_r = forward.live[LIVE_TRANSCRIPT], reverted.live[LIVE_TRANSCRIPT]
    say(f"live transcript size at copy time: forward copy {t_f['size']} bytes at {t_f['at']}, reverted copy {t_r['size']} bytes at {t_r['at']} (the live file is still being appended to)")
    before_lines = len(dest.read_bytes().splitlines())
    before_f = forward.prefix_hashes()
    say("")
    say("## 5. Forward pass: the new code on the first copy")
    outs = run_pass(forward, asks_group, ["answer"], dc)
    for (label, code, uuid), out in zip(EXCHANGES, outs):
        say(f"{label} ({code}, owner record {uuid}):")
        for name, shown in out["_log"]:
            say(f"    {name}: {shown}")
        say(f"    exit {out['_exit']} status={out.get('status')} reason={out.get('reason')} match={out.get('match')} source={out.get('source')}")
        check(out["_exit"] == 0 and out.get("status") == "applied", f"{label}: exit 0 applied")
        check(str(out.get("source", "")).startswith(str(forward.tmp)), f"{label}: the output's source path is under the temporary folder")
        names = [n for n, _ in out["_log"]]
        check({"owner check", "machine-record check (call 1)", "window reader", "payload-hash check"} <= set(names), f"{label}: owner check, machine-record check, window reader and payload-hash check all ran")
    new = dest.read_bytes().splitlines()[before_lines:]
    check(len(new) == 2, f"exactly two new closing lines in the copy (found {len(new)})")
    for raw, (label, code, uuid) in zip(new, EXCHANGES):
        line = json.loads(raw)
        say(f"    new line: event={line['event']} ask={line['ask_id'][-24:]} match={line['match']} record_uuid={line['evidence']['record_uuid']} answer={line['answer']!r}")
        check(line["event"] == "answered" and line["evidence"]["record_uuid"] == uuid, f"{label}: closed by its own owner record")
    ledger2, by_code2 = status_report(forward, "after the forward pass")
    check(all(by_code2[c].status == "answered" for _, c, _ in EXCHANGES), "both asks answered in the copy")
    check(len(ledger2.outstanding) == len(ledger.outstanding) - 2, "no other entry was closed")
    say("")
    say("## 6. Reverted-gate pass: the base decision_commands.py on the second fresh copy")
    r_ledger, r_codes = status_report(reverted, "second copy")
    before_r = reverted.prefix_hashes()
    outs = run_pass(reverted, base.answer_command, [], base)
    for (label, code, uuid), out in zip(EXCHANGES, outs):
        say(f"{label} ({code}):")
        for name, shown in out["_log"]:
            say(f"    {name}: {shown}")
        say(f"    exit {out['_exit']} status={out.get('status')} reason={out.get('reason')} detail={out.get('detail')}")
        check(any(n == "owner check" for n, _ in out["_log"]), f"{label}: the owner check passed on the base code")
        check(out["_exit"] == 2 and out.get("reason") == "ambiguous", f"{label}: the base gate refuses with exit 2 ambiguous")
    r2, rc2 = status_report(reverted, "second copy after the base pass")
    check(all(rc2[c].status == "open" for _, c, _ in EXCHANGES), "the base gate closed nothing")
    say("")
    say("## 7. The live files, byte prefix at copy time, before the pass and after both passes (one table per copy)")
    for label, c, before in (("forward", forward, before_f), ("reverted", reverted, before_r)):
        after = c.prefix_hashes()
        say(f"{label} copy: path | size at copy time | prefix | sha256 at copy time | sha256 before the pass | sha256 after both passes | verdict")
        rows = 0
        for live, rec in sorted(c.live.items(), key=lambda kv: str(kv[0])):
            same = rec["sha"] == before[live] == after[live]
            rows += same
            say(f"  {live} | {rec['size']} | {rec['len']} | {rec['sha']} | {before[live]} | {after[live]} | {'same' if same else 'CHANGED'}")
        check(rows == len(c.live), f"{label} copy: all {len(c.live)} live-file prefixes (the size recorded at copy time) are the same at copy time, before the pass and after both passes")
    say("")
    say(f"RESULT: {'FAIL ' + str(len(failures)) if failures else 'PASS'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
