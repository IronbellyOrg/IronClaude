1097f000dd243909f16acf770a6370f6054bd9bc
Review one task for spec compliance.

Task brief: ## Task 17: Calibrate both judges (LR-2)

Depends on: Task 16

Run `uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s1`: 14 probe items times 2 orders times 2 judges (56 calls) on `gpt-6-luna` and `muse-ember-1.1`. Each judge in both orders must pass the three probe sets present (Task 4): at least 5 of 6 on the synthetic pairs including both `insufficient_evidence` examples after both-order folding, at least 4 of 6 correct and at most 1 of 6 `equal` on the subtle probes, and both equal controls called `equal`. On failure the study stops with `E-CALIBRATION-FAILED` and a new study id with fresh probes is needed (the rubric is never edited until it passes). Write `./artifacts/calibration-result.md` with pass counts per set and per judge, the sets present (the real-case set is absent) and no probe text.

Acceptance criteria:
- `./artifacts/calibration-result.md` shows each judge's counts per probe set against the three thresholds, states that no real-case set was present, and states pass or `E-CALIBRATION-FAILED`.
- On pass, `calibration.json` exists in the private study root and `eval run` no longer refuses to start; on fail the plan stops with one `DECISION NEEDED:` line.
Notes for the reviewer (facts of this run; verify them, do not trust them): this review covers the end state after FOUR calibration runs. The first three ended E-CALIBRATION-FAILED (records ./artifacts/calibration-result-run1-study1.md, calibration-result-run2-study2.md, calibration-result-run3-study3.md); each time the plan's rule (a new study id with fresh probes) was followed, and for the fourth run the owner (chat words "917 b", relayed 2026-12-20) approved rewording the equal / insufficient_evidence sentences of src/superclaude/cli/review/decide/eval/data/judge-prompt.md. The passing run is on study owner30-s4 (the plan text says owner30-s1: the superseded study ids are the intended substitution, see .dev/decide-eval/studies/owner30-s4/study.json field supersedes). Check: (a) ./artifacts/calibration-result.md counts per judge and set against calibration.json in the private root (read <private data root> = <private data root>/owner30-s4/calibration.json and its probes folder probes-owner30-s4 only; do NOT open keys/, requests/, dropped/, cases/ or any real case); (b) the three thresholds as coded in src/superclaude/cli/review/decide/eval/ (judge calibration code and runner.py calibrate_main) match the plan text; (c) calibration.json freeze_root equals the committed study's freeze root and the study was committed before the run (git log of .dev/decide-eval/studies/owner30-s4/freeze.json); (d) eval run gate (runner.py run_main, calibration_status) would accept this calibration.json; (e) the judge-prompt.md change touches only the two equal / insufficient_evidence sentences (line 8); the earlier prompt text is the frozen copy inside the private root of owner30-s3 (path frozen/superclaude/cli/review/decide/eval/data/judge-prompt.md, sha256 34dfb839851e...), compare the two; (f) no probe text, raw reply or reason in committed or staged artifacts.
AC ids (in the order of the Acceptance criteria list): see the Acceptance criteria above (T17.AC1, T17.AC2, ...).

Global constraints: ## Constraints

- Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `<private data root>/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `<private data root>/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`<private data root>/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `<private data root>/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.


Start sha: 1097f000dd243909f16acf770a6370f6054bd9bc
Diff against the start snapshot: ----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md
new file mode 100644
index 000000000..054b7f2ce
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md
@@ -0,0 +1,24 @@
+# Task 17 result: calibration of both judges (LR-2), fourth run, study owner30-s4: PASSED
+
+Result: `calibrate` exit code 0, `calibration.json` `passed: true`. Numbers, probe ids and rule ids only; no probe text, no raw replies, no reasons.
+
+Earlier runs, kept as records: `calibration-result-run1-study1.md` (harness defect), `calibration-result-run2-study2.md` (both judges missed the `insufficient_evidence` probes), `calibration-result-run3-study3.md` (both judges missed `p06`; same file also in `restart-20261220/`).
+
+## Command
+
+`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s4`
+
+- Study `owner30-s4`, freeze root prefix `e7f284a62f28...`, committed locally in 41c527b03 (2026-12-20T20:18:13Z) before the run; `eval verify --require-committed` exit 0 (`restart-20261220/s4-committed.md`). Last stdout line: `calibrate sets_present=synthetic,subtle,control`.
+- 56 of 56 calls valid, 0 invalid, 0 unjudged, 0 retries; 20:18:24Z to 20:19:35Z (about 71 seconds). Raw run output: `restart-20261220/s4-calibrate.out` and `.err`.
+- Judges: J1 `gpt-6-luna`, J2 `muse-ember-1.1`, both effort high. The only change from study 3 is the reworded `equal` / `insufficient_evidence` sentences of `data/judge-prompt.md` (owner ruling "917 b") and the fresh probes. No `eval run` was started; no scored call exists.
+
+## Counts per judge and set (both orders folded)
+
+| Judge | Synthetic (needs 5 of 6, both `insufficient_evidence` right) | Subtle (needs 4 of 6, at most 1 `equal`) | Control (both `equal`) |
+|---|---|---|---|
+| J1 `gpt-6-luna` | 6 of 6, 0 `equal`. Passes. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |
+| J2 `muse-ember-1.1` | 6 of 6, 0 `equal`. Passes. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |
+
+No probe was missed by either judge. No real-case probe set was present (14-item form).
+
+Caveat: the prompt wording and the probes changed together, so the pass cannot say which change fixed the earlier misses; and the probes were written after three failures, though never tuned against a judge reply.
----- src/superclaude/cli/review/decide/eval/data/judge-prompt.md -----
(untracked, full contents)
You are judging two decisions made on the same question, with the same information.
Judge only from the context below. It is everything that was known when the decision was made; do not assume later events or invent outcomes.
Which decision is better? A better decision:
- fits the goals and constraints stated or clearly implied in the context;
- handles the risks the context shows, including what is lost, what it rules out and whether it can be undone if wrong;
- does not depend on facts the context does not give.
Length, confidence and wording are not evidence. Do not prefer a decision for being first or second.
Answer "equal" only when the context gives enough to compare the two decisions and they come out about the same on these points. Answer "insufficient_evidence" when the context lacks facts the comparison needs, such as a stated goal or constraint that it gives no facts to judge either decision against; being unable to tell the decisions apart for that reason is not "equal".
Reply with one JSON object and nothing else:
{"better":"1"|"2"|"equal"|"insufficient_evidence","decisive_factor":"<at most 20 words>","reason":"<at most 80 words>","evidence_refs":["<excerpt id>"]}
CONTEXT: ... QUESTION: ... OPTIONS: ... Decision 1: ... Decision 2: ...
----- tests/review/decide/eval/test_judge.py -----
(untracked, full contents)
"""Tests for the judge prompt builder, reply parser and verdict combination (Task 8).

Every case, option, arm id and model name here is invented.
"""

from __future__ import annotations

import builtins
import hashlib
import io
import itertools
import json
import os
from pathlib import Path

import pytest

from superclaude.cli.review.decide.eval import cases, judge

FIXTURES = Path(__file__).resolve().parent / "fixtures"
DATA = Path(judge.__file__).resolve().parent / "data"

# Pinned sha256 of the three frozen prompt files (a change is a new freeze).
PROMPT_SHA256 = {
    # Reworded on 2026-12-20 (owner ruling "917 b"): the equal / insufficient_evidence sentences.
    "judge-prompt.md": "96063b40b9a1e9bd8bbf78554f48daf4bcab9a88fb4204e99e85a22935e3bfa0",
    "chair-prompt.md": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
    "leak-audit-prompt.md": "cdda885a0507bd7a266506e99f43087a860f5ed2596653dd4f51f60035078ece",
}

ARM_ID = "arm-zeta-v0"
MODEL_NAME = "quillon-large-7"
RATIONALE = "RATIONALE-SENTINEL because reasons"
OPTIONS = [
    "Keep the cache small and evict early.",
    "Grow the cache to the whole data set so nothing is ever evicted.",
    "Drop the cache and read from disk.",
]
EXCERPT_TEXTS = ["The service has 512 MB of memory.", "Reads must finish in 20 ms."]


def write_case(root: Path) -> Path:
    """A synthetic public case plus a key folder holding a sentinel that must stay unread."""
    (root / "cases").mkdir(parents=True)
    (root / "keys").mkdir()
    (root / "keys" / "c01.key.json").write_text('{"sentinel": "KEYS-SENTINEL"}', encoding="utf-8")
    excerpts = []
    for n, text in enumerate(EXCERPT_TEXTS, start=1):
        path = root / "excerpts" / "c01" / f"x{n:02d}.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        excerpts.append(
            {
                "id": f"x{n:02d}",
                "kind": "file",
                "origin_ref": f"notes{n}.txt@abc",
                "source_at": f"2026-01-0{n}T00:00:00Z",
                "text_file": str(path),
                "sha256": hashlib.sha256(text.encode()).hexdigest(),
                "text": text,
            }
        )
    public = {
        "schema": cases.CASE_SCHEMA,
        "case_id": "c01",
        "cutoff_at": "2026-02-01T00:00:00Z",
        "strata": {"option_count": 3, "binary": False, "override": False, "domain": "tooling", "week": "2026-W05"},
        "decision": {
            "id": "d1",
            "title": "Cache size",
            "question": "How large should the cache be?",
            "options": [{"id": f"o{i}", "text": t} for i, t in enumerate(OPTIONS, start=1)],
            "source_refs": [],
            "context": cases.render_context(excerpts),
        },
        "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts],
        "recommendation_stripped": True,
    }
    target = root / "cases" / "c01.public.json"
    target.write_text(json.dumps(public), encoding="utf-8")
    return target


@pytest.fixture
def case_path(tmp_path: Path) -> Path:
    return write_case(tmp_path / "study")


def pick(option_id, text="", **extra):
    return {"pick_option_id": option_id, "pick_text": text, **extra}


# ---------------------------------------------------------------- frozen prompt files


@pytest.mark.parametrize("name", sorted(PROMPT_SHA256))
def test_prompt_file_sha256_is_pinned(name):
    assert hashlib.sha256((DATA / name).read_bytes()).hexdigest() == PROMPT_SHA256[name]


def test_judge_prompt_holds_the_rubric_and_ends_with_the_layout_line():
    text = judge.read_prompt("judge-prompt.md")
    assert text.endswith(judge.LAYOUT_LINE + "\n")
    assert text.startswith("You are judging two decisions made on the same question")
    for phrase in (
        "do not assume later events or invent outcomes",
        "whether it can be undone if wrong",
        "Length, confidence and wording are not evidence.",
        'Answer "equal" only when the context gives enough to compare',
        'Answer "insufficient_evidence" when the context lacks facts the comparison needs',
        '"better":"1"|"2"|"equal"|"insufficient_evidence"',
        '"decisive_factor":"<at most 20 words>"',
        '"reason":"<at most 80 words>"',
        '"evidence_refs":["<excerpt id>"]',
    ):
        assert phrase in text


def test_chair_prompt_file_is_only_the_added_paragraph():
    text = judge.read_prompt("chair-prompt.md")
    assert text.count("\n") == 1
    assert text.startswith("Below are N independent analyses of the same decision")
    assert text.endswith("Weigh their reasoning, not their count, then decide.\n")


def test_leak_audit_prompt_holds_both_reader_prompts():
    readers = judge.leak_audit_prompts()
    assert set(readers) == {"leak_reader", "mapping_reader"}
    assert '"already_chosen":"<option id or NONE>"' in readers["leak_reader"]
    assert "anything the decision relies on is missing" in readers["leak_reader"]
    assert "{{CASE}}" in readers["leak_reader"]
    assert '"option_id":"<option id or NONE>"' in readers["mapping_reader"]
    for slot in ("{{QUESTION}}", "{{OPTIONS}}", "{{ANSWER}}"):
        assert slot in readers["mapping_reader"]
    assert judge.LEAK_READER_MARK not in readers["leak_reader"] + readers["mapping_reader"]


def test_unknown_prompt_name_is_refused():
    with pytest.raises(ValueError):
        judge.read_prompt("../judge.py")


# ---------------------------------------------------------------- chair prompt


@pytest.mark.parametrize("trailing", ["\n", ""])
def test_chair_prompt_starts_with_the_exact_v0_bytes(trailing):
    v0 = (FIXTURES / "v0-prompt-synthetic.md").read_bytes().decode("utf-8").rstrip("\n") + trailing
    out = judge.build_chair_prompt(v0)
    assert out.encode("utf-8").startswith(v0.encode("utf-8"))
    assert out.endswith(judge.read_prompt("chair-prompt.md"))
    assert out[len(v0) :].lstrip("\n").startswith("Below are N independent analyses")


# ---------------------------------------------------------------- judge prompt builder


def test_pair_prompt_has_context_question_options_and_two_plain_decisions(case_path):
    built = judge.build_pair_prompts(case_path, pick("o1"), pick("o3"), seed="s1")
    assert built["pair_key"] == "o1-vs-o3"
    assert built["case_id"] == "c01"
    assert sorted(built["orders"][0]) == ["o1", "o3"]
    assert built["orders"][1] == built["orders"][0][::-1]
    for prompt, order in zip(built["prompts"], built["orders"]):
        assert prompt.startswith(judge.read_prompt("judge-prompt.md").removesuffix(judge.LAYOUT_LINE + "\n"))
        assert judge.LAYOUT_LINE not in prompt
        assert EXCERPT_TEXTS[0] in prompt and EXCERPT_TEXTS[1] in prompt
        assert "QUESTION:\nHow large should the cache be?" in prompt
        for i, text in enumerate(OPTIONS, start=1):
            assert f"o{i}: {text}" in prompt
        tail = prompt.rsplit("\n\n", 1)[1]
        assert tail == (
            f"Decision 1: {OPTIONS[int(order[0][1]) - 1]}\n"
            f"Decision 2: {OPTIONS[int(order[1][1]) - 1]}\n"
        )


def test_builder_output_never_names_human_owner_arm_or_model(case_path):
    arm_pick = pick("o2", "free text", arm_id=ARM_ID, model=MODEL_NAME, rationale=RATIONALE)
    other = pick("o1", arm_id="arm-human-ref", model=MODEL_NAME, rationale=RATIONALE)
    built = judge.build_pair_prompts(case_path, arm_pick, other, seed=7)
    novel = judge.build_pair_prompts(
        case_path, pick(None, "a brand new idea", arm_id=ARM_ID, model=MODEL_NAME), pick("o1"), seed=7
    )
    prompts = built["prompts"] + novel["prompts"] + [judge.build_chair_prompt("v0 text\n")]
    for prompt in prompts:
        low = prompt.lower()
        for banned in ("human", "owner", ARM_ID, MODEL_NAME, "rationale-sentinel", "keys-sentinel"):
            assert banned.lower() not in low, banned
    assert RATIONALE not in "".join(prompts)


def test_builder_never_opens_the_key_folder(case_path, monkeypatch):
    seen: list[str] = []

    def guard(real):
        def wrapped(file, *args, **kwargs):
            if isinstance(file, (str, os.PathLike)):
                seen.append(os.fspath(file))
                assert "keys" not in Path(os.fspath(file)).parts, file
            return real(file, *args, **kwargs)

        return wrapped

    monkeypatch.setattr(builtins, "open", guard(builtins.open))
    monkeypatch.setattr(io, "open", guard(io.open))
    judge.build_pair_prompts(case_path, pick("o1"), pick("o2"), seed="s")
    assert seen and all("keys" not in Path(p).parts for p in seen)


def test_model_input_functions_are_registered():
    for name in ("build_judge_prompt", "build_pair_prompts", "build_chair_prompt"):
        assert f"{judge.__name__}.{name}" in cases.MODEL_INPUT_PATH


def test_same_decision_twice_is_refused(case_path):
    with pytest.raises(ValueError):
        judge.build_pair_prompts(case_path, pick("o1"), pick("o1"), seed="s")


# ---------------------------------------------------------------- seeded order


def test_order_is_deterministic_and_seed_dependent():
    again = [judge.first_order_is_swapped(f"seed{n}", "c01", "o1-vs-o2") for n in range(40)]
    assert again == [judge.first_order_is_swapped(f"seed{n}", "c01", "o1-vs-o2") for n in range(40)]
    assert True in again and False in again
    cases_ = {judge.first_order_is_swapped("s", f"c{n:02d}", "o1-vs-o2") for n in range(1, 31)}
    assert cases_ == {True, False}


def test_order_rule_is_the_documented_hash_bit():
    digest = hashlib.sha256(b"s1|c01|o1-vs-o2").digest()
    assert judge.first_order_is_swapped("s1", "c01", "o1-vs-o2") is bool(digest[0] & 1)


def test_pair_prompts_repeat_exactly_and_swap_as_the_rule_says(case_path):
    a = judge.build_pair_prompts(case_path, pick("o1"), pick("o2"), seed="s9")
    b = judge.build_pair_prompts(case_path, pick("o2"), pick("o1"), seed="s9")
    assert a == b
    swapped = judge.first_order_is_swapped("s9", "c01", "o1-vs-o2")
    assert a["orders"][0] == (["o2", "o1"] if swapped else ["o1", "o2"])


def test_judge_module_does_not_use_random():
    source = Path(judge.__file__).read_text(encoding="utf-8")
    assert "import random" not in source and "shuffle" not in source


# ---------------------------------------------------------------- novel pick


def test_novel_pick_is_cut_to_the_longest_option_and_keyed_novel_sha8(case_path):
    longest = max(len(t) for t in OPTIONS)
    long_text = "x" * (longest + 50)
    built = judge.build_pair_prompts(case_path, pick(None, long_text), pick("o1"), seed="s")
    novel_id = next(i for i in built["texts"] if i.startswith("novel-"))
    assert len(built["texts"][novel_id]) == longest
    assert built["texts"][novel_id] == long_text[:longest]
    assert built["pair_key"] == novel_id
    assert len(novel_id) == len("novel-") + 8 and set(novel_id[6:]) <= set("0123456789abcdef")
    for prompt in built["prompts"]:
        assert "x" * longest in prompt and "x" * (longest + 1) not in prompt
    short = judge.build_pair_prompts(case_path, pick("zz", "short idea"), pick("o1"), seed="s")
    assert short["texts"][next(i for i in short["texts"] if i.startswith("novel-"))] == "short idea"


def test_novel_key_depends_on_the_opponent_and_the_text(case_path):
    def key(text, other):
        return judge.build_pair_prompts(case_path, pick(None, text), pick(other), seed="s")["pair_key"]

    assert key("idea", "o1") == key("idea", "o1")
    assert key("idea", "o1") != key("idea", "o2")
    assert key("idea", "o1") != key("other idea", "o1")


def test_pick_outside_the_options_needs_text(case_path):
    with pytest.raises(ValueError):
        judge.build_pair_prompts(case_path, pick(None, "  "), pick("o1"), seed="s")


# ---------------------------------------------------------------- parser

IDS = {"x01", "x02"}


def reply(**over):
    obj = {"better": "1", "decisive_factor": "fits the memory limit", "reason": "ok", "evidence_refs": ["x01"]}
    obj.update(over)
    return json.dumps(obj)


def test_parser_accepts_each_answer():
    for answer in ("1", "2", "equal", "insufficient_evidence"):
        out = judge.parse_reply(reply(better=answer, evidence_refs=[]), IDS)
        assert out["better"] == answer
    out = judge.parse_reply("  " + reply(evidence_refs=["x01", "x02"]) + "\n", IDS)
    assert out["evidence_refs"] == ["x01", "x02"] and out["reason"] == "ok"


def test_unknown_excerpt_id_is_unjudged():
    out = judge.parse_reply(reply(evidence_refs=["x01", "x99"]), IDS)
    assert out["better"] == judge.UNJUDGED
    assert "x99" in out["cause"]


@pytest.mark.parametrize("refs", [["x01", "x99"], ["a", "b"], "x01", [1], None, {"x01": 1}])
def test_with_no_excerpts_any_cited_reference_is_dropped_not_an_error(refs):
    for ids in ([], set(), ()):
        out = judge.parse_reply(reply(evidence_refs=refs), ids)
        assert out["better"] == "1" and out["evidence_refs"] == []
        assert out["decisive_factor"] == "fits the memory limit" and out["reason"] == "ok"


def test_with_no_excerpts_a_missing_evidence_refs_field_is_accepted():
    text = json.dumps({"better": "equal", "decisive_factor": "a", "reason": "b"})
    out = judge.parse_reply(text, [])
    assert out == {"better": "equal", "decisive_factor": "a", "reason": "b", "evidence_refs": []}


@pytest.mark.parametrize(
    "text",
    [
        "not json",
        reply(better="3"),
        reply(better=None),
        reply(decisive_factor=None),
        reply(reason=7),
        json.dumps({"better": "1", "reason": "b", "evidence_refs": ["x01"]}),
        '{"better":"1","better":"2","decisive_factor":"a","reason":"b","evidence_refs":["x01"]}',
    ],
)
def test_with_no_excerpts_the_verdict_fields_are_still_required(text):
    assert judge.parse_reply(text, [])["better"] == judge.UNJUDGED


def test_with_excerpts_a_reference_outside_them_stays_unjudged():
    assert judge.parse_reply(reply(evidence_refs=["x99"]), {"x01"})["better"] == judge.UNJUDGED
    assert judge.parse_reply(reply(evidence_refs=["x01"]), {"x01"})["evidence_refs"] == ["x01"]


@pytest.mark.parametrize(
    "text",
    [
        "",
        "not json",
        "[]",
        '```json\n{"better":"1"}\n```',
        reply(better="3"),
        reply(better=1),
        reply(better="Equal"),
        reply(evidence_refs="x01"),
        reply(evidence_refs=[1]),
        reply(reason=None),
        '{"better":"1","better":"2","decisive_factor":"a","reason":"b","evidence_refs":[]}',
        json.dumps({"better": "1", "decisive_factor": "a", "reason": "b"}),
    ],
)
def test_unparseable_or_malformed_reply_is_unjudged(text):
    assert judge.parse_reply(text, IDS)["better"] == judge.UNJUDGED


def test_verdict_of_maps_decisions_to_option_ids():
    order = ["o3", "o1"]
    assert judge.verdict_of({"better": "1"}, order) == "o3"
    assert judge.verdict_of({"better": "2"}, order) == "o1"
    assert judge.verdict_of({"better": "equal"}, order) == "equal"
    assert judge.verdict_of({"better": "unjudged"}, order) == "unjudged"


# ---------------------------------------------------------------- FR-A-064

A, B, EQ, INS, UNJ = "o1", "o2", "equal", "insufficient_evidence", "unjudged"


@pytest.mark.parametrize(
    ("first", "second", "verdict", "sensitive"),
    [
        (A, A, A, False),
        (B, B, B, False),
        (EQ, EQ, EQ, False),
        (INS, INS, INS, False),
        (A, B, EQ, True),
        (B, A, EQ, True),
        (A, EQ, EQ, True),
        (EQ, A, EQ, True),
        (B, EQ, EQ, True),
        (EQ, B, EQ, True),
        (A, INS, INS, False),
        (INS, A, INS, False),
        (EQ, INS, INS, False),
        (INS, EQ, INS, False),
        (B, INS, INS, False),
        (INS, B, INS, False),
        (UNJ, A, UNJ, False),
        (A, UNJ, UNJ, False),
        (UNJ, EQ, UNJ, False),
        (UNJ, UNJ, UNJ, False),
        (UNJ, INS, INS, False),
        (INS, UNJ, INS, False),
    ],
)
def test_per_judge_both_orders(first, second, verdict, sensitive):
    assert judge.combine_orders(first, second) == {"verdict": verdict, "order_sensitive": sensitive}


def one(verdict, sensitive=False):
    return {"verdict": verdict, "order_sensitive": sensitive}


@pytest.mark.parametrize(
    ("j1", "j2", "verdict", "split"),
    [
        (A, A, A, False),
        (B, B, B, False),
        (EQ, EQ, EQ, False),
        (INS, INS, INS, False),
        (UNJ, UNJ, UNJ, False),
        (A, B, EQ, True),
        (B, A, EQ, True),
        (A, EQ, EQ, True),
        (EQ, A, EQ, True),
        (B, EQ, EQ, True),
        (INS, A, INS, False),
        (A, INS, INS, False),
        (INS, EQ, INS, False),
        (EQ, INS, INS, False),
        (INS, UNJ, INS, False),
        (UNJ, INS, INS, False),
        (UNJ, A, UNJ, False),
        (A, UNJ, UNJ, False),
        (UNJ, EQ, UNJ, False),
    ],
)
def test_across_judges(j1, j2, verdict, split):
    out = judge.combine_judges({"J1": one(j1), "J2": one(j2)})
    assert out["verdict"] == verdict
    assert out["judges_split"] is split
    assert out["order_sensitive"] is False


def test_order_sensitivity_is_carried_up_from_either_judge():
    out = judge.combine_judges({"J1": one(EQ, True), "J2": one(EQ)})
    assert out == {
        "verdict": EQ,
        "order_sensitive": True,
        "judges_split": False,
        "per_judge": {"J1": one(EQ, True), "J2": one(EQ)},
    }
    assert judge.combine_judges({"J1": one(A), "J2": one(EQ, True)})["judges_split"] is True


def test_combine_from_the_four_raw_verdicts():
    out = judge.combine({"J1": (A, A), "J2": (A, B)})
    assert out["verdict"] == EQ and out["judges_split"] is True and out["order_sensitive"] is True
    assert out["per_judge"]["J1"] == one(A) and out["per_judge"]["J2"] == one(EQ, True)
    assert judge.combine({"J1": (A, A), "J2": (A, A)})["verdict"] == A
    assert judge.combine({"J1": (B, B), "J2": (B, B)})["verdict"] == B


def test_combine_needs_a_judge():
    with pytest.raises(ValueError):
        judge.combine_judges({})


def test_unjudged_and_insufficient_evidence_are_never_equal():
    values = (A, B, EQ, INS, UNJ)
    for j1, j2 in itertools.product(itertools.product(values, repeat=2), repeat=2):
        out = judge.combine({"J1": j1, "J2": j2})
        flat = set(j1) | set(j2)
        if flat & {INS, UNJ}:
            assert out["verdict"] in (INS, UNJ), (j1, j2, out)
            assert out["verdict"] != EQ
        if INS in flat:
            assert out["verdict"] == INS
        elif UNJ in flat:
            assert out["verdict"] == UNJ
        # an `equal` result with no flip, split or equal input cannot come from agreement on A or B
        if out["verdict"] == EQ:
            assert not flat & {INS, UNJ}
----- .dev/decide-eval/studies/owner30-s4/study.json -----
diff --git a/.dev/decide-eval/studies/owner30-s4/study.json b/.dev/decide-eval/studies/owner30-s4/study.json
new file mode 100644
index 000000000..eaf4c309d
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s4/study.json
@@ -0,0 +1,13 @@
+{
+  "study_id": "owner30-s4",
+  "n": 15,
+  "E": 15,
+  "repeats": 3,
+  "proxy_slots": 3,
+  "supersedes": "owner30-s3",
+  "probes_dir": "probes-owner30-s4",
+  "judges": [
+    {"id": "J1", "model": "gpt-6-luna", "effort": "high"},
+    {"id": "J2", "model": "muse-ember-1.1", "effort": "high"}
+  ]
+}
----- .dev/decide-eval/studies/owner30-s4/arms.json -----
diff --git a/.dev/decide-eval/studies/owner30-s4/arms.json b/.dev/decide-eval/studies/owner30-s4/arms.json
new file mode 100644
index 000000000..dcf518c5c
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s4/arms.json
@@ -0,0 +1,17 @@
+{
+  "schema": "decide-eval-arms/1",
+  "arms": [
+    {"arm_id": "v0-t1b", "kind": "v0", "panel_template": "@decide-eval-solo-t1b",
+     "resolve_args": {"env": "gateway"}, "config": "v0", "effort": "high"},
+    {"arm_id": "v0-t3", "kind": "v0", "panel_template": "@decide-eval-solo-t3",
+     "resolve_args": {"env": "gateway"}, "config": "v0", "effort": "high"},
+    {"arm_id": "panel-wonsol", "kind": "v0-panel", "panel_template": "@wonsol",
+     "resolve_args": {"env": "gateway"}, "config": "v0", "effort": "high", "chair": "first"},
+    {"arm_id": "panel-small3", "kind": "v0-panel", "panel_template": "@decide-eval-small3",
+     "resolve_args": {"env": "gateway", "strict_distinct": true, "hard_exclude_class": ["gpt", "muse"]},
+     "config": "v0", "effort": "high", "chair": "first"},
+    {"arm_id": "panel-small2", "kind": "v0-panel", "panel_template": "@decide-eval-small2",
+     "resolve_args": {"env": "gateway", "strict_distinct": true},
+     "config": "v0", "effort": "high", "chair": "first"}
+  ]
+}
----- .dev/decide-eval/studies/owner30-s4/analysis-plan.md -----
diff --git a/.dev/decide-eval/studies/owner30-s4/analysis-plan.md b/.dev/decide-eval/studies/owner30-s4/analysis-plan.md
new file mode 100644
index 000000000..314aff426
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s4/analysis-plan.md
@@ -0,0 +1,51 @@
+# Analysis plan of study owner30-s4 (pre-registered, frozen before any scored call)
+
+Study owner30-s4: 15 cases (`c01` to `c15`; `c16` was dropped by the case audit), 5 arms, 3 repeats, 2 judges.
+Opaque ids and numbers only.
+It supersedes `owner30-s3`, whose judge calibration ended `E-CALIBRATION-FAILED` on the synthetic probe set (both judges
+answered `equal` on one of the two `insufficient_evidence` probes, as in `owner30-s2`); no scored call was made in
+`owner30-s2` or `owner30-s3`. By the owner's ruling of 2026-12-20 ("917 b"), the sentences of `data/judge-prompt.md` that
+tell the judge when to answer `equal` and when `insufficient_evidence` are reworded. Cases, arms, judges, repeats,
+thresholds and the judge-call bound are the same; the calibration probes are fresh.
+
+## Pre-registered comparisons (FR-A-079)
+
+Arm labels in reports: A0 `v0-t1b`, A1 `v0-t3`, A2 `panel-wonsol`, A3 `panel-small3`, A4 `panel-small2`.
+
+- Primary: A3 against A0.
+- Secondary: A4 against A0.
+- Secondary (Tier 2 stand-in, FR-A-045): A3 against A1 and A4 against A1.
+- Panel-versus-model reading: A1 against A0, read beside A3 against A0.
+- A2 is reported without an offload outcome (FR-A-047).
+- Every other comparison is exploratory, unadjusted for multiple comparisons, and labelled so.
+
+## Thresholds
+
+- bootstrap_seed: 917
+- bootstrap_n: 10000
+- comparable_fraction: 0.9
+- unresolved_max: 0.10
+- equal_share_max: 0.5
+- min_valid_repeats: 2
+- min_comparable_pairs: 2
+- per_repeat_min_differing: 10
+- stability_range_flag: 0.20
+- minimum discordant cases for a split (k+ plus k-): 6
+- wide_margin_bad_ratio: 0.75
+- wide_margin_consistency: "no lower"
+
+A configuration outperforms by a wide margin only if its count of bad decisions (the sum over its valid
+cases of each case's failure share, that is the share of that case's calls with a known outcome that are
+rated worse or failed, equal to n_valid times (1 minus Q), FR-A-071) is at most 0.75 times that of the best
+non-Opus configuration on the same cases, and its all-repeats-agree share (FR-A-056) is no lower than that
+of that same best non-Opus configuration. Read by the later Opus deep-panel study of Track B; not computed
+in study 1.
+
+## Judge-call bound
+
+- judge_call_bound: 152 (4 times the sum over the 15 cases of C(m_c, 2); m_c is the option count of case
+  c: 5 cases with 2 options, 9 cases with 3 options and 1 case with 4 options, so the sum is 5 + 27 + 6 = 38)
+
+## Acceptable-loss margin
+
+None stated. The owner stated no acceptable-loss margin in chat before this freeze (FR-A-075).
----- .dev/decide-eval/studies/owner30-s4/freeze.json -----
diff --git a/.dev/decide-eval/studies/owner30-s4/freeze.json b/.dev/decide-eval/studies/owner30-s4/freeze.json
new file mode 100644
index 000000000..93693b7f4
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s4/freeze.json
@@ -0,0 +1,830 @@
+{
+  "schema": "decide-eval-freeze/2",
+  "study_id": "owner30-s4",
+  "frozen_at": "2026-12-20T20:15:09Z",
+  "items": [
+    {
+      "path_or_opaque_id": "arms.json#panel-small2",
+      "group": "arm:panel-small2",
+      "digest": "ed84736263cf7ef8c00a7288513cb0ccb2fe70e84657bfc3de85855714dfcb75",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/chair-prompt.md",
+      "group": "arm:panel-small2",
+      "digest": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/panel-small2.json",
+      "group": "arm:panel-small2",
+      "digest": "a36f0032e9ea0ff531c00968dbd7eee15703e8fd928e3ca891721d85eefe7d00",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:panel-small2",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/panel-small2.json",
+      "group": "arm:panel-small2",
+      "digest": "a9b53383472210220ceb7e7af7897e00bef984beeb1a24a9a522f6ddeda295b9",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:panel-small2",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#panel-small3",
+      "group": "arm:panel-small3",
+      "digest": "cd978de078bb32311b0d633ecb5294b54c3a8dc002a159c7e608decffbd07ab1",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/chair-prompt.md",
+      "group": "arm:panel-small3",
+      "digest": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/panel-small3.json",
+      "group": "arm:panel-small3",
+      "digest": "27649d36c4844690585c0307a90dd85c97818c6b40ed056fcd02b2364efe3e69",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:panel-small3",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/panel-small3.json",
+      "group": "arm:panel-small3",
+      "digest": "1c861fd01d1cc7b0e8525cf2a3bd450cf17c6d67ef834575b81ceefe3f33b89a",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:panel-small3",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#panel-wonsol",
+      "group": "arm:panel-wonsol",
+      "digest": "9be7191a4a23a9b43c496882c2134a11681f12d9785f1801e429eacc93ff1ad6",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/chair-prompt.md",
+      "group": "arm:panel-wonsol",
+      "digest": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/panel-wonsol.json",
+      "group": "arm:panel-wonsol",
+      "digest": "aec72708c99bd788eb09a63efa22b5e785213b90da9c216756fd0c349c2f029c",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:panel-wonsol",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/panel-wonsol.json",
+      "group": "arm:panel-wonsol",
+      "digest": "5535fc61717ce7636c3386c248c2885f93e65e6baf037322c95d5e7366f93d9b",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:panel-wonsol",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#v0-t1b",
+      "group": "arm:v0-t1b",
+      "digest": "b0e56bd12269ba820f1673c1104b11f7682a9294b9f00f5287cadc0aca039200",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/v0-t1b.json",
+      "group": "arm:v0-t1b",
+      "digest": "7caeed20e982075f6055680aebe696c7c6f0a37e69035fc9362d2917ee9e821f",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:v0-t1b",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/v0-t1b.json",
+      "group": "arm:v0-t1b",
+      "digest": "1401d862febde9b1fa193ba05d855a1390d38a4f42b2dcc58957d458eeb987cb",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:v0-t1b",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "arms.json#v0-t3",
+      "group": "arm:v0-t3",
+      "digest": "419f10a3ac0f0778d7824bba4e4b7af45cf58991e6a1488f3f4e27ee5c347484",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/templates/v0-t3.json",
+      "group": "arm:v0-t3",
+      "digest": "7f3d80aacc2d122de9f16837875dcafe6977b6a81b13bb9a9b5cb8d3822bf450",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/v0-prompt.md",
+      "group": "arm:v0-t3",
+      "digest": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "resolved/v0-t3.json",
+      "group": "arm:v0-t3",
+      "digest": "876a228f38200e7c5791ec02ed2ef412a3f37cabd4d7ad1ef3b1867dd1888e57",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#repeats",
+      "group": "arm:v0-t3",
+      "digest": "4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "case_order",
+      "group": "cases",
+      "digest": "0a863cb6d13ea10cf1bc343fca78267e4d7a9b56b9fa5bc5cf968912287df34e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c01.public.json",
+      "group": "cases",
+      "digest": "f087813524ac51fd076ef11e60a19c3995f5f840f03cc49f4f1515d4602fc9c7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c02.public.json",
+      "group": "cases",
+      "digest": "33d7e63b125f47672d4064a3d692411a0b890626f6f5356648d2102833d2b066",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c03.public.json",
+      "group": "cases",
+      "digest": "ae6541ac5b3e0c634ac0a953b58e812135ef234164eb7c524b23368b55dba83d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c04.public.json",
+      "group": "cases",
+      "digest": "9f46b03cd2b1556c5881f684fd51f96fecfd77d8253817113504740b82fdbad5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c05.public.json",
+      "group": "cases",
+      "digest": "242fc9247aa98e91167e05227665a112ca80182c82359be3eaa72468499cb957",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c06.public.json",
+      "group": "cases",
+      "digest": "5e2c4896afc3098e7bf5c0a55178f514ac1159c4fcfe01f038b16f19f406128b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c07.public.json",
+      "group": "cases",
+      "digest": "2be7f6737e02eee8ce72179f5508512ba861b94f5a89cf773de6f8657a054f53",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c08.public.json",
+      "group": "cases",
+      "digest": "43185dc129adce3e697ec877090a3323b18dfd4fc0042d02e12aa0a5a5db73f0",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c09.public.json",
+      "group": "cases",
+      "digest": "f108b001d142102ec5a9825a4b0890ca388a5e98ab969ff6a7982426ff1a5175",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c10.public.json",
+      "group": "cases",
+      "digest": "04dbf2d4389c54c58ad23cbd47c0f885d78d792b5ecccc60bbf20b85e19cd1d8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c11.public.json",
+      "group": "cases",
+      "digest": "7f7d600ab860b619699c1419c129d66fd368f10773946219af045ec76feed86a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c12.public.json",
+      "group": "cases",
+      "digest": "1a6064870fe169b78f127b733f12868569b52ef66f5c732f51e7cf4ccc421fa8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c13.public.json",
+      "group": "cases",
+      "digest": "9538171f07b62521ed209cd06298c890bec77bfd9edf45b08d284c557b1db74b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c14.public.json",
+      "group": "cases",
+      "digest": "5d6119e9ec91789cb770b068dbb16f1895e689fad5e342166389d916163ab817",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "cases/c15.public.json",
+      "group": "cases",
+      "digest": "0da3c60926dc3212f04a8e021417ad173f403266d406362499ecb61163d8b8f4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "counts",
+      "group": "cases",
+      "digest": "df58a313ab6b908ad878541d37addbc087eb420afff2a36f3ae70eb40901bb92",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c01.build.json",
+      "group": "cases",
+      "digest": "c1d5540a6d108933d81fdeeb4245fa3598fef63edd15990d93bd2b5e5dba2df4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c01.key.json",
+      "group": "cases",
+      "digest": "b70474430a9185a9ae5db52f22a85a869739d42a86dd90c5834d0e86437c3837",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c02.build.json",
+      "group": "cases",
+      "digest": "fdfead220424383ea4393d70ec6e6164aa38b740668c7fe4d1eaf8d908ff5eed",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c02.key.json",
+      "group": "cases",
+      "digest": "7833bcef499e7009a7655fa3df2c6fc6093f66401d0385c023a9580e99b0ef3c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c03.build.json",
+      "group": "cases",
+      "digest": "317cb1a51b29b4f7ebc9a191c3843cf4e2e18e4be1ebeb9ac69b3b3778005386",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c03.key.json",
+      "group": "cases",
+      "digest": "b846340002c46511de622dbc20f88579e88982c5f8734b814d629b0ea05664f2",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c04.build.json",
+      "group": "cases",
+      "digest": "a84f262f96bba32125eade563a3273ad4fe74a721e39785f4be6b54c6050e537",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c04.key.json",
+      "group": "cases",
+      "digest": "4a0960a5413b00d09a99ca24e28fd05cac4344aa0d879cbf1af83bd15235f95b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c05.build.json",
+      "group": "cases",
+      "digest": "5d4b9ab7a218d456297609424d3b21d45b173186183bb68578c6f4a240f5b8b0",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c05.key.json",
+      "group": "cases",
+      "digest": "f11c07da71788c6ef3b8f3a45dcb5d41caa754472c15024e15abae6c734c44c9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c06.build.json",
+      "group": "cases",
+      "digest": "52b6686998c39680bb2e1b7d5caf219677b99d7774ad6571068a437c6c864504",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c06.key.json",
+      "group": "cases",
+      "digest": "cc442b5e06416a3bfb50b75785fa43fab33274afb61712f9833dd77870909d04",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c07.build.json",
+      "group": "cases",
+      "digest": "4d9cebef775549deeba14ca944fff143fe0b2437b85000d1ada5b16b5fa58a89",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c07.key.json",
+      "group": "cases",
+      "digest": "c83f3d9e21f34705463571e76f034f259d38cf836f15d6fafe15f5837429032f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c08.build.json",
+      "group": "cases",
+      "digest": "d60cc6ec56bf0c828910a317abd1aedd28c7294786684c8f48b9746e120af9da",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c08.key.json",
+      "group": "cases",
+      "digest": "32a1de2c27c2d67d8ea87b914be10a44c8def64af1ecd3340dab9718c5d81988",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c09.build.json",
+      "group": "cases",
+      "digest": "0e8f41af4560ee5b2ce882ca68a711491c3de3080f2babaded55c7b04c8c4605",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c09.key.json",
+      "group": "cases",
+      "digest": "926c331ef4c7cf6d3b5d28ab2dae820822584a91780f5af1c83976c3ac1d3a6e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c10.build.json",
+      "group": "cases",
+      "digest": "0307026c5bbfa7b8cd861aa02de7dbacbefbf67886ecfefc1de85a8a9612cc94",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c10.key.json",
+      "group": "cases",
+      "digest": "f097a5a745eb0a4d040910d2f6ca31808941bf24b2e18a26f29bdd81fc591124",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c11.build.json",
+      "group": "cases",
+      "digest": "7aa327d73dd3bee8627bfede6dfae59629a6d720ff2452a8ac302a1415d3e1b8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c11.key.json",
+      "group": "cases",
+      "digest": "72e412712930e132adfcd6eb1d34519c3799d13ad88c5cbcfed268a854b1446e",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c12.build.json",
+      "group": "cases",
+      "digest": "567f89450362588347db6be64bb8ecb2f2dc3a8ebe71ace2f76e16a4ab980989",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c12.key.json",
+      "group": "cases",
+      "digest": "5f32e3ddf1302fe788896d1aac65d8e21a0da72b0dceb2dee1e6e8b83410a1b4",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c13.build.json",
+      "group": "cases",
+      "digest": "525649a0b90a4419b28f3a7c746c7fdd043cf6dbcee6ac9f688345b7c161a32b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c13.key.json",
+      "group": "cases",
+      "digest": "66685d6da58c3aadf13e52523ee4d90e94235aa57398cf419266cdf3df531121",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c14.build.json",
+      "group": "cases",
+      "digest": "ccbe316f8305811d0bb3d7baa02c992fb8bb489401fbcb46e5777f20d399574d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c14.key.json",
+      "group": "cases",
+      "digest": "0181d6b855fb6fc7fcacdf32b7921f3d52d16c868b9f019bad0e5f2734d284fe",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c15.build.json",
+      "group": "cases",
+      "digest": "602668a7d3f7103b716f67ceb397ab9aa8b320300c88d971a4deea567644d465",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "keys/c15.key.json",
+      "group": "cases",
+      "digest": "7ad98282eb6937f1a2d9f19dd3bb2e1c353a61cb0ebc3dc1e55d1af0a91db824",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "leak-audit.json",
+      "group": "cases",
+      "digest": "8cedbac91074cc1580b98a59756552dfe4a18f2f884b2677f4f625d964404129",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c01.json",
+      "group": "cases",
+      "digest": "a573288f392335d458ca384003d6b4a21ae59e3f6ff8798e9b88f8c5a946a63a",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c02.json",
+      "group": "cases",
+      "digest": "9eff39e13cdf5b3d1132d12e5e0f7b55a24ccab4c27816a0cc114310855cba08",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c03.json",
+      "group": "cases",
+      "digest": "a013a4b55e8a1f23202640346848ba06127c6b5751757210dd51f5547d929363",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c04.json",
+      "group": "cases",
+      "digest": "6738ffe3b04d0dbfc517d52774771c4c752c30a56ee75280f5d8a328f5a7d3a1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c05.json",
+      "group": "cases",
+      "digest": "b97ef56cae66438b1627b8ea5e32a9f4c5eb25d83c76d5f6a8611571cb4e8a6d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c06.json",
+      "group": "cases",
+      "digest": "68f25059c3adb383243bd674de4682011d1aaa54c90733841a66cd98233911c1",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c07.json",
+      "group": "cases",
+      "digest": "616181e176c9892334f01fefd0a87185b89d78782f0f896ce78bc2d2c6050cd8",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c08.json",
+      "group": "cases",
+      "digest": "684834f97a67980f16292c905e1a188f7e973c35db30a5c72108620333f4d495",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c09.json",
+      "group": "cases",
+      "digest": "2f2a21384180d8d623c6ab6467f384ff7372b993e3793990c274b5fbdb916e13",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c10.json",
+      "group": "cases",
+      "digest": "779df7ab15915951f66e0076e21b7ecc577dc3de26a33d411605f23307de0e9d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c11.json",
+      "group": "cases",
+      "digest": "04bb4fdcc23150a8a9c1d7775c161438d297a3604ffbfd3358dd572f05da6a40",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c12.json",
+      "group": "cases",
+      "digest": "c3db8b3b0a2a2f9b87c33de64bd6636f4c7c47c92f6ec27b6c1bd4eb3b5c517b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c13.json",
+      "group": "cases",
+      "digest": "50dd30491886389019246c1facf46969d4f81c36901620ceb3e8259a6943513f",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c14.json",
+      "group": "cases",
+      "digest": "d585a28cb1cd5d5a9352d5c9bb362b1e93789c48c10bc23712364cf16f7bcb9c",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "requests/c15.json",
+      "group": "cases",
+      "digest": "1874c97094b69354b73abdb230368f96b34d8969681c610d4cc08f26454e02ac",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#n",
+      "group": "cases",
+      "digest": "e629fa6598d732768f7c726b4b621285f9c3b85303900aa912017db7617d8bdb",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "frozen/frozen_entry.py",
+      "group": "scorers",
+      "digest": "6dfedecaf85a3046c108fffac6c726a2ae93e11ec1d8393d805d11606317f6db",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/contract.py",
+      "group": "scorers",
+      "digest": "76bb45982401b71d5cb37e4205389b746e3686fc451307bd8b5344c01ddd682a",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/__init__.py",
+      "group": "scorers",
+      "digest": "f59da74775a4606157e149f611cf494bd12208ff17e6fee8180da172e6f1d072",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/_proc.py",
+      "group": "scorers",
+      "digest": "bb602c25bb534777d6f7dc477c4b1e017059be3680a52b39f90545373235e0b3",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/calls.py",
+      "group": "scorers",
+      "digest": "9d0f21ba07ec04677a81b8e90cc60bb84c0d3fd74a19d641a160e52aac62af4f",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/cases.py",
+      "group": "scorers",
+      "digest": "0055842994d97b2647715b39e1448156194a59e848247e7bf1663b4e82f4d5fc",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/judge-prompt.md",
+      "group": "scorers",
+      "digest": "96063b40b9a1e9bd8bbf78554f48daf4bcab9a88fb4204e99e85a22935e3bfa0",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/leak-audit-prompt.md",
+      "group": "scorers",
+      "digest": "cdda885a0507bd7a266506e99f43087a860f5ed2596653dd4f51f60035078ece",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/limits-text-n15.md",
+      "group": "scorers",
+      "digest": "9817936c371ce30b43f6b4595b5551d4a46fd9ae87c145f35ae5d2a394658594",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/limits-text-n16.md",
+      "group": "scorers",
+      "digest": "2cdc903199a38f952a5b1d8ed8573b73ad95c9a5c7637722d74c135db5dafe46",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/data/limits-text.md",
+      "group": "scorers",
+      "digest": "b1afad7516d4a6c4e4335d59f44acc936e56b581054bda5aff2a0594d0ef4c7d",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/harvest.py",
+      "group": "scorers",
+      "digest": "f0c7cf9645e0a1d36fe3a76af9e9336762cee18dd3fe18040571f8534f04b359",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/judge.py",
+      "group": "scorers",
+      "digest": "5e0c10b292d2e14726b95d0e4ff64fc5df7d1701b1d86825b8ec2efe901bb541",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/leak.py",
+      "group": "scorers",
+      "digest": "64e47de35ef6c33b21a68c0c1badfce678bdf006d0791eeaa4c5467739862d05",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/score.py",
+      "group": "scorers",
+      "digest": "c498c7c24447830d01caa8f519878ffe81c96ff2a60916263863b525cd374ece",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "frozen/superclaude/cli/review/decide/eval/stats.py",
+      "group": "scorers",
+      "digest": "169ac0fd47dee251c34a4bf9be974d132923016208c4e83e13d19e476a0ceb8b",
+      "digest_kind": "sha256"
+    },
+    {
+      "path_or_opaque_id": "probes/p01.json",
+      "group": "scorers",
+      "digest": "8d8a150220e9ea043d9288fbc19bf1b4957e3b929e9719d635dafdad35f6110b",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p02.json",
+      "group": "scorers",
+      "digest": "f852058ad175523cb9ff10392b89773e84dae52258f64242d57fe8f13832aa48",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p03.json",
+      "group": "scorers",
+      "digest": "9c64e25a9a7f1ac3b744c126cbe74ae9836794aae27a22eda724f9fb18134078",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p04.json",
+      "group": "scorers",
+      "digest": "59495e0bb0600900257148972472f77f8dc6861d71cbc027356731fc54d546c9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p05.json",
+      "group": "scorers",
+      "digest": "4733a2d3617e936991c0a66c9a7aae0da5cb0db9f683fbe273dd7af0d7974113",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p06.json",
+      "group": "scorers",
+      "digest": "f45aea2b38426fb1c145e9214d247faffc991fefb22743fabd82674e04cf6c35",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p07.json",
+      "group": "scorers",
+      "digest": "0ac4f6ebca093c2f1d82e3d9a2debb2c50c4d247bb9748c56c7ac3e5f59468e9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p08.json",
+      "group": "scorers",
+      "digest": "f0904a1e64d76529aa42027f60f912f0bcbcd32f5924c118651e5a5f6a6f68ed",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p09.json",
+      "group": "scorers",
+      "digest": "af76ba38229faec098211affdd7c158335cee693e686e05b21db6d30731d93d9",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p10.json",
+      "group": "scorers",
+      "digest": "3868e62840b3f5b74543ed37a17acfeed2b0d6f644e3a845e4ccdd08bf9ab1f7",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p11.json",
+      "group": "scorers",
+      "digest": "2b8e3088619a8a2a7587098deb4c730f4fa7f72214b7fa370d6c94f12b9b074d",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p12.json",
+      "group": "scorers",
+      "digest": "16a7bc915c9f7ad58714b78951abd5293d9b11d0054e5c2223a734f7fb8540b5",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p13.json",
+      "group": "scorers",
+      "digest": "5c59ad3763bcee4a6d064ebd9cc2a9d9d2bb46be0b3d5bfc55707a95da29c294",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "probes/p14.json",
+      "group": "scorers",
+      "digest": "ad77ba57f10e179afd9e00032133b4fe74a8992fd659dff88f4c54df8c826d48",
+      "digest_kind": "hmac-sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#judges",
+      "group": "scorers",
+      "digest": "aca125c436826e1689de56236209dd72371195c77c51fb34d616e213566e6c26",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study.json#pilot",
+      "group": "scorers",
+      "digest": "fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa",
+      "digest_kind": "sha256-json"
+    },
+    {
+      "path_or_opaque_id": "study/analysis-plan.md",
+      "group": "scorers",
+      "digest": "0bb7d4bd3ca8967307a740134dcb5370adbed1a7ad7fbc65a78d0ff648605a26",
+      "digest_kind": "sha256"
+    }
+  ],
+  "group_hashes": {
+    "cases": "6aca08e0ccef4bc11f001acbd9495a72e5723fd1481074a229f6d0e347f11bb8",
+    "scorers": "813c9020fb73acfbbbac86c1c1997139f6c9269182f5e12bb0c64df34a519898"
+  },
+  "arm_hashes": {
+    "v0-t1b": "fd26b22c96955f52fc4b7e74820be44d24c695532582e8e831d113e1fb41d53c",
+    "v0-t3": "f0f43ce5ef6850d4d55dc2ec44b7ebed76f9537b12d9e067c6945a98f0f569ff",
+    "panel-wonsol": "05abe9e5f8afb270fa7230766e02b464ec4c5136d961c105696283e387e1902b",
+    "panel-small3": "1adbc475b8c4c6317799d51a3c5aa09d426a69d56d447451ae98698f82790052",
+    "panel-small2": "b5ca4cd31af0b3b587b9bc1d7c5d42805d6c7bcba114431cd0c2aac2d64c9435"
+  },
+  "counts": {
+    "E": 15,
+    "n": 15,
+    "exclusions": {
+      "DUP": 145,
+      "E1": 134,
+      "E10": 6,
+      "E13": 85,
+      "E2": 85,
+      "E3": 157,
+      "E5": 5,
+      "E9": 13
+    }
+  },
+  "environment": {
+    "uv_lock": "fe547f9b275e0cf0b663c8d92b3739f79a642968affc7d686f855b31574e0a6b",
+    "claude_code_version": "2.1.353 (Claude Code)",
+    "superclaude_version": "6.4.1",
+    "git_head": "77a2948d5164e21784f8765620ccdfd8b26e6f4f",
+    "primitives": {
+      "v0_prompt_package": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "v0_prompt_project": "c30937507251b603c72ef174d92ae575c45548f2a1b1a34f32981a7a054bb748",
+      "v0_prompt_home": null,
+      "skill_home": null,
+      "command_home": null
+    },
+    "proxy_copy": "ae68a9226009bdb5d586dd459b1a313d44bdd6e5d0f358062679a2f77b2996f4",
+    "proxy_slots": 3,
+    "launchers": {
+      "runner.py": "95597e2ba8bb4cc36f4ad986fef741e0b7dfb12bc39b5255a57256dd6307a4d7",
+      "evidence.py": "6fefc2cddc780c321761a9a09f5e4d4955e0083a383d9ef145d1fc2694d8d689",
+      "process.py": "3abd40b8909cd3b6a06b7f4fd75b38b0af5dddf70b77663b25dd97ed4b0f5b84",
+      "runner_env.py": "7cbc91cd21d5ed2260ca0da818842e345b84260f1dd06e536513a98e1c51fc01",
+      "runner_supervisor.py": "8642fca387b0b45eb7fdfc93d283ef84fb8dfaafabd2d1af88d119f4dbb56142",
+      "runner_judge.py": "2791a7717b7f482ab3c18f3a1184630fd31716ebb7b499a145a9d7652b59727f"
+    }
+  },
+  "root": "e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22"
+}

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
