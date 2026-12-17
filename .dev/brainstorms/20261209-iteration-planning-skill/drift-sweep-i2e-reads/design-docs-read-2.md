sha256 of the file the reader was given: 314402f0508822baacdf5bccfb61ea1dc76a917c6feb0f6cc1cd2b79ba29e01e
reader prompt: ./artifacts/reader-prompts/design-docs-read-2.md

**Disagreements (A and O): none found.**

**Notes (N)**
- N1. Text: "an edit that changes no value moves no baseline, so the next wave start, or the end check of a wave already started, stops the run."
  - The stop depends on `state["install"]` already existing. `check_install` returns without comparing when it is empty (`scripts/lib/state.py:690-691`).
  - The sentence's earlier clause, "a worker wave has already recorded one", scopes this correctly. A reader who takes the second clause alone could think a no-value edit always stops the run.
  - With no recorded baseline, the next `start_wave` records a fresh hash instead (`scripts/lib/workers.py:260-263`).
  - I graded this N because the text states the condition. It is not a claim of completeness.

**What held (compared and equal)**
- "resets the config file's baseline": `reset_config_baseline` sets only `state["install"]["baseline"]["config"]` to the new hash (`scripts/lib/state.py:708-713`). The scripts, data, templates, agent and guard baselines are not touched.
- "when it takes in at least one changed key": `intake.amend` returns `[]` before any write when `config_diff` finds no changed key (`scripts/lib/intake.py:687-689`). It calls `reset_config_baseline` only after the rulings, the backup and the new `config.lock.json` (`intake.py:691-704`). A changed key that is refused raises `E-ITER-CONFIG-INVALID` inside `config_diff` (`intake.py:661-676`) before anything is written, so the baseline does not move then either. The driver runs `config_diff` once first (`scripts/iterplan.py:586-590`) and `amend` runs it again.
- "and a worker wave has already recorded one": `reset_config_baseline` acts only `if state.get("install")` (`state.py:711`). `install` starts as `None` (`state.py:147`). Only `record_install` sets it (`state.py:681-684`), and `start_wave` is its only caller (`workers.py:260`).
- The value the baseline moves to matches what the wave checks compare. The new baseline is `new_loaded["sha256"]`, the SHA-256 of the resolved team file's bytes (`scripts/lib/config.py:147-152`). The wave checks hash the file at `facts["config"]["path"]` with `sha256_file`, the same bytes (`iterplan.py:833-834`, `state.py:677`). `facts["config"]["path"]` is `loaded["path"]` (`intake.py:556`).
- "an edit that changes no value moves no baseline": the early `return []` skips `config.lock.json` and the baseline. The file's bytes still differ from the recorded hash, so the config comparison fails.
- "the next wave start ... stops the run": `start_wave` calls `check_install` against freshly computed hashes (`workers.py:256-259`). A difference sets `stopped`, appends a `STOP` line to the record and raises `E-ITER-OVERWRITE-REFUSED` with exit 4 (`state.py:695-705`). Every worker-wave start goes through this: waves 2, 3, 4 and the review-wave call at `iterplan.py:1965`, plus the generic `worker --start` at `iterplan.py:877`.
- "or the end check of a wave already started": `start_wave` returns early for a wave that already has a snapshot (`workers.py:254-255`), so a restart does not stop it. `end_check` runs `check_install` with the config path from the call, else the snapshot's path (`workers.py:497-509`), and raises with exit 4 on a difference. The driver passes `_config_path(ctx)` at `iterplan.py:852`.
- With `amend` on, `intake` skips the "team file changed" refusal (`iterplan.py:576-585`). Without `--amend`, a changed team file raises `E-ITER-CONFIG-INVALID`.
- `SKILL.md:30` describes `--resume <run-id> --amend-config` as `intake --run <run dir> --amend`, which agrees with the text.

**Not read**
- I did not read the rest of line 516 (the install-folder hashes sentences) or the "section 18" reference.
- I did not open the other driver verbs, `gh.py`, `brief.py`, `render.py`, `keys.py`, `data/error-codes.json` or `data/vocabulary.json`. The sentence names none of them.
- I read only lines 465-555 of `workers.py::end_check`, because the sentence concerns only its hash comparison. I read `iterplan.py` only around the `intake` verb, `_config_path`, `Ctx.config` and the verb dispatcher.
- Not checkable: `--resume ... --amend-config` as command text has no driver code. I checked only the `intake --amend` path it maps to.
