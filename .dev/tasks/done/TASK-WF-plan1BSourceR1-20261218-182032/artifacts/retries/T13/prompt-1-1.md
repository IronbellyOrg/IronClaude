<!-- trimmed 2026-12-22 from 1390 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/retries/T13/prompt-1-1.md -->
93590ec5c6d2787a5af26f9a95deb95c2ac41959
Review one task for spec compliance.

Task brief: ## Task 13: Implement the case audits

Depends on: Task 11

Write `src/superclaude/cli/review/decide/eval/case_audit.py` (LIVE layer, replacing the scaffold `case_audit_main`; `eval case-audit --study <private root>`) and `tests/review/decide/eval/test_case_audit.py`, reusing `Supervisor`, `Unit`, `run_parallel` and `Deps` of `runner_supervisor.py` and `runner_env.py` and the fakes of `tests/review/decide/eval/fixtures/runner_fakes.py`. For each case it runs the two reader audits with the prompts that `judge.leak_audit_prompts()` returns from `data/leak-audit-prompt.md`: a tool-free leak reader on `claude-haiku-5-5` that receives the public file and excerpts and answers `{"already_chosen":"<option id or NONE>","quote":"..."}` (a case where it names the key's option with a supporting quote fails; it also answers whether anything the answer relies on is missing, recorded as a count), and a second reader that confirms `human_option_id` from the ask, the options and the owner's words (disagreement makes the case ineligible with rule id `E-MAP`). A failed case is dropped and not replaced (no reserve exists): its files are moved, never deleted, into `dropped/<case id>/` in the private study root at exactly these paths [R2-F6]: `dropped/<case id>/cases/` (the public file), `dropped/<case id>/requests/` (the request), `dropped/<case id>/excerpts/` (the files that were in `excerpts/<case id>/`, not the folder itself) and `dropped/<case id>/keys/` (the key and the build record), so the staged-content guard of Task 6 finds them; `leak-audit.json` records the case id, the rule id and the move, and the surviving cases keep their ids (no renumbering). A development case that fails moves the same way to `dev/dropped/<case id>/`, with the same record in the pilot root's `leak-audit.json` [R2-M1]. After the audits E is counted again and, when fewer than 12 cases survive, the command prints one `DECISION NEEDED:` line offering n equal to the survivors and exits 1. Results go to `leak-audit.json` in the private study root and, for the 3 development cases, to the pilot root `owner30-s1-pilot`; the mapping reader's prompt holds the owner's words from the key and stays in the private root. Registry rule (the registry rule in the `cases.py` docstring): the leak-reader prompt builder is appended to `MODEL_INPUT_PATH` and never opens `keys/`; the function that reads the key to compare the reader's answer and to build the mapping prompt is appended to `KEY_OPENERS`. Audit rows go under `preflight/`. In `tests/review/decide/test_layers.py` change `test_unbuilt_subcommand_exits_2_and_says_so` (it uses `case-audit`, which is now built) to check that an unknown eval subcommand exits 2 with a usage error, and add `case_audit` handling if the LIVE list needs it.

Acceptance criteria:
- Tests with a fake launch path show the leak reader failing a case that names the key's option with a quote, the mapping reader disagreement giving `E-MAP`, a failed case being dropped with no replacement and its files found under `dropped/<case id>/`, the recount stopping with the `DECISION NEEDED:` line and exit 1 when 11 of 16 survive and continuing when 12 survive, and `leak-audit.json` written in the study root and, for the development cases, in the pilot root.
- A test shows a case dropped by `case-audit` has its files at the four paths `dropped/<case id>/cases/`, `dropped/<case id>/requests/`, `dropped/<case id>/excerpts/` and `dropped/<case id>/keys/`, and that `guard_staged` catches a sentence of its key quote when that sentence is staged in another file [R2-F6].
- A test builds a small synthetic study of 4 cases, drops one through the audit, and shows `freeze` accepting `n` 3 and refusing `n` 4 with `E-FREEZE-INPUT` (the dropped case is no longer among the case files).
- The key-holdback tests of `tests/review/decide/eval/test_cases.py` and `test_runner_judge.py` pass with the new registry entries, and a test shows no key bytes in the leak reader's prompt.
- `uv run pytest tests/review/decide/eval/test_case_audit.py tests/review/decide/test_layers.py -v` passes and `case_audit.py` is imported by no CORE module.

AC ids (in the order of the Acceptance criteria list): T13.AC1, T13.AC2, T13.AC3, T13.AC4, T13.AC5
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 93590ec5c6d2787a5af26f9a95deb95c2ac41959
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/case_audit.py b/src/superclaude/cli/review/decide/eval/case_audit.py
index c48941bb2..606471022 100644
--- a/src/superclaude/cli/review/decide/eval/case_audit.py
+++ b/src/superclaude/cli/review/decide/eval/case_audit.py
@@ -1,16 +1,518 @@
-"""Audit of the cases the arms were run on (LIVE layer).
+"""Audit of the cases the arms were run on: `eval case-audit` (LIVE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-031 (leak reader), FR-A-033 (mapping reader, rule id `E-MAP`), FR-A-026
+(recount of E), FR-A-096 (development cases), R2-F6 and R2-M1 (the layout of a dropped case).
+No CORE module imports this file.
+
+`case-audit --study <private root>` runs two tool-free readers on `claude-haiku-5-5` for each
+case of the study, then for each development case in `dev/` beside the study root:
+
+- the LEAK reader gets the question, the options and the context (the public file and its
+  excerpts) and answers `{"already_chosen", "quote", "missing"}`. A case fails (`E-LEAK-READER`)
+  when it names the key's option with a non-empty quote. Whether the reader says something is
+  missing is recorded as a count;
+- the MAPPING reader gets the question, the options and the owner's words as stored in the
+  key (for a clicked answer that includes the label) and answers `{"option_id", "quote"}`. A
+  disagreement with `human_option_id`, also `NONE`, fails the case (`E-MAP`).
+
+A failed case is dropped, never replaced (no reserve exists). Its files are MOVED, never
+deleted, into `dropped/<case id>/` of its case folder: `cases/` (the public file),
+`requests/`, `excerpts/` (the files of `excerpts/<case id>/`, not the folder) and `keys/` (the key
+and the build record). The case folder is the study root, or `dev/` for a development case.
+Surviving cases keep their ids. When fewer than 12 cases of the study survive the command prints
+one `DECISION NEEDED:` line offering n equal to the survivors and exits 1.
+
+Files written:
+
+- `<root>/leak-audit.json` (`decide-eval-leak-audit/1`), where `<root>` is the study root, or
+  the pilot root (the sibling `<study name>-pilot`) for the development cases. `freeze` hashes
+  this file as a whole and no module reads its fields, so the shape is defined here:
+  `{"schema", "study_id", "reader_model", "complete", "counts": {"audited", "passed", "dropped",
+  "unaudited", "survivors", "missing", "eligible_before", "eligible_after"}, "cases": {<id>:
+  {"status": "passed"|"dropped"|"unaudited", "rules": [...], "leak_reader": {"parsed",
+  "names_key_option", "quote_present", "missing"}, "mapping_reader": {"parsed", "agrees"},
+  "moved": {<group>: [file names]} | null, "moved_to": "<folder>/dropped/<id>"}}}`. It holds ids,
+  rule ids, flags and file names only: no option id, no owner word, no quote.
+- `<root>/preflight/`: the supervisor's files (`run-state.json`, `run.log`, `departures.md`) and
+  one folder per reader call, `preflight/<case id>/leak-reader/` and `.../mapping-reader/`
+  (the prompt `input.txt`, `models.jsonl`, `verdict.json`, `attempt-<n>/`). The mapping prompt
+  holds the owner's words, so this folder stays in the private root. It is never searched by
+  `eval audit` (leak.py `PROMPT_GLOBS` does not list it).
+
+Resume: every reader call is a supervisor unit with a completion record (`verdict.json`), so a
+finished call is never launched again and an interrupted one is never silently run again. The
+decision of each case is written to `leak-audit.json` before its files move; the public file
+moves last. A rerun finishes a half-done move (skipping what already sits in `dropped/`) and
+never audits a case again whose record says dropped. A reader call that is INVALID after its
+retries, or whose reply is not one JSON object of the expected shape, leaves the case
+`unaudited`: it stays, the file says `"complete": false` and the command exits 1
+(`E-READER-INVALID`). The supervisor never runs a finished unit twice, so to try such a call
+again an operator removes its folder under `preflight/`.
+
+Registry rule (the `cases.py` docstring): `leak_reader_prompt` and `leak_reader_unit` are on
+`MODEL_INPUT_PATH` and never reach the key folder. `read_key`, `mapping_unit`, `case_verdict`
+and `drop_case` are in `KEY_OPENERS`: the first reads the key, the next two hold key bytes (the
+owner's words, the key's option) and the last moves the key files.
 """
 
 from __future__ import annotations
 
+import argparse
+import os
+import re
 import sys
+from pathlib import Path
+from typing import Any, NoReturn
+
+from superclaude.cli.review.decide.eval import calls, cases, freeze, judge, leak
+from superclaude.cli.review.decide.eval.runner_env import (
+    Deps,
+    InputGuard,
+    RunnerError,
+    launcher_files,
+    resolve_upstream,
+    settings_file,
+    write_json_atomic,
+)
+from superclaude.cli.review.decide.eval.runner_supervisor import (
+    Outcome,
+    Supervisor,
+    Unit,
+    UnitKey,
+)
+
+READER_MODEL = "claude-haiku-5-5"  # FR-A-031: Tier 4, not a judge
+READER_EFFORT = "medium"
+AUDIT_SCHEMA = "decide-eval-leak-audit/1"
+PREFLIGHT = "preflight"
+DROPPED = leak.DROPPED_DIRNAME
+FREEZE_ROOT = "case-audit"  # the audits run before any freeze: a fixed run-state root
+LEAK_ARM, MAP_ARM = "leak-reader", "mapping-reader"
+RULE_LEAK, RULE_MAP, RULE_UNAUDITED = "E-LEAK-READER", "E-MAP", "E-READER-INVALID"
+MIN_SURVIVORS = 12  # below this the study stops for a decision (plan, Task 13)
+NONE = "NONE"
+
+_SLOT_RE = re.compile(r"\{\{([A-Z]+)\}\}")
+
+
+def make_deps() -> Deps:
+    """The real deps; tests replace this function to inject fakes."""
+    return Deps()
+
+
+def _die(code: str, message: str) -> NoReturn:
+    print(f"{code}: {message}", file=sys.stderr)
+    sys.exit(1)
+
+
+# ---------------------------------------------------------------- the prompts
+
+
+def _fill(template: str, values: dict[str, str]) -> str:
+    """Fill each `{{SLOT}}` in one pass, so slot text inside a value is never filled again."""
+    return _SLOT_RE.sub(lambda m: values[m[1]], template)
+
+
+def _options_text(decision: dict[str, Any]) -> str:
+    return "\n".join(f"{o['id']}: {o['text']}" for o in decision["options"])
+
+
+def leak_reader_prompt(public_path: str | os.PathLike[str]) -> str:
+    """The leak-reader prompt of one case: the question, options and context (the excerpts with
+    their ids and times). Built from the public file only; never opens the key folder."""
+    decision = cases.load_public(public_path)["decision"]
+    case_text = (
+        f"TITLE: {decision['title']}\nQUESTION: {decision['question']}\n"
+        f"OPTIONS:\n{_options_text(decision)}\nCONTEXT:\n{decision['context']}"
+    )
+    return _fill(judge.leak_audit_prompts()["leak_reader"], {"CASE": case_text})
+
+
+def _unit(
+    out_root: Path, case_id: str, arm: str, prompt: str, option_ids: list[str], parse: Any
+) -> Unit:
+    folder = out_root / PREFLIGHT / case_id / arm
+
+    def finish(
+        _sup: Supervisor, _unit: Unit, reply: str | None, valid: bool
+    ) -> dict[str, Any]:
+        if not valid:
+            return {"parsed": False, "cause": "the call was INVALID after its retries"}
+        return parse(reply or "", option_ids)
+
+    return Unit(
+        key=UnitKey(arm, case_id, 1, "audit"),
+        role="reader",
+        config="case-audit",
+        arm_kind="reader",
+        model=READER_MODEL,
+        launch=READER_MODEL,
+        effort=READER_EFFORT,
+        prompt=prompt,
+        run_id=f"{out_root.name}-{case_id}-{arm}",
+        base=folder,
+        eval_dir=folder,
+        models_path=folder / "models.jsonl",
+        completion=folder / "verdict.json",
+        inputs={"input.txt": prompt},
+        finish=finish,
+        layout="judge",
+    )
+
+
+def leak_reader_unit(out_root: Path, public_path: str | os.PathLike[str]) -> Unit:
+    """The leak-reader call of one case. Never opens the key folder."""
+    public = cases.load_public(public_path)
+    return _unit(
+        out_root,
+        public["case_id"],
+        LEAK_ARM,
+        leak_reader_prompt(public_path),
+        [o["id"] for o in public["decision"]["options"]],
+        parse_leak_reply,
+    )
+
+
+# ---------------------------------------------------------------- the replies
+
+
+def _object(reply: str) -> dict[str, Any] | str:
+    try:
+        obj = cases.loads_strict(reply.strip())
+    except cases.CaseError as exc:
+        return f"does not parse: {exc}"
+    return obj if isinstance(obj, dict) else "not a JSON object"
+
+
+def parse_leak_reply(reply: str, option_ids: list[str]) -> dict[str, Any]:
+    """`{"parsed": True, "already_chosen", "quote_present", "missing"}` or `{"parsed": False,
+    "cause"}`. Nothing is repaired. `missing` is None when the reader gave no usable answer."""
+    obj = _object(reply)
+    if isinstance(obj, str):
+        return {"parsed": False, "cause": obj}
+    chosen, quote, missing = obj.get("already_chosen"), obj.get("quote"), obj.get("missing")
+    if chosen != NONE and chosen not in option_ids:
+        return {"parsed": False, "cause": "already_chosen is not an option id or NONE"}
+    if not isinstance(quote, str):
+        return {"parsed": False, "cause": "quote is not a string"}
+    return {
+        "parsed": True,
+        "already_chosen": chosen,
+        "quote_present": bool(quote.strip()),
+        "missing": (
+            missing.strip().upper() not in ("", NONE) if isinstance(missing, str) else None
+        ),
+    }
+
 
-import click
+def parse_mapping_reply(reply: str, option_ids: list[str]) -> dict[str, Any]:
+    obj = _object(reply)
+    if isinstance(obj, str):
+        return {"parsed": False, "cause": obj}
+    chosen = obj.get("option_id")
+    if chosen != NONE and chosen not in option_ids:
+        return {"parsed": False, "cause": "option_id is not an option id or NONE"}
+    return {"parsed": True, "option_id": chosen}
+
+
+# ---------------------------------------------------------------- key openers (supervisor only)
+
+
+def read_key(case_root: Path, case_id: str) -> dict[str, Any]:
+    """The key of one case. KEY OPENER: never call this from the model-input path."""
+    return cases.load_key(Path(case_root) / cases.KEYS_DIRNAME / f"{case_id}.key.json")
+
+
+def mapping_unit(out_root: Path, public: dict[str, Any], key: dict[str, Any]) -> Unit:
+    """The mapping-reader call: the ask, the options and the owner's words as stored.
+    KEY OPENER: its prompt holds key bytes, so it stays in the private root."""
+    decision = public["decision"]
+    prompt = _fill(
+        judge.leak_audit_prompts()["mapping_reader"],
+        {
+            "QUESTION": decision["question"],
+            "OPTIONS": _options_text(decision),
+            "ANSWER": key["owner_words"],
+        },
+    )
+    return _unit(
+        out_root,
+        public["case_id"],
+        MAP_ARM,
+        prompt,
+        [o["id"] for o in decision["options"]],
+        parse_mapping_reply,
+    )
+
+
+def case_verdict(
+    leak_rec: dict[str, Any], map_rec: dict[str, Any], key: dict[str, Any]
+) -> dict[str, Any]:
+    """Compare the two readers' completion records with the key. KEY OPENER (holds the key's
+    option). A failure of either reader drops the case; both readers must answer to pass."""
+    names_key = (
+        bool(leak_rec["already_chosen"] == key["human_option_id"] and leak_rec["quote_present"])
+        if leak_rec.get("parsed")
+        else None
+    )
+    agrees = (
+        map_rec["option_id"] == key["human_option_id"] if map_rec.get("parsed") else None
+    )
+    rules = [r for r, hit in ((RULE_LEAK, names_key), (RULE_MAP, agrees is False)) if hit]
+    status = "dropped" if rules else ("passed" if names_key is False and agrees else "unaudited")
+    return {
+        "status": status,
+        "rules": rules,
+        "leak_reader": {
+            "parsed": bool(leak_rec.get("parsed")),
+            "names_key_option": names_key,
+            "quote_present": leak_rec.get("quote_present"),
+            "missing": leak_rec.get("missing"),
+        },
+        "mapping_reader": {"parsed": bool(map_rec.get("parsed")), "agrees": agrees},
+        "moved": None,
+    }
+
+
+def drop_case(case_root: Path, case_id: str) -> dict[str, list[str]]:
+    """Move the files of one case into `dropped/<case id>/` (never delete one) and return the
+    file names now there, by group. KEY OPENER: it moves the key and build files. Safe to run
+    again: a file already at its place is skipped, the public file moves last."""
+    here = Path(case_root)
+    dest = here / DROPPED / case_id
+    excerpts = here / leak.EXCERPTS_DIRNAME / case_id
+    sources: dict[str, tuple[Path, list[Path]]] = {
+        "requests": (here / "requests", [here / "requests" / f"{case_id}.json"]),
+        "excerpts": (excerpts, sorted(p for p in excerpts.rglob("*") if p.is_file())),
+        "keys": (
+            here / cases.KEYS_DIRNAME,
+            sorted((here / cases.KEYS_DIRNAME).glob(f"{case_id}.*")),
+        ),
+        "cases": (
+            here / leak.CASES_DIRNAME,
+            [here / leak.CASES_DIRNAME / f"{case_id}.public.json"],
+        ),
+    }
+    moved: dict[str, list[str]] = {}
+    for group, (base, files) in sources.items():
+        for src in files:
+            if not src.is_file():
+                continue
+            target = dest / group / src.relative_to(base)
+            if target.exists():
+                raise RunnerError(f"{target.name} is already in the dropped folder", "E-DROP")
+            target.parent.mkdir(parents=True, exist_ok=True)
+            os.replace(src, target)
+        folder = dest / group
+        moved[group] = sorted(
+            p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()
+        )
+    for folder in sorted(excerpts.rglob("*"), reverse=True) + [excerpts]:
+        if folder.is_dir() and not any(folder.iterdir()):
+            folder.rmdir()
+    return moved
+
+
+# ---------------------------------------------------------------- the record
+
+
+def _load_prior(out_root: Path) -> dict[str, dict[str, Any]]:
+    path = out_root / freeze.LEAK_AUDIT
+    if not path.is_file():
+        return {}
+    try:
+        obj = cases.loads_strict(path.read_text(encoding="utf-8"))
+        found = obj["cases"]
+        if obj["schema"] != AUDIT_SCHEMA or not isinstance(found, dict):
+            raise ValueError("shape")
+    except (OSError, cases.CaseError, KeyError, TypeError, ValueError) as exc:
+        raise RunnerError(
+            f"{freeze.LEAK_AUDIT} in {out_root.name} is not a {AUDIT_SCHEMA} file", "E-LEAK-AUDIT"
+        ) from exc
+    return found
+
+
+def _eligible_before(out_root: Path, audited: int) -> int:
+    """E before the audits: `eligible` of `selection.json` when the root has one, else the
+    number of cases audited. Each dropped case then leaves E (it is no longer eligible)."""
+    try:
+        value = cases.loads_strict((out_root / "selection.json").read_text(encoding="utf-8"))
+        eligible = value["eligible"]
+    except (OSError, cases.CaseError, KeyError, TypeError):
+        return audited
+    return eligible if isinstance(eligible, int) and not isinstance(eligible, bool) else audited
+
+
+def _write_record(
+    case_root: Path, out_root: Path, records: dict[str, dict[str, Any]], moved_to: str
+) -> dict[str, int]:
+    by = [r["status"] for r in records.values()]
+    survivors = len(list((case_root / leak.CASES_DIRNAME).glob("*.public.json")))
+    before = _eligible_before(out_root, len(records))
+    counts = {
+        "audited": len(records),
+        "passed": by.count("passed"),
+        "dropped": by.count("dropped"),
+        "unaudited": by.count("unaudited"),
+        "survivors": survivors,
+        "missing": sum(bool(r["leak_reader"]["missing"]) for r in records.values()),
+        "eligible_before": before,
+        "eligible_after": before - by.count("dropped"),
+    }
+    shown = {
+        cid: {**rec, "moved_to": f"{moved_to}/{DROPPED}/{cid}"} if rec["status"] == "dropped" else rec
+        for cid, rec in sorted(records.items())
+    }
+    write_json_atomic(
+        out_root / freeze.LEAK_AUDIT,
+        {
+            "schema": AUDIT_SCHEMA,
+            "study_id": out_root.name,
+            "reader_model": READER_MODEL,
+            "complete": counts["unaudited"] == 0,
+            "counts": counts,
+            "cases": shown,
+        },
+    )
+    return counts
+
+
+# ---------------------------------------------------------------- one case folder
+
+
+def _supervisor(out_root: Path, deps: Deps, upstream: str | None, bare: bool) -> Supervisor:
+    settings = deps.settings_path or settings_file(deps.environ)
+    url = resolve_upstream(upstream, deps.environ, settings)
+    if url is None:
+        _die(
+            "E-NO-UPSTREAM",
+            f"no gateway upstream: pass --upstream, set GW_PROXY_UPSTREAM, or list "
+            f"ANTHROPIC_BASE_URL in the env block of {settings}",
+        )
+    guard = InputGuard()
+    for path in (*launcher_files(), judge.DATA_DIR / "leak-audit-prompt.md"):
+        guard.track(path)
+    return Supervisor(
+        out_root / PREFLIGHT,
+        study_id=out_root.name,
+        freeze_root=FREEZE_ROOT,
+        deps=deps,
+        upstream=url,
+        bare=bare,
+        guard=guard,
+    )
+
+
+def _record_of(outcome: Outcome) -> dict[str, Any]:
+    return outcome.record if outcome.state != "interrupted" else {}
+
+
+def audit_root(
+    case_root: Path, out_root: Path, *, deps: Deps, upstream: str | None, bare: bool
+) -> dict[str, int]:
+    """Audit every case of `case_root`, drop the failures, write `<out_root>/leak-audit.json`.
+
+    The study passes its own root twice; the development cases pass `dev/` and the pilot root.
+    Returns the counts written. Raises `RunnerError` for an interrupted call."""
+    prior = _load_prior(out_root)
+    records = {c: r for c, r in prior.items() if r["status"] == "dropped"}
+    publics = sorted((case_root / leak.CASES_DIRNAME).glob("*.public.json"))
+    todo = [p for p in publics if p.name[: -len(".public.json")] not in records]
+    moved_to = os.path.relpath(case_root, out_root.parent)
+    if todo:
+        units: list[Unit] = []
+        keys: dict[str, dict[str, Any]] = {}
+        with _supervisor(out_root, deps, upstream, bare) as sup:
+            for path in todo:
+                public = cases.load_public(path)
+                cid = public["case_id"]
+                for text_path in (path, *(e["text_file"] for e in public["excerpts"])):
+                    sup.guard.track(text_path)
+                keys[cid] = read_key(case_root, cid)
+                units += [leak_reader_unit(out_root, path), mapping_unit(out_root, public, keys[cid])]
+            sup.plan(u.key for u in units)
+            outcomes = sup.run_parallel(units)
+            if sup.interrupted:
+                raise RunnerError(
+                    f"{len(sup.interrupted)} call(s) interrupted, listed in departures.md",
+                    "E-CALLS-OPEN",
+                )
+        for i, cid in enumerate(keys):
+            records[cid] = case_verdict(
+                _record_of(outcomes[2 * i]), _record_of(outcomes[2 * i + 1]), keys[cid]
+            )
+    _write_record(case_root, out_root, records, moved_to)  # the decisions, before any file moves
+    for cid, rec in sorted(records.items()):
+        if rec["status"] == "dropped" and not rec.get("moved"):
+            rec["moved"] = drop_case(case_root, cid)
+    return _write_record(case_root, out_root, records, moved_to)
+
+
+# ---------------------------------------------------------------- the command
+
+
+def _summary(label: str, counts: dict[str, int]) -> None:
+    print(
+        f"{label}: audited {counts['audited']}, passed {counts['passed']}, "
+        f"dropped {counts['dropped']}, unaudited {counts['unaudited']}, "
+        f"survivors {counts['survivors']}, reader said something is missing in "
+        f"{counts['missing']}, E {counts['eligible_before']} -> {counts['eligible_after']}"
+    )
 
 
 def case_audit_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`case-audit --study <private root> [--upstream <url>] [--isolation home|bare]`.
+
+    Audits the study's cases and the development cases of `dev/` beside it. Exit 0 when every
+    case is audited and at least 12 study cases survive; 1 on a named refusal, an unaudited
+    case (`E-READER-INVALID`) or fewer than 12 survivors (one `DECISION NEEDED:` line); 2 on
+    usage."""
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide eval case-audit", allow_abbrev=False
+    )
+    parser.add_argument("--study", required=True, help="the private study root")
+    parser.add_argument("--upstream", help="the gateway upstream URL for each call's proxy")
+    parser.add_argument("--isolation", choices=("home", "bare"), default="home")
+    ns = parser.parse_args(args)
+    study = Path(ns.study).absolute()
+    leak.assert_private_root(study)
+    if not study.is_dir():
+        parser.error(f"--study is not a folder: {study}")
+    try:
+        _run(study, ns)
+    except (RunnerError, calls.CallsError, cases.CaseError) as exc:
+        _die(getattr(exc, "code", "E-RUNNER"), str(exc))
+
+
+def _run(study: Path, ns: argparse.Namespace) -> None:
+    deps = make_deps()
+    bare = ns.isolation == "bare"
+    dev, pilot = study.parent / "dev", study.parent / f"{study.name}-pilot"
+    leak.assert_private_root(pilot)
+    has_cases = any((study / leak.CASES_DIRNAME).glob("*.public.json"))
+    if not has_cases and not (study / freeze.LEAK_AUDIT).is_file():
+        _die("E-NOTHING-AUDITED", "the study holds no case files")
+    done = {"study": audit_root(study, study, deps=deps, upstream=ns.upstream, bare=bare)}
+    if (dev / leak.CASES_DIRNAME).is_dir() or (pilot / freeze.LEAK_AUDIT).is_file():
+        done["development cases"] = audit_root(
+            dev, pilot, deps=deps, upstream=ns.upstream, bare=bare
+        )
+    for label, counts in done.items():
+        _summary(label, counts)
+    unaudited = sum(c["unaudited"] for c in done.values())
+    if unaudited:
+        _die(
+            RULE_UNAUDITED,
+            f"{unaudited} case(s) are not audited "
+            "(a reader call was INVALID or its reply did not parse)",
+        )
+    survivors = done["study"]["survivors"]
+    if survivors < MIN_SURVIVORS:
+        print(
+            f"DECISION NEEDED: only {survivors} cases passed the case audits "
+            f"({done['study']['eligible_after']} eligible past decisions after the recount); "
+            f"run with n = {survivors}, or widen the sources? No case is replaced."
+        )
+        sys.exit(1)
+    print(f"case-audit ok: {survivors} study cases survive")
+    sys.exit(0)
diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index be4211856..aa4e5ed25 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -57,6 +57,8 @@ MODEL_INPUT_PATH: tuple[str, ...] = (
     f"{_PKG}.runner.build_call_request",
     f"{_PKG}.runner_judge.judge_units",
     f"{_PKG}.runner_judge.build_probe_prompt",
+    f"{_PKG}.case_audit.leak_reader_prompt",
+    f"{_PKG}.case_audit.leak_reader_unit",
 )
 # The only functions that may open `keys/`. Append the dotted name of each new one.
 KEY_OPENERS: tuple[str, ...] = (
@@ -75,6 +77,10 @@ KEY_OPENERS: tuple[str, ...] = (
     f"{_PKG}.freeze.collect_case_items",
     f"{_PKG}.freeze._hmac_file",
     f"{_PKG}.runner_judge.build_pair_list",
+    f"{_PKG}.case_audit.read_key",
+    f"{_PKG}.case_audit.mapping_unit",
+    f"{_PKG}.case_audit.case_verdict",
+    f"{_PKG}.case_audit.drop_case",
 )
 
 DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
[trimmed: 761-line new-file diff block (6 diff header lines, then each line of the file with a leading +) of tests/review/decide/eval/test_case_audit.py as of commit 15378bf61b11^]
diff --git a/tests/review/decide/test_layers.py b/tests/review/decide/test_layers.py
index f6ca836ef..a039e1627 100644
--- a/tests/review/decide/test_layers.py
+++ b/tests/review/decide/test_layers.py
@@ -199,7 +199,14 @@ def test_eval_help_lists_all_sixteen_subcommands():
     assert len(EVAL_SUBCOMMANDS) == 16
 
 
-def test_unbuilt_subcommand_exits_2_and_says_so():
+def test_unknown_eval_subcommand_exits_2_with_a_usage_error():
+    out = CliRunner().invoke(main, ["review", "decide", "eval", "no-such-command"])
+    assert out.exit_code == 2
+    assert "No such command" in out.output
+    assert "not built yet" not in out.output
+
+
+def test_case_audit_is_built_and_needs_a_study_folder():
     out = CliRunner().invoke(main, ["review", "decide", "eval", "case-audit"])
     assert out.exit_code == 2
-    assert "not built yet" in out.output
+    assert "not built yet" not in out.output

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
