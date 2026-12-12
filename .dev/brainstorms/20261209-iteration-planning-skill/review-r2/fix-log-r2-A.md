Status: complete

# Fix log, revision 2 part A: the worker writes a file, and the guard preflight

File edited: `design-spec.md` (in place). Backup of the text before this revision: `review-r2/design-spec-before-r2.md` (not touched).

| Item | Status | Places edited (section) | Note |
|---|---|---|---|
| Review state line | done | header line 3 | It said "nothing was changed after it", which this revision makes false; it now says revision 2 applied B3-1's fix and the owner's file rule, and points at the backup. |
| B3-1 (1) guard preflight | done | 8 (new paragraph "Guard preflight"; `worker` verb row), 12 (`E-ITER-WORKER-STALLED`, exit 4 when the preflight refuses) | Checked against `estimate_lookup.py` `preflight()` and `declares_guard()`: the estimator checks `jq` only, accepts a subset of its tools and refuses keys beyond the shipped file's own; the design says so and states where it is stricter (all four tools; `realpath`, `find`, `timeout` too, from guard lines 99 to 113). Runs before the first pointer of each worker wave (the review said "of a run"; each wave is stricter). Takes `--root` as the estimator takes `root`. The trust-dialog case for a byte-identical project copy is named as not visible to the preflight. |
| B3-1 (2) install-folder hashes | done | 8 (new paragraph "Install-folder hashes"), 12 (`E-ITER-OVERWRITE-REFUSED` widened), 14 (`test_state.py`) | Added the honest limit: the driver computes the hashes and is itself hashed, so it shows a change it can see but cannot prove a changed driver hid none. |
| B3-1 (3) `onFailure: block` | done | 8 (hook declaration), 8 preflight (d), 13 R11 row, 14 protocol test | Re-checked the hooks reference through Tavily on this run: `onFailure` sits on the hook entry beside `type` and `command`; without it a missing script is a non-blocking error. UNVERIFIED for a frontmatter hook, as the review words it. |
| B3-1 (5) preflight test | done (test); I-1 row below | 14 (new bullet `tests/skills/iteration_plan/test_worker_preflight.py`; registration item 3) | All eight branches of the review plus "copy with `Write` added" from the lead's brief. |
| M3-1 pointer lifecycle | done | 8 (new paragraph "Pointer files and bindings"), 11 (deletes nothing in the run folder; pointers outside it), 14 (guard tests, `test_state.py`) | Binding file `<run id>-<worker id>.binding` made with an exclusive create. |
| M3-2 reads only listed inputs | done | 2 D8, 8 (pointer contents, guard read rule), 10 (review loop "recompute" reads the listed files) | Reviewer's run files listed per target in `data/qa-reads.json` beside the live reads. |
| M3-5 extra guard tests | done | 14 (hook test bullet) | The seven cases of the review, plus two pointers naming one prompt file (M3-1) and a Read of an unlisted run file (M3-2). The guard rule "Edit only while `Status: incomplete`" was added to section 8 so the `Status: complete` case tests a stated rule. |
| N3-1 `Task` or Agent | done | 3 (allowed-tools row), 13 (R11 row) | |
| N3-2 two `guard/` folders | done | 8 | The pointer folder is now `~/.local/state/superclaude/iteration-plan/pointers/`; the run folder's `guard/<worker id>.log` keeps its name. |
| N3-3 example config | done | 6 | Both link switches shown `false`, so the example is valid in every increment; the sentence that said "as the example does" now says the kinds switch on from I-3. |
| N3-6 design copy | done | 14 (registration item 9) | |
| Owner rule: every worker writes a file | done | 2 D8, 3 allowed-tools row, 8 (agent jobs: each prompt kind names its output file; new subsection "Why a stub filled with Edit, not Write"), 10 (review loop), 13 R11 | Output files from REQ 8.2: card `cards/batch-<nn>.md`; merge `plan/buckets.md` or `plan/theme-additions/<stamp>.md`; links `plan/links/links-<nn>.md`; re-check `cards/recheck-<stamp>.md`; qa `qa/<target>-r<n>.md`. |
| Task 2 safest shape | done: S1 (stub filled with Edit) | 8 (subsection "Why a stub filled with Edit, not Write") | No concrete reason found in the code that S2 is safer: the estimator's `Write` rule limits the path, not the content, and the estimator has no driver text to protect. The machine-fields check matches the filled file against the backed-up stub with each fill marker taken as any text, so it uses REQ 8.1's markers and needs no new marker. |
| Task 2 residual risks | done | 8 (end of the subsection), 18 (two new risk rows: a hook that exists but does not run; text injected inside a worker's own stub) | `bypassPermissions` and the `agent_id` binding were already rows in section 18 (unverified table), so no new row; both rows were updated. |
| B3-1 (4) risk row | done | 18 (issue-text risk row) | "a missing guard fails closed" replaced with the review's wording. |
| B3-1 (5) increment I-1 | done | 15 (I-1 row) | The preflight, its test and the install-folder hashes. |
| M3-4 unbuilt waves | done | 15 (new paragraph "What an unbuilt wave reports") | The review's brief wording is placed in the brief's "what yes writes" part, because section 11 and D12 keep the plan code and models on the brief's first line. |
| N3-4 registration in I-1 | done | 15 (new paragraph "Registration in I-1") | |
| N3-5 `agent_id` citation | done | 18 (unverified row on `agent_id`) | |
| Owner rule: return-text option removed | done | 2 D8, 17 Q6, 17 decision 6 removed and decisions 7 to 9 renumbered 6 to 8, cross references Q1 (now decision 6), Q3 (now decision 8), Q13 (now decision 7); a closing line under the decisions says the owner settled how a worker delivers its work; 18 quiet row ("judged on ... its return" now "its file is judged on the checker alone") | Q6 to 5, Q11 to 1, Q14 to 4, Q16 to 2, D5 to 3 and section 10 to 1 were already right and are unchanged. No DV row named decision 6. |
| M3-3 decision 6 "No" branch cost | not applicable | none | The owner removed that option, so its cost statement no longer exists. |
| B3-1 closing line ("If the person chooses ... say so in decision 6") | not applicable | none | Same reason. |
| Check script | done | none | `uv run --no-project python design-checks/check_design_vs_requirements.py` printed `Result: PASS` on the first run after the edits (waves 15, verbs 31, templates 25, gates 14, codes 35, config fields 29, no dash). |
| Phrase greps | done | none | `return-text`, `return text`, `judge model`: 0 hits; a line starting `Status: incomplete`: 0 hits; em or en dash: 0. |

Observation for the lead, not edited (out of this brief's scope): REQ 10.1 (`merged-requirements.md` line 764) lists a `heartbeats/` folder written by "workers", and REQ's `prompt-card.md` row names a heartbeat step. Under this design a worker can create no file and can only `Edit` its own stubs, so a heartbeat file would need a driver-written stub listed in the pointer, or the heartbeat should be dropped in favour of `quiet`. The design names no heartbeat today.

Status: complete
