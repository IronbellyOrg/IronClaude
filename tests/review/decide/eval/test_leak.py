"""Tests for the leak checks, the 6-word audit, the staged-content guard and the private-root
guard (Task 6). Every text here is invented; no owner text appears anywhere."""

from __future__ import annotations

import ast
import hashlib
import inspect
import json
import os
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import _proc, cases, leak

CUTOFF = "2026-03-10T12:00:00Z"
OWNER = "We settle on the second approach because the migration path stays reversible and cheap"
SHORT_OWNER = "go with plan b not c"  # 6 words, under 25 characters
LONG_ONE_WORD_RUN = "xylophone-quartz-meridian-fjord"  # 31 characters, 4 words
BASE_TEXT = (
    "The team compared two approaches for the cache layer. Approach A keeps one shared "
    "store. Approach B splits stores by region and costs more to run."
)


# ---------------------------------------------------------------- bundle builder


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_bundle(
    study: Path,
    case_id: str = "c07",
    *,
    texts: tuple[str, ...] = (BASE_TEXT,),
    kinds: tuple[str, ...] | None = None,
    refs: tuple[str, ...] | None = None,
    owner: str = OWNER,
    later_reversed: bool = False,
    later_ref: str | None = None,
    later_text: str | None = None,
    build: dict | None = None,
    selection_label: str | None = None,
) -> None:
    excerpts = []
    for i, text in enumerate(texts, start=1):
        target = study / "excerpts" / case_id / f"x{i:02d}.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        excerpts.append(
            {
                "id": f"x{i:02d}",
                "kind": kinds[i - 1] if kinds else "transcript-excerpt",
                "origin_ref": refs[i - 1] if refs else f"session-{i}.jsonl:{i}",
                "source_at": "2026-03-10T10:00:00Z",
                "text_file": str(target),
                "sha256": sha(text),
                "text": text,
            }
        )
    public = {
        "schema": cases.CASE_SCHEMA,
        "case_id": case_id,
        "cutoff_at": CUTOFF,
        "strata": {
            "option_count": 2,
            "binary": True,
            "override": False,
            "domain": "tooling",
            "week": "2026-W11",
        },
        "decision": {
            "id": "d1",
            "title": "Cache layout",
            "question": "Which cache layout should the team adopt?",
            "options": [
                {"id": "o1", "text": "One shared store"},
                {"id": "o2", "text": "Stores split by region"},
            ],
            "source_refs": [e["text_file"] for e in excerpts],
            "context": cases.render_context(excerpts),
        },
        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
        "recommendation_stripped": True,
    }
    key = {
        "schema": cases.KEY_SCHEMA,
        "case_id": case_id,
        "human_option_id": "o2",
        "owner_words": owner,
        "owner_words_ref": {"kind": "transcript", "ref": "s.jsonl:9", "at": CUTOFF},
        "agent_recommended_option_id": None,
        "had_recommendation": False,
        "later_reversed": later_reversed,
        "later_answer_ref": later_ref,
    }
    if selection_label:
        key["selection_label"] = selection_label
    assert cases.validate_public(public) == []
    assert cases.validate_key(key) == []
    (study / "cases").mkdir(parents=True, exist_ok=True)
    (study / "keys").mkdir(parents=True, exist_ok=True)
    (study / "cases" / f"{case_id}.public.json").write_text(
        json.dumps(public), encoding="utf-8"
    )
    (study / "keys" / f"{case_id}.key.json").write_text(
        json.dumps(key), encoding="utf-8"
    )
    if build is not None:
        (study / "keys" / f"{case_id}.build.json").write_text(
            json.dumps(build), encoding="utf-8"
        )
    if later_text is not None:
        (study / "keys" / f"{case_id}.later.txt").write_text(
            later_text, encoding="utf-8"
        )


@pytest.fixture
def study(tmp_path: Path) -> Path:
    root = tmp_path / "private" / "s1"
    root.mkdir(parents=True)
    return root


def fails(findings) -> list[int]:
    return sorted({n for level, n, _ in findings if level == "FAIL"})


def flags(findings) -> list[int]:
    return sorted({n for level, n, _ in findings if level == "FLAG"})


def run(fn, args, capsys):
    with pytest.raises(SystemExit) as exc:
        fn([str(a) for a in args])
    out = capsys.readouterr()
    return exc.value.code, out.out, out.err


# ---------------------------------------------------------------- check 1: 25-character run


def test_clean_bundle_passes_all_seven_checks(study):
    write_bundle(study)
    assert leak.check_case(study, "c07") == []


def test_check1_fails_on_a_25_character_run_and_passes_below_it(study):
    write_bundle(
        study, owner=LONG_ONE_WORD_RUN, texts=(f"Notes {LONG_ONE_WORD_RUN} end.",)
    )
    assert fails(leak.check_case(study, "c07")) == [1]
    write_bundle(
        study, owner=LONG_ONE_WORD_RUN, texts=("Notes xylophone-quartz-meridia end.",)
    )
    assert fails(leak.check_case(study, "c07")) == []


def test_check1_also_reads_the_public_file_text(study):
    write_bundle(study, owner=LONG_ONE_WORD_RUN)
    path = study / "cases" / "c07.public.json"
    obj = json.loads(path.read_text(encoding="utf-8"))
    obj["decision"]["question"] += f" ({LONG_ONE_WORD_RUN})"
    path.write_text(json.dumps(obj), encoding="utf-8")
    assert fails(leak.check_case(study, "c07")) == [1]


# ---------------------------------------------------------------- check 2: timestamps


@pytest.mark.parametrize(
    "stamp",
    [
        "2026-03-10T12:00:01Z",
        "2026-03-11T09:00:00Z",
        "2026-04-01",
        "2026-03-10 12:30",
        "2026-03-10T11:00:00-02:00",  # 13:00 UTC
    ],
)
def test_check2_fails_on_a_later_timestamp(study, stamp):
    write_bundle(study, texts=(f"{BASE_TEXT} Logged at {stamp}.",))
    assert fails(leak.check_case(study, "c07")) == [2]


@pytest.mark.parametrize(
    "stamp",
    [
        "2026-03-10T12:00:00Z",
        "2026-03-10T11:59:59Z",
        "2026-03-10",
        "2026-02-28T23:00:00Z",
        "2026-03-10T13:00:00+02:00",  # 11:00 UTC
        "2026-13-45",  # not a date
    ],
)
def test_check2_passes_on_an_earlier_or_equal_timestamp(study, stamp):
    write_bundle(study, texts=(f"{BASE_TEXT} Logged at {stamp}.",))
    assert fails(leak.check_case(study, "c07")) == []


# ---------------------------------------------------------------- check 3: snapshot commit


COMMIT = "abcdef1234567890abcdef1234567890abcdef12"


def file_bundle(study, **build):
    write_bundle(
        study,
        texts=(BASE_TEXT,),
        kinds=("file",),
        refs=(f"src/cache.py@{COMMIT[:12]}",),
        build={
            "case_id": "c07",
            "snapshot_commit": COMMIT,
            "snapshot_at": "2026-03-09T08:00:00Z",
            **build,
        },
    )


def test_check3_passes_for_a_snapshot_before_the_cutoff(study):
    file_bundle(study)
    assert fails(leak.check_case(study, "c07")) == []


def test_check3_fails_for_a_snapshot_after_the_cutoff(study):
    file_bundle(study, snapshot_at="2026-03-10T12:00:01Z")
    assert fails(leak.check_case(study, "c07")) == [3]


def test_check3_fails_for_a_commit_that_is_not_the_recorded_snapshot(study):
    file_bundle(study, snapshot_commit="1234567890abcdef1234567890abcdef12345678")
    assert fails(leak.check_case(study, "c07")) == [3]


def test_check3_fails_when_a_commit_is_cited_but_no_build_record_exists(study):
    write_bundle(study, kinds=("file",), refs=(f"src/cache.py@{COMMIT[:12]}",))
    assert fails(leak.check_case(study, "c07")) == [3]


# ---------------------------------------------------------------- check 4: flag only


def test_check4_flags_a_ruling_pattern_near_an_option_id_without_failing(study, capsys):
    write_bundle(study, texts=(f"{BASE_TEXT} The owner decided o2 was fine.",))
    findings = leak.check_case(study, "c07")
    assert flags(findings) == [4] and fails(findings) == []
    code, out, _ = run(leak.leak_check_main, ["--study", study], capsys)
    assert code == 0 and "FLAG c07 check 4" in out


@pytest.mark.parametrize(
    "phrase", ["owner chose", "Owner Approved", "owner picked", "Ruling:", "ANSWERED"]
)
def test_check4_matches_each_pattern(study, phrase):
    write_bundle(study, texts=(f"{BASE_TEXT} {phrase} o1 for now.",))
    assert flags(leak.check_case(study, "c07")) == [4]


def test_check4_does_not_flag_a_pattern_far_from_an_option_id(study):
    far = "Ruling pending. " + "word " * 80 + "later o1 appears."
    write_bundle(study, texts=(far,))
    assert flags(leak.check_case(study, "c07")) == []


def test_check4_does_not_flag_text_without_the_patterns(study):
    write_bundle(study, texts=(f"{BASE_TEXT} Option o1 is cheaper.",))
    assert flags(leak.check_case(study, "c07")) == []


# ---------------------------------------------------------------- check 5: 6-word sequence


def test_check5_fails_on_a_6_word_sequence_and_ignores_case_and_punctuation(study):
    write_bundle(
        study,
        owner=SHORT_OWNER,
        texts=(f"{BASE_TEXT} So: Go, with PLAN b -- not c, then.",),
    )
    assert fails(leak.check_case(study, "c07")) == [5]


def test_check5_passes_on_five_matching_words(study):
    write_bundle(
        study, owner=SHORT_OWNER, texts=(f"{BASE_TEXT} So go with plan b today.",)
    )
    assert fails(leak.check_case(study, "c07")) == []


# ---------------------------------------------------------------- check 6: issue numbers


def issue_bundle(study, text: str):
    write_bundle(
        study,
        texts=("Issue text about the cache layer.", text),
        kinds=("issue", "transcript-excerpt"),
        refs=("issue 100", "session-2.jsonl:2"),
    )


def test_check6_fails_on_a_number_above_the_pre_cutoff_maximum(study):
    issue_bundle(study, "A follow-up in #101 and PR 130 came up.")
    findings = leak.check_case(study, "c07")
    assert fails(findings) == [6]
    assert "[101, 130]" in findings[0][2]


def test_check6_passes_on_numbers_up_to_the_maximum(study):
    issue_bundle(study, "See #99 and issue 100 for details.")
    assert fails(leak.check_case(study, "c07")) == []


def test_check6_fails_closed_when_numbers_are_cited_without_any_bound(study):
    write_bundle(study, texts=(f"{BASE_TEXT} It relates to #12.",))
    assert fails(leak.check_case(study, "c07")) == [6]


def test_check6_uses_max_number_and_the_build_record_as_the_bound(study):
    write_bundle(study, texts=(f"{BASE_TEXT} It relates to #12.",))
    assert fails(leak.check_case(study, "c07", max_number=12)) == []
    assert fails(leak.check_case(study, "c07", max_number=11)) == [6]
    write_bundle(
        study,
        texts=(f"{BASE_TEXT} It relates to #12.",),
        build={"max_issue_number": 20},
    )
    assert fails(leak.check_case(study, "c07")) == []


# ---------------------------------------------------------------- check 7: later_reversed evidence


LATER = "Actually we reverse that choice once the audit results finally arrive"


def test_check7_fails_when_the_public_text_holds_words_of_the_later_evidence(study):
    write_bundle(
        study,
        texts=(f"{BASE_TEXT} Note: reverse that choice once the audit results.",),
        later_reversed=True,
        later_text=LATER,
    )
    assert fails(leak.check_case(study, "c07")) == [7]


def test_check7_passes_when_the_texts_share_no_6_word_sequence(study):
    write_bundle(study, later_reversed=True, later_text=LATER)
    assert fails(leak.check_case(study, "c07")) == []


def test_check7_fails_closed_when_the_evidence_cannot_be_read(study):
    write_bundle(study, later_reversed=True, later_ref="missing-file.jsonl:3")
    assert fails(leak.check_case(study, "c07")) == [7]


def test_check7_reads_the_evidence_from_a_transcript_line(study, tmp_path):
    transcript = tmp_path / "later.jsonl"
    line = {"type": "user", "message": {"role": "user", "content": LATER}}
    transcript.write_text("{}\n" + json.dumps(line) + "\n", encoding="utf-8")
    write_bundle(
        study,
        texts=(f"{BASE_TEXT} Then: reverse that choice once the audit results.",),
        later_reversed=True,
        later_ref=f"{transcript}:2",
    )
    assert fails(leak.check_case(study, "c07")) == [7]


def test_check7_is_skipped_when_the_case_was_not_reversed(study):
    write_bundle(
        study,
        texts=(f"{BASE_TEXT} reverse that choice once the audit results.",),
        later_text=LATER,
    )
    assert fails(leak.check_case(study, "c07")) == []


# ---------------------------------------------------------------- leak-check command


def test_leak_check_command_exit_codes_and_no_private_text_in_output(study, capsys):
    write_bundle(study, "c01")
    write_bundle(study, "c02", texts=(f"{BASE_TEXT} {OWNER}",))
    code, out, err = run(
        leak.leak_check_main, ["--study", study, "--case", "c01"], capsys
    )
    assert code == 0 and "OK c01" in out
    code, out, err = run(leak.leak_check_main, ["--study", study], capsys)
    assert code == 1 and "FAIL c02 check 1" in out and "E-LEAK" in err
    assert "migration path" not in out + err


def test_leak_check_usage_and_empty_study(study, tmp_path, capsys):
    assert run(leak.leak_check_main, [], capsys)[0] == 2
    assert run(leak.leak_check_main, ["--study", tmp_path / "nowhere"], capsys)[0] == 2
    code, _, err = run(leak.leak_check_main, ["--study", study], capsys)
    assert code == 1 and "E-NOTHING-CHECKED" in err


def test_leak_check_fails_a_case_whose_key_is_missing(study):
    write_bundle(study)
    (study / "keys" / "c07.key.json").unlink()
    assert fails(leak.check_case(study, "c07")) == [0]


# ---------------------------------------------------------------- audit


SENTENCE = "the migration path stays reversible and cheap"  # planted, 7 words


def write_prompt(study: Path, rel: str, text: str, *, as_json: bool = False) -> Path:
    path = study / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"decisions": [{"context": text}]}) if as_json else text,
        encoding="utf-8",
    )
    return path


def test_audit_passes_when_no_prompt_holds_a_6_word_sequence(study, capsys):
    write_bundle(study)
    write_prompt(study, "runs/a1/c07/run-1/out/request.json", BASE_TEXT, as_json=True)
    write_prompt(
        study, "judgments/c07/o1-vs-o2/j1-ab/input.txt", f"Judge text. {SENTENCE[:30]}"
    )
    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
    assert code == 0 and "2 prompt file(s) searched, 0 hit(s)" in out


def test_audit_exits_1_on_one_planted_sentence_in_an_arm_prompt(study, capsys):
    write_bundle(study)
    write_prompt(
        study,
        "runs/a1/c07/run-1/out/request.json",
        f"{BASE_TEXT}\n{SENTENCE}\nMore.",
        as_json=True,
    )
    code, out, err = run(leak.audit_main, ["--study", study], capsys)
    assert code == 1 and "HIT c07" in out and "E-AUDIT-HIT" in err
    assert "runs/a1/c07/run-1/out/request.json" in out
    assert "reversible" not in out + err


def test_audit_finds_a_sentence_in_a_judge_prompt(study, capsys):
    write_bundle(study)
    write_prompt(
        study,
        "judgments/c07/o1-vs-o2/j1-ab/input.txt",
        "Judge. We SETTLE on, the second approach, because the.",
    )
    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
    assert code == 1 and "judgments/c07/o1-vs-o2/j1-ab/input.txt" in out


def test_audit_does_not_search_the_private_reader_prompts(study, capsys):
    write_bundle(study)
    write_prompt(study, "runs/a1/c07/run-1/out/request.json", BASE_TEXT, as_json=True)
    write_prompt(
        study,
        "preflight/case-audit/c07/mapping-reader/input.txt",
        f"Owner said: {OWNER}",
    )
    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
    assert code == 0 and "1 prompt file(s) searched" in out


def test_audit_passes_on_five_matching_words(study, capsys):
    write_bundle(study)
    write_prompt(
        study,
        "runs/a1/c07/run-1/out/request.json",
        "the second approach because the",
        as_json=True,
    )
    assert run(leak.audit_main, ["--study", study], capsys)[0] == 0


def test_audit_never_passes_with_nothing_to_search(study, capsys):
    write_bundle(study)
    code, _, err = run(leak.audit_main, ["--study", study], capsys)
    assert code == 1 and "E-NOTHING-AUDITED" in err


def test_audit_notes_a_key_with_fewer_than_6_words(study, capsys):
    write_bundle(study, owner="go with b")
    write_prompt(study, "runs/a1/c07/run-1/out/request.json", BASE_TEXT, as_json=True)
    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
    assert code == 0 and "NOTE c07" in out


# ---------------------------------------------------------------- clicked answers (selection_label)

LABEL = (
    "Stores split by region and billed per team"  # option text, 8 words, 42 characters
)
NOTE = "keep the rollback path short because releases are weekly"


def test_check1_and_5_skip_the_label_of_a_pure_click(study):
    write_bundle(
        study, owner=LABEL, selection_label=LABEL, texts=(f"{BASE_TEXT} {LABEL}.",)
    )
    assert fails(leak.check_case(study, "c07")) == []
    write_bundle(
        study, owner=LABEL, texts=(f"{BASE_TEXT} {LABEL}.",)
    )  # same words, a typed answer
    assert fails(leak.check_case(study, "c07")) == [1, 5]


def test_check1_and_5_still_check_the_typed_note_of_a_click(study):
    owner = f"{LABEL}\n{NOTE}"
    write_bundle(
        study, owner=owner, selection_label=LABEL, texts=(f"{BASE_TEXT} {LABEL}.",)
    )
    assert fails(leak.check_case(study, "c07")) == []
    write_bundle(
        study,
        owner=owner,
        selection_label=LABEL,
        texts=(f"{BASE_TEXT} {LABEL}. {NOTE}",),
    )
    assert fails(leak.check_case(study, "c07")) == [1, 5]
    write_bundle(
        study, owner=owner, selection_label=LABEL, texts=(f"{BASE_TEXT} {NOTE[:24]}",)
    )
    assert (
        fails(leak.check_case(study, "c07")) == []
    )  # 24 characters: under the run length


def test_audit_ignores_the_label_of_a_click_but_hits_on_a_note_sentence(study, capsys):
    write_bundle(study, owner=f"{LABEL}\n{NOTE}", selection_label=LABEL)
    write_prompt(
        study,
        "runs/a1/c07/run-1/out/request.json",
        f"{BASE_TEXT} Option: {LABEL}.",
        as_json=True,
    )
    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
    assert code == 0 and "1 prompt file(s) searched, 0 hit(s)" in out
    write_prompt(study, "judgments/c07/o1-vs-o2/j1-ab/input.txt", f"Judge text. {NOTE}")
    code, out, err = run(leak.audit_main, ["--study", study], capsys)
    assert (
        code == 1
        and "HIT c07" in out
        and "judgments/c07/o1-vs-o2/j1-ab/input.txt" in out
    )
    assert "runs/a1/c07/run-1/out/request.json" not in out and NOTE not in out + err


def test_audit_notes_a_pure_click_as_having_nothing_to_audit(study, capsys):
    write_bundle(study, owner=LABEL, selection_label=LABEL)
    write_prompt(
        study,
        "runs/a1/c07/run-1/out/request.json",
        f"{BASE_TEXT} {LABEL}",
        as_json=True,
    )
    code, out, _ = run(leak.audit_main, ["--study", study], capsys)
    assert code == 0 and "NOTE c07" in out and "0 hit(s)" in out


# ---------------------------------------------------------------- staged-diff guard


@pytest.fixture(autouse=True)
def _clean_git_env(monkeypatch):
    for name in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_COMMON_DIR"):
        monkeypatch.delenv(name, raising=False)


def git(repo: Path, *args: str) -> None:
    subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "user.name=t",
            "-c",
            "commit.gpgsign=false",
            *args,
        ],
        check=True,
        capture_output=True,
        text=True,
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    path = tmp_path / "repo"
    path.mkdir()
    git(path, "init", "-q")
    (path / "README.md").write_text("A plain readme.\n", encoding="utf-8")
    git(path, "add", "README.md")
    git(path, "commit", "-q", "-m", "init")
    return path


def guard(study, repo, capsys):
    return run(leak.leak_guard_main, ["--study", study, "--repo", repo], capsys)


def test_guard_blocks_a_staged_excerpt(study, repo, capsys):
    write_bundle(study)
    (repo / "notes.md").write_text(
        f"Copied by mistake: {BASE_TEXT}\n", encoding="utf-8"
    )
    git(repo, "add", "notes.md")
    code, out, err = guard(study, repo, capsys)
    assert (
        code == 1
        and "E-PRIVATE-STAGED" in err
        and "excerpt excerpts/c07/x01.txt" in out
    )
    assert "cache layer" not in out + err


def test_guard_blocks_a_staged_key_quote_even_inside_escaped_json(study, repo, capsys):
    write_bundle(study)
    (repo / "scores.json").write_text(
        json.dumps({"note": f"line one\n{OWNER}\nline three"}), encoding="utf-8"
    )
    git(repo, "add", "scores.json")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err and "key quote c07" in out


def test_guard_blocks_a_staged_file_located_under_the_private_root(study, repo, capsys):
    write_bundle(study)
    os.symlink(study / "excerpts" / "c07" / "x01.txt", repo / "link.txt")
    git(repo, "add", "link.txt")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err
    assert "staged file under the private root: link.txt" in out


def test_guard_passes_a_summary_that_only_names_the_private_root(study, repo, capsys):
    write_bundle(study)
    (repo / "summary.md").write_text(
        f"Scores were computed from files kept in the private root {study} and nothing else.\n",
        encoding="utf-8",
    )
    git(repo, "add", "summary.md")
    code, out, err = guard(study, repo, capsys)
    assert code == 0, err
    assert "0 hit(s)" in out


def test_guard_passes_a_clean_non_empty_staged_diff(study, repo, capsys):
    write_bundle(study)
    (repo / "freeze.json").write_text(
        '{"cases": 30, "ids": ["c01", "c02"]}\n', encoding="utf-8"
    )
    git(repo, "add", "freeze.json")
    code, out, _ = guard(study, repo, capsys)
    assert code == 0 and "1 staged file(s)" in out


def test_guard_exits_1_when_nothing_is_staged(study, repo, capsys):
    write_bundle(study)
    (repo / "unstaged.md").write_text("not staged\n", encoding="utf-8")
    code, _, err = guard(study, repo, capsys)
    assert code == 1 and "E-NOTHING-STAGED" in err


def test_guard_never_passes_when_the_study_holds_nothing_to_look_for(
    study, repo, capsys
):
    (study / "keys").mkdir()
    (repo / "a.md").write_text("some text\n", encoding="utf-8")
    git(repo, "add", "a.md")
    code, _, err = guard(study, repo, capsys)
    assert code == 1 and "E-NOTHING-AUDITED" in err


DASH_OWNER = "We settle on the second approach \u2014 because the migration path stays reversible and cheap"
EMOJI_OWNER = "We settle on the second approach \U0001f642 because the migration path stays reversible and cheap"
DROPPED_QUOTE = "Park the retry rewrite until the queue drains completely and the dashboards stay green"
DEV_QUOTE = (
    "Keep the sandbox flag off while the harness replays every recorded session twice"
)
PROBE_SENTENCE = "Which of the two rollout orders leaves the fewest services unreachable during the switch"


@pytest.mark.parametrize(
    "owner", [DASH_OWNER, EMOJI_OWNER], ids=["em-dash", "surrogate-pair"]
)
def test_guard_blocks_a_key_quote_staged_with_u_escapes(study, repo, capsys, owner):
    write_bundle(study, owner=owner)
    staged = json.dumps(
        {"note": owner}
    )  # json.dumps defaults write non-ASCII as \uXXXX
    assert "\\u" in staged and owner not in staged
    (repo / "scores.json").write_text(staged, encoding="utf-8")
    git(repo, "add", "scores.json")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err and "key quote c07" in out


def test_guard_survives_malformed_escapes_in_the_staged_diff(study, repo, capsys):
    write_bundle(study)
    (repo / "odd.txt").write_text(
        "bad \\u12 and lone \\ud83d and \\q and trailing \\\n", encoding="utf-8"
    )
    git(repo, "add", "odd.txt")
    code, out, err = guard(study, repo, capsys)
    assert code == 0, err
    assert "0 hit(s)" in out


def test_json_unescape_decodes_the_json_escapes_and_leaves_malformed_ones():
    f = leak._json_unescape
    assert f("a\\u2014b") == "a\u2014b"
    assert f("\\ud83d\\ude42") == "\U0001f642"
    assert f('say \\"hi\\" \\\\ \\/ \\n\\t') == 'say "hi" \\ / \n\t'
    assert f("\\\\u2014") == "\\u2014"  # an escaped backslash, then the letters u2014
    assert (
        f("\\ud83d\\u0041") == "\\ud83dA"
    )  # a lone high surrogate stays, the next escape decodes
    for odd in ("\\u12", "\\ud83d", "\\ude42", "\\q", "tail\\"):
        assert f(odd) == odd


@pytest.mark.parametrize("folder", ["dev", "probes"])
def test_guard_blocks_a_staged_symlink_into_dev_and_probes(study, repo, capsys, folder):
    write_bundle(study)
    target = study.parent / folder / "item.txt"
    target.parent.mkdir()
    target.write_text("anything at all\n", encoding="utf-8")
    os.symlink(target, repo / "link.txt")
    git(repo, "add", "link.txt")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err
    assert "staged file under the private root: link.txt" in out


def write_probe_file(study: Path, text: str) -> None:
    probes = study.parent / "probes"
    probes.mkdir(exist_ok=True)
    (probes / "p01.json").write_text(
        json.dumps(
            {
                "probe_id": "p01",
                "question": "Q?",
                "options": [{"id": "o1", "text": "A"}],
                "context": text,
            }
        ),
        encoding="utf-8",
    )


def test_guard_blocks_a_staged_probe_text_sentence(study, repo, capsys):
    write_bundle(study)
    write_probe_file(study, f"Background. {PROBE_SENTENCE}.")
    (repo / "notes.md").write_text(
        f"Pasted by mistake: {PROBE_SENTENCE}\n", encoding="utf-8"
    )
    git(repo, "add", "notes.md")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err and "probe probes/p01.json" in out
    assert "rollout" not in out + err


def test_guard_also_scans_a_study_own_probes_folder(study, repo, capsys):
    write_bundle(study)
    own = study.parent / "probes-own"
    own.mkdir()
    (own / "p01.json").write_text(
        json.dumps(
            {
                "probe_id": "p01",
                "question": "Q?",
                "options": [{"id": "o1", "text": "A"}],
                "context": PROBE_SENTENCE,
            }
        ),
        encoding="utf-8",
    )
    (repo / "notes.md").write_text(
        f"Pasted by mistake: {PROBE_SENTENCE}\n", encoding="utf-8"
    )
    git(repo, "add", "notes.md")
    code, out, err = guard(study, repo, capsys)
    assert (
        code == 1 and "E-PRIVATE-STAGED" in err and "probe probes-own/p01.json" in out
    )


def test_guard_blocks_a_staged_dev_excerpt_and_dev_key_quote(study, repo, capsys):
    write_bundle(study)
    dev = study.parent / "dev"
    (dev / "excerpts" / "d01").mkdir(parents=True)
    (dev / "excerpts" / "d01" / "x01.txt").write_text(
        f"Dev note. {BASE_TEXT} Done.", encoding="utf-8"
    )
    (dev / "keys").mkdir()
    (dev / "keys" / "d01.key.json").write_text(
        json.dumps({"case_id": "d01", "owner_words": DEV_QUOTE}), encoding="utf-8"
    )
    (repo / "a.md").write_text(f"{BASE_TEXT}\n", encoding="utf-8")
    (repo / "b.md").write_text(f"{DEV_QUOTE}\n", encoding="utf-8")
    git(repo, "add", "a.md", "b.md")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err
    assert (
        "excerpt dev/excerpts/d01/x01.txt" in out
        and "key quote dev/d01.key.json" in out
    )


def test_guard_passes_a_summary_that_only_names_dev_and_probes(study, repo, capsys):
    write_bundle(study)
    write_probe_file(study, PROBE_SENTENCE)
    (study.parent / "dev").mkdir()
    (repo / "summary.md").write_text(
        f"Development cases live in {study.parent / 'dev'} and probe items in {study.parent / 'probes'}; "
        "dev/ and probes/ hold nothing that is committed.\n",
        encoding="utf-8",
    )
    git(repo, "add", "summary.md")
    code, out, err = guard(study, repo, capsys)
    assert code == 0, err
    assert "0 hit(s)" in out


def test_guard_blocks_a_staged_key_quote_of_a_dropped_case(study, repo, capsys):
    write_bundle(study)
    dropped = study / "dropped" / "c05"
    (dropped / "keys").mkdir(parents=True)
    (dropped / "excerpts").mkdir()
    (dropped / "keys" / "c05.key.json").write_text(
        json.dumps({"case_id": "c05", "owner_words": DROPPED_QUOTE}), encoding="utf-8"
    )
    (dropped / "excerpts" / "x01.txt").write_text(
        f"Old excerpt. {PROBE_SENTENCE}.", encoding="utf-8"
    )
    (repo / "scores.json").write_text(
        json.dumps({"note": f"x\n{DROPPED_QUOTE}\ny"}), encoding="utf-8"
    )
    (repo / "other.md").write_text(f"{PROBE_SENTENCE}\n", encoding="utf-8")
    git(repo, "add", "scores.json", "other.md")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err
    assert "dropped dropped/c05/keys/c05.key.json" in out
    assert "dropped dropped/c05/excerpts/x01.txt" in out
    assert "migration" not in out + err and "queue" not in out + err


def test_guard_blocks_a_staged_key_quote_of_a_dropped_dev_case(study, repo, capsys):
    write_bundle(study)
    keys = study.parent / "dev" / "dropped" / "d02" / "keys"
    keys.mkdir(parents=True)
    (keys / "d02.key.json").write_text(
        json.dumps({"case_id": "d02", "owner_words": DEV_QUOTE}), encoding="utf-8"
    )
    (repo / "b.md").write_text(f"{DEV_QUOTE}\n", encoding="utf-8")
    git(repo, "add", "b.md")
    code, out, err = guard(study, repo, capsys)
    assert code == 1 and "dropped dev/dropped/d02/keys/d02.key.json" in out


def test_guard_outside_a_repository_exits_1(study, tmp_path, capsys):
    write_bundle(study)
    plain = tmp_path / "plain"
    plain.mkdir()
    code, _, err = guard(study, plain, capsys)
    assert code == 1 and "E-GIT" in err


# ---------------------------------------------------------------- private-root guard


def test_assert_private_root_exits_1_for_a_root_inside_a_repository(repo, capsys):
    inside = repo / "deep" / "study"
    inside.mkdir(parents=True)
    with pytest.raises(SystemExit) as exc:
        leak.assert_private_root(inside)
    assert exc.value.code == 1
    assert "E-PRIVATE-ROOT" in capsys.readouterr().err


def test_assert_private_root_accepts_a_root_outside_every_repository(study):
    leak.assert_private_root(study)


@pytest.mark.parametrize("main", ["leak_check_main", "audit_main", "leak_guard_main"])
def test_every_command_calls_the_private_root_guard_first(main, repo, capsys):
    inside = repo / "study"
    inside.mkdir()
    code, _, err = run(getattr(leak, main), ["--study", inside], capsys)
    assert code == 1 and "E-PRIVATE-ROOT" in err


# ---------------------------------------------------------------- module rules


def test_leak_module_imports_no_subprocess_and_no_live_module():
    tree = ast.parse(inspect.getsource(leak))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            names.add(node.module or "")
            names.update(f"{node.module}.{a.name}" for a in node.names)
    assert "subprocess" not in names
    assert not {
        n
        for n in names
        if n.rpartition(".")[2] in ("runner", "evidence", "proxy", "case_audit")
    }
    assert "superclaude.cli.pipeline.process" not in names
    assert "os.system" not in inspect.getsource(leak)


def test_leak_module_runs_git_only_through_proc_with_read_only_subcommands():
    tree = ast.parse(inspect.getsource(leak))
    subcommands = {
        node.args[1].value
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "_git"
        and len(node.args) > 1
        and isinstance(node.args[1], ast.Constant)
    }
    assert subcommands == {"diff", "rev-parse"}
    assert subcommands <= _proc.GIT_READ
    assert "run_readonly" in inspect.getsource(leak)


def test_leak_functions_that_read_keys_are_registered_as_key_openers():
    registered = set(cases.KEY_OPENERS)
    for name in (
        "load_study_keys",
        "read_build",
        "read_later_text",
        "check_case",
        "audit_study",
        "guard_staged",
    ):
        dotted = f"{leak.__name__}.{name}"
        assert dotted in registered and callable(getattr(leak, name))
    assert not registered & set(cases.MODEL_INPUT_PATH)


# ---------------------------------------------------------------- issue 1770

SHORT = "Keep the old cache"  # 18 characters: below the 25 of check 1


def test_a_short_answer_copied_into_an_excerpt_fails_and_is_flagged(study):
    write_bundle(study, owner=SHORT, texts=(f"Note: {SHORT} for now.",))
    findings = leak.check_case(study, "c07", max_number=10**6)
    assert 1 in fails(findings) and 1 in flags(findings)


def test_a_too_short_answer_is_only_flagged(study):
    write_bundle(study, owner="Keep it", texts=("Keep it simple.",))
    findings = leak.check_case(study, "c07", max_number=10**6)
    assert not fails(findings) and flags(findings) == [1]


def test_a_clicked_answer_has_nothing_to_search(study):
    write_bundle(study, owner=SHORT, selection_label=SHORT, texts=(f"{SHORT}.",))
    assert leak.check_case(study, "c07", max_number=10**6) == []


def test_a_short_answer_that_is_an_options_text_is_not_a_fail(study):
    write_bundle(study, owner="One shared store", texts=("Use One shared store.",))
    path = study / "cases" / "c07.public.json"
    public = json.loads(path.read_text(encoding="utf-8"))
    public["decision"]["question"] = "One shared store, or Stores split by region?"
    path.write_text(json.dumps(public), encoding="utf-8")
    findings = leak.check_case(study, "c07", max_number=10**6)
    assert not any("question holds" in f[2] for f in findings)
    assert not fails(findings) and [f[0] for f in findings] == ["FLAG", "FLAG"]


@pytest.mark.parametrize("dot_dev", [False, True])
def test_guard_searches_the_case_folder_the_study_names(
    tmp_path, repo, capsys, dot_dev
):
    data = tmp_path / "data"
    study, other = data / "s1", data / "pilot-cases"
    write_bundle(other)
    study.mkdir(parents=True)
    checkout = repo / ".dev" if dot_dev else repo
    if dot_dev:  # its own repository, as the `.dev` submodule is
        checkout.mkdir()
        git(checkout, "init", "-q")
    committed = checkout / "decide-eval" / "studies" / "s1"
    committed.mkdir(parents=True)
    (committed / "study.json").write_text(json.dumps({"case_dir": "pilot-cases"}))
    (checkout / "notes.md").write_text(f"Copied: {BASE_TEXT}\n", encoding="utf-8")
    git(checkout, "add", "notes.md")
    code, out, err = guard(study, checkout, capsys)
    assert code == 1 and "E-PRIVATE-STAGED" in err and "pilot-cases/" in out


@pytest.mark.parametrize(
    "options,owner,question,failing",
    [
        (["Yes", "No"], "do not cache now", "Do not cache now?", True),
        (
            ["Keep the cache", "Keep the cache and add a TTL"],
            "and add a TTL",
            "Keep the cache, or Keep the cache and add a TTL?",
            False,
        ),
    ],
)
def test_options_are_cut_from_the_question_as_whole_phrases(
    study, options, owner, question, failing
):
    write_bundle(study, owner=owner)
    path = study / "cases" / "c07.public.json"
    public = json.loads(path.read_text(encoding="utf-8"))
    public["decision"]["question"] = question
    public["decision"]["options"] = [
        {"id": f"o{i}", "text": t} for i, t in enumerate(options, start=1)
    ]
    path.write_text(json.dumps(public), encoding="utf-8")
    findings = leak.check_case(study, "c07", max_number=10**6)
    assert any("question holds" in f[2] for f in findings) is failing
