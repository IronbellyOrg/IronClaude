| Status | Result |
|---|---|
| DONE | Re-read every citation in the draft against the live files. 43 distinct citations, 2 dropped. |
| NEXT | Lead decides how to reword the two dropped items and the uncited claims below. |

**Totals:** citations_total 43, citations_revalidated 43, citations_dropped 2 (41 survive). Counting is by distinct location. Repeats of the same location (for example `t1-unfixed-fail.log:196` and `runner.py:743-744`) are counted once. Suggested status is partial.

**DROP**

1. `artifacts/t6-g03-dryrun.log:1-2` (T6 row): this is a line-mismatch against the claim. Line 1 is the command and line 2 is the `command -v superclaude` path, which is the provenance header the plan asks for. The preview output the claim needs is at lines 10-12 (`Tier 2 ensemble route (preview only...`, `depth=standard transport=openai_compat reviewers=3 fallback=on (ladder`, `dry-run exit=0`). The `ls -A` listing is at 13-15. If you cite `:10-15` instead, the claim holds.
2. `verify-logs/step5-ruff.out:1` (Verification run): the file holds one line, `All checks passed!`. It shows neither "exit 0" nor "the three code files". No other artifact names the ruff file set. The same unsupported wording is in `t1-card.md:26`. It would hold if reworded to "ruff printed `All checks passed!`".

**OK (re-read, claim matches)**

- **Test module** `test_preview_matches_process.py`:
  - `:58` is FakePopen.
  - `:76` is `self.returncode = 0`.
  - `:118-120` are the three guards.
  - `:220` is `test_preview_equals_real_process_input`. For Recommendation 2, the scorer launch-count assertion is at `:255` inside that function. That is a note, not a drop.
  - `:295` is the legacy-route test.
  - `:10-13` is the docstring naming issue 565.
- **`runner.py`:**
  - `:77` is `_TIER2_DEPTHS`.
  - `:595-605` is `_uses_ensemble_route`.
  - `:632-634` is in `_audit_once`; the predicate is called at `:634`.
  - `:520-591` is `_preview_text`.
  - `:533-534` is the legacy return.
  - `:557` and `:579` are the `build_adversarial_prompt` and `build_worker_prompt` calls, and both names are imported at `:36-41`.
  - `:743-744` is `print(self._preview_text())`.
- **`test_promote_plumbing.py`:** `:11` is the single `patch` import. `:50-55`, `:86-90` and `:102-107` are the three wrapped invokes, each followed by `mock_cls.assert_not_called()`.
- **Guide** `reflect-cli-tools-guide.md`: `:135-136`, `:164-172`, `:246` (the comment line), `:491-493`, `:515` and `:193` (quote matches).
- **G03** `G03-review-reflect.md`: `:129` and `:133-135`.
- **Logs:**
  - `t1-unfixed-fail.log:1` is the command and `:196` is `30 failed, 2 passed`.
  - `t3-regression-pass.log:1` is the command and `:14` is `32 passed`.
  - The last line of `step55-pytest.out` (line 77) is `421 passed`.
  - `t6-make-test.log:44628-44629` is `44433 passed, 91 skipped, 8 xfailed` and `make-test-rc=0`.
  - `t6-make-test-first-run.log:45205` is `18 failed ... 11 errors`. The draft gives no line for it. `t6-env-fix-note.txt` supports "all environment".
  - `t4-mypy.log:9` is `Found 4 errors in 2 files`. `t1-mypy-baseline.log:10` is the same count. The only differences are line numbers (`test_promote_plumbing.py:19` against `:21`), which fits "normalised". None of the errors names the new module.
- **Other source:**
  - `ensemble.py:846` is the `base = f"{REFLECT_REVIEW_LENS}-..."` line.
  - `commands.py:431-432` is the tmux dispatch, which comes before `ReflectRunner(config).run()` at `:443`. `print_command` and `dry_run` are not handled earlier in `commands.py` (only at `:339`, `:379-380`, `:474`).
  - `commands.py:514-558` is `_build_inner_command`. It forwards neither flag.
- **Other artifacts:** `superseded-prompts/README.md` matches. `raw-reuse-audit.md` has four candidates, all `distinct`, `max_overlap: 0.55` and the grep-floor degraded flag. `t1-card.md:43` supports the Tier decision (S_scope 5, S_domains 3, pinned by the caller).

**Live-source checks you asked for**

- **`fallback=on` default:** holds.
  - The CLI option `--tier2-fallback` has `default=True` (`commands.py:327-329`).
  - `resolve_config` defaults `tier2_fallback_enabled` to True (`config.py:267`) and turns it off only for `stub` (`config.py:340`).
  - The preview prints `on (ladder ...)` (`runner.py:536-537`).
  - G03 runs the default `openai_compat` transport, and `t6-g03-dryrun.log:11` shows `fallback=on (ladder`.
  - Observation 5 is correct, though it is tagged `[INFERRED]` and could be tagged verified.
- **Legacy byte identity:** holds.
  - The old code was `print(self._claude_argv_preview())` then `print(prompt)` (old `runner.py:650-651`, quoted in `.dev/troubleshoot/bug-reflect-print-command-preview-shows-20261222012330/REPORT.md:57` and as the removed line in `artifacts/retries/T3/prompt-3-1.md:135`). That prints `argv\nprompt\n`.
  - The new code returns `argv + "\n" + self._build_prompt()` and `print` adds one newline, so the output is identical.
  - I could not run `git diff` (no shell), so the old code comes from those two artifacts. They agree with each other.
- **Reuse-audit overlap 0.55:** the figure is real. `raw-reuse-audit.md:1`, `:9` and `:31` all say 0.55, and it belongs to candidate 1 (`_preview_text`). The live code exists: `ensemble.py:846` has the real name shape, and `runner.py:554` has the symbolic `<model>` version. The 0.55 itself is the auditor's judgement score, not something source can confirm.

**Claims with no citation and no `[INFERRED]` tag**

1. "Typecheck is therefore `fail` in the ledger extras of T1 to T4": no ledger path or line, and I could not find it. UNVERIFIED.
2. "Findings capped at advisory": `raw-reuse-audit.md` has `advisory_note` per candidate but no "capped" statement.
3. "Known follow-up Medium from the plan review" (Observation 4): not found in `revision-log.md`. The five-file text itself is at `TASK-WF-...034024.md:20`.
4. "Calibrated confidence is 0.74": true (`raw-calibrate-t1.md:6`), but the draft gives no path.
5. "`Depends on: Task 2`": true (`TASK-WF-...034024.md:67`, under Task 3 at `:65`), but the draft gives no path or line.
6. "Deviation counts: authorized 0, necessary 0, drift 0, regression 0": an aggregate with no source.
7. "Plan HC1" (the heading of the Hardening witness pair section): not cited.
8. The negative claim that no `durable_sink:` or `@sink` annotation exists is true. A grep of `source.md` and the tasklist returns 0 matches, but the draft cites nothing for it.

**Process note:** both drops come from the same pattern, a cited line that is real but is the wrong line for the specific claim. The source-code citations had no mismatches.

Files read: the draft at `.../artifacts/reflect/post-hc5/REPORT.md.draft`, plus the source, test, doc and log files named above. I changed nothing.
