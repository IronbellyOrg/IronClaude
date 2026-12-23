"""Apply each named mutant of issue 1628 locally, run the asks tests, restore, and log the result.

Every mutant is one literal text replacement in a source file. The original bytes of each file are
held in memory and written back in a ``finally`` block; the sha256 of each file is compared before
and after the whole run. Run from the repository root: uv run python /tmp/impl-1628/mutants.py
"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1628")
D = ROOT / "src/superclaude/cli/asks/decision_commands.py"
M = ROOT / "src/superclaude/cli/asks/decision_match.py"
S = ROOT / "src/superclaude/cli/sweep/asks.py"
TESTS = ["tests/asks/test_decision_matching.py", "tests/asks/test_decision_authority.py"]
SWEEP_TESTS = ["tests/sweep/test_asks.py"]

# (id, task that names it, mutant, file, old, new, the guard test expected to fail)
MUTANTS = [
    ("T1-1", "Task 1", "ignore `options` and parse the question text only", M,
     "    if isinstance(options, list) and options:\n", "    if False:\n",
     "test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used"),
    ("T1-2a", "Task 1", "accept 2-digit numbers", M,
     "[0-9]{3,}(?![0-9A-Za-z_])\")", "[0-9]{2,}(?![0-9A-Za-z_])\")",
     "test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits"),
    ("T1-2b", "Task 1", "number substrings (no token boundary)", M,
     "_NUMBER = re.compile(r\"(?<![0-9A-Za-z_])[0-9]{3,}(?![0-9A-Za-z_])\")",
     "_NUMBER = re.compile(r\"[0-9]{3,}\")",
     "test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits"),
    ("T1-2c", "Task 1", "split the question on whitespace for the number test", M,
     "    return bool(numbers & set(_NUMBER.findall(str(ask.get(\"question\") or \"\"))))\n",
     "    return bool(numbers & {t for t in str(ask.get(\"question\") or \"\").split() if t.isdigit() and len(t) >= 3})\n",
     "test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask"),
    ("T1-3a", "Tasks 1, 4", "`fit` always true", M,
     "    padded = f\" {_normalise(words)} \"\n",
     "    return True\n    padded = f\" {_normalise(words)} \"\n",
     "test_relay_target_refuses_no_fit_when_no_candidate_fits"),
    ("T1-3b", "Task 1", "`fit` always false", M,
     "    padded = f\" {_normalise(words)} \"\n",
     "    return False\n    padded = f\" {_normalise(words)} \"\n",
     "test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does"),
    ("T1-4", "Task 1", "`import os` added to decision_match.py", M,
     "import hashlib\nimport re\n", "import hashlib\nimport os\nimport re\n",
     "test_decision_match_keeps_its_base_import_set_so_it_stays_pure"),
    ("T1-5", "Tasks 1, 4", "`<task-notification>` dropped from MACHINE_PREFIXES", M,
     "    \"<task-notification>\",\n", "",
     "test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix"),
    ("T1-6", "Task 1", "treat the command's target as a candidate when it was not relayed", M,
     "    if named_id not in fits:\n        return refuse(NO_RELAY_EVIDENCE)  # R3\n",
     "    fits.setdefault(named_id, False)\n    if named_id not in fits:\n        return refuse(NO_RELAY_EVIDENCE)  # R3\n",
     "test_the_explicit_target_is_never_evidence_by_itself"),
    ("T1-7", "Task 1", "a bare affirmation ignores whether the question was shown", M,
     "        if only_named and shown_verbatim:\n", "        if only_named:\n",
     "test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim"),
    ("T1-8", "Task 4", "the sweep detector's tuple gains `<task-notification>`", S,
     "    \"Caveat:\",\n)\n", "    \"Caveat:\",\n    \"<task-notification>\",\n)\n",
     "test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix"),
    ("T2-1", "Task 2", "count the line bound from the file start", D,
     "        self.lines = 0\n        self.bytes = 0\n",
     "        self.lines = getattr(self, \"lines\", 0)\n        self.bytes = getattr(self, \"bytes\", 0)\n",
     "test_the_line_bound_counts_the_window_not_the_file"),
    ("T2-2", "Task 2", "drop the byte check", D,
     "            or self.bytes > RELAY_WINDOW_BYTES\n", "            or False\n",
     "test_the_byte_bound_is_one_byte_exact_and_never_truncates"),
    ("T2-3", "Tasks 2, 4", "window boundary built from `_is_human_reply` alone", D,
     "            _is_human_reply(record) and not dm.refuse_machine_record(_text_of(record))\n",
     "            _is_human_reply(record)\n",
     "test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do"),
    ("T2-4", "Task 2", "a summary record is not a boundary", D,
     "        if _is_summary(record) or (\n", "        if False or (\n",
     "test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do"),
    ("T2-5", "Tasks 2, 4", "ignore `isSidechain` in the reader's walk", D,
     "    if record.get(\"isSidechain\") is True:\n        return False\n",
     "    if False:\n        return False\n",
     "test_sidechain_and_other_session_records_are_skipped_in_all_three_roles"),
    ("T2-6", "Tasks 2, 4", "ignore the `sessionId` of window records", D,
     "    if isinstance(other, str) and other != session:\n        return False\n",
     "    if False:\n        return False\n",
     "test_sidechain_and_other_session_records_are_skipped_in_all_three_roles"),
    ("T2-7", "Task 2", "drop the `Code:` comparison", D,
     "                if code is not None and code != row.code:\n", "                if False:\n",
     "test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed"),
    ("T2-8", "Tasks 2, 4", "drop the contiguous-question comparison (stale-question compare)", D,
     "                if form == \"tool_result\" and (\n", "                if False and (\n",
     "test_stale_saved_question_evidence_is_dropped_and_closes_nothing"),
    ("T2-9", "Task 2", "count relays, not distinct ids", D,
     "                self.ids.add(ask_id)\n", "                self.ids.add((ask_id, form))\n",
     "test_distinct_ids_are_capped_at_32_and_the_same_id_twice_counts_once"),
    ("T2-10", "Tasks 2, 4", "competitors filtered by outstanding (reader resolves open rows only)", D,
     "                row = rows.get(ask_id)\n",
     "                row = rows.get(ask_id)\n                if row is not None and row.status != \"open\":\n                    row = None\n",
     "test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code"),
    ("T2-11", "Task 2", "competitors filtered by code (reader resolves rows with a code only)", D,
     "                row = rows.get(ask_id)\n",
     "                row = rows.get(ask_id)\n                if row is not None and row.code is None:\n                    row = None\n",
     "test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code"),
    ("T2-12", "Task 2", "a paraphrase without the marker does not end the shown-question check", D,
     "        if text.strip():  # a tool_use-only or thinking-only record is skipped\n",
     "        if text.strip() and \"[ASK-RELAY]\" in text:\n",
     "test_the_last_assistant_text_decides_whether_the_question_was_shown"),
    ("T2-13", "Task 2", "a tool_use-only record counts as the last assistant text", D,
     "        if text.strip():  # a tool_use-only or thinking-only record is skipped\n",
     "        if True:\n",
     "test_the_last_assistant_text_decides_whether_the_question_was_shown"),
    ("T2-14", "Task 2", "the owner uuid need not be met exactly once", D,
     "    if hits != 1 or frozen is None:\n", "    if frozen is None:\n",
     "test_the_owner_uuid_must_be_met_exactly_once_as_a_uuid_field"),
    ("T3-1", "Task 3", "the old whole-ledger gate (every plain reply with several open entries is refused)", D,
     "            else:\n                _relay_gate(\n",
     "            else:\n                raise _Stop(2, \"ambiguous\")\n                _relay_gate(\n",
     "test_the_two_live_layouts_close_exactly_the_named_ask_with_the_owner_s_exact_words"),
    ("T3-2", "Task 3", "the prefilter skips assistant lines without the marker", D,
     "                or b'\"type\":\"user\"' in raw\n                or b'\"type\":\"assistant\"' in raw\n",
     "                or b'\"type\":\"user\"' in raw\n",
     "test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim"),
    ("T3-3a", "Task 3", "drop the sidechain refusal after `_owner_record`", D,
     "    if record.get(\"isSidechain\") is True:\n        raise _Stop(2, \"not_owner_record\", \"sidechain_record\")\n",
     "    if False:\n        raise _Stop(2, \"not_owner_record\", \"sidechain_record\")\n",
     "test_a_summary_or_sidechain_record_is_never_the_owner_s_record"),
    ("T3-3b", "Task 3", "drop the summary refusal after `_owner_record`", D,
     "    if _is_summary(record):\n        raise _Stop(2, \"not_owner_record\", \"summary_record\")\n",
     "    if False:\n        raise _Stop(2, \"not_owner_record\", \"summary_record\")\n",
     "test_a_summary_or_sidechain_record_is_never_the_owner_s_record"),
    ("T3-4", "Task 3", "competitors filtered by code at the gate (`rows` instead of `ledger.rows`)", D,
     "        r.ask_id: r for r in ledger.rows\n    }  # all rows",
     "        r.ask_id: r for r in ledger.rows if r.code is not None\n    }  # all rows",
     "test_a_relayed_ask_whose_ledger_row_has_no_code_still_counts_as_a_competitor"),
    ("T3-5", "Task 3", "competitors filtered by outstanding at the gate", D,
     "        r.ask_id: r for r in ledger.rows\n    }  # all rows",
     "        r.ask_id: r for r in ledger.outstanding\n    }  # all rows",
     "test_a_closed_relayed_competitor_still_counts_on_the_command"),
    ("T4-1", "Task 4", "`match` value changed to `bound_code`", D,
     "        words, how, shared = text, \"named_by_cli\", False\n",
     "        words, how, shared = text, \"bound_code\", False\n",
     "test_the_plain_reply_records_named_by_cli_once_with_the_owner_words_and_no_relay_key"),
    ("T4-2", "Task 4", "question-shaped check removed", D,
     "        if text.strip().endswith(\"?\"):\n", "        if False:\n",
     "test_a_question_shaped_reply_is_a_context_request_even_with_a_perfect_fit"),
    ("T4-3", "Task 4", "damage check skipped on the relay path", D,
     "    if window.unresolved and line_damage:\n", "    if False:\n",
     "test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not"),
    ("T4-4", "Task 4", "payload-hash check skipped", D,
     "    if dm.check_hash(binding, ask, _hash_cited(row)).result == dm.HASH_MISMATCH:\n",
     "    if False:\n",
     "test_a_stale_saved_hash_never_closes_on_the_plain_path_and_flags_once"),
    ("T4-5", "Task 4", "`pointer_mismatch` branch removed", D,
     "    elif dm._bound_tokens(text):  # a bound code, but not the argument's\n", "    elif False:\n",
     "test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate"),
    ("T4-6", "Task 4", "`unbound_code` branch removed", D,
     "    elif row.code in text:  # the argument's code, named only as a mention\n", "    elif False:\n",
     "test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate"),
    ("T4-7", "Task 4", "`ambiguous_code` check removed", D,
     "    if len(named) > 1:\n        raise _Stop(2, \"ambiguous_code\")\n",
     "    if False:\n        raise _Stop(2, \"ambiguous_code\")\n",
     "test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate"),
    ("T4-8", "Task 4", "the window reader runs before `_owner_record`'s trust checks", D,
     "    record, shown = _owner_record(transcript, uuid, checkout.root)\n    # A sidechain",
     "    _relays_before(transcript, uuid, \"x\", {})\n    record, shown = _owner_record(transcript, uuid, checkout.root)\n    # A sidechain",
     "test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached"),
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_tests(files: list[str]) -> tuple[int, list[str], str]:
    out = subprocess.run(
        ["uv", "run", "pytest", *files, "-q", "--no-header", "-p", "no:cacheprovider", "--tb=no", "--maxfail=40"],
        cwd=ROOT, capture_output=True, text=True,
        env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    failed = re.findall(r"^FAILED \S+?::(\S+)", out.stdout, re.M)
    summary = [ln for ln in out.stdout.splitlines() if re.search(r"\d+ (passed|failed)", ln)]
    return out.returncode, failed, summary[-1] if summary else out.stdout[-200:]


def main() -> int:
    originals = {p: p.read_bytes() for p in (D, M, S)}
    before = {p: sha(p) for p in originals}
    rows = []
    code, failed, summary = run_tests(TESTS + SWEEP_TESTS)
    baseline = f"baseline (no mutant): exit {code}; {summary}"
    print(baseline, flush=True)
    if code != 0:
        print("STOP: the baseline fails", flush=True)
        return 2
    try:
        for ident, task, what, path, old, new, expected in MUTANTS:
            text = originals[path].decode("utf-8")
            if text.count(old) != 1:
                rows.append((ident, task, what, expected, "PATTERN NOT FOUND (count %d)" % text.count(old), "", ""))
                print(ident, "pattern count", text.count(old), flush=True)
                continue
            path.write_text(text.replace(old, new), encoding="utf-8")
            try:
                code, failed, summary = run_tests(TESTS + (SWEEP_TESTS if path == S else []))
            finally:
                path.write_bytes(originals[path])
            killed_by_expected = any(f.split("[")[0] == expected for f in failed)
            verdict = "killed" if code != 0 and killed_by_expected else ("failed other tests only" if code != 0 else "SURVIVED")
            names = sorted({f.split("[")[0] for f in failed})[:4]
            rows.append((ident, task, what, expected, verdict, "; ".join(names), summary))
            print(ident, verdict, summary, flush=True)
    finally:
        for p, data in originals.items():
            p.write_bytes(data)
    after = {p: sha(p) for p in originals}
    restored = before == after
    lines = [
        "# t4-mutants.md: each named mutant applied locally, tested, restored",
        "",
        f"date: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}",
        "",
        f"command per mutant: `uv run pytest {' '.join(TESTS)}` (plus `{' '.join(SWEEP_TESTS)}` for the sweep mutant) `-q --tb=no --maxfail=40`",
        f"{baseline}",
        "",
        "Each mutant is one literal text replacement in one source file, applied in a script that holds the original bytes and writes them back in a `finally` block. Verdict `killed` means the run failed and the named guard test is among the failures.",
        "",
        "| id | named in | mutant | guard test expected to fail | verdict | failing tests (first four) | pytest summary |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |")
    lines += [
        "",
        f"sha256 of the three edited files before and after the whole run: {'identical' if restored else 'DIFFERENT'}",
    ]
    for p in originals:
        lines.append(f"- {p.relative_to(ROOT)}: before {before[p]} after {after[p]}")
    survivors = [r[0] for r in rows if r[4] not in ("killed",)]
    lines += ["", f"mutants not killed by their named guard test: {survivors if survivors else 'none'}"]
    out = ROOT / ".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-215446/artifacts/t4-mutants.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("restored:", restored, "survivors:", survivors, flush=True)
    return 0 if restored and not survivors else 1


if __name__ == "__main__":
    sys.exit(main())
