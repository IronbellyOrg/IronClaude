model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | Not missed: the last review marks it met (review-2.md:6). The saved tests did not cover the open blocker: the only refused template with `./` puts the model name before the number (attempt-2.diff:294), and none has a digit-only number touching the model name with 11 workers (review-2.md:18). | After the revert, make all three logs again, in order: move log, fail log, pass log. Add the 11-worker cases of step 4 to the fail and pass logs. |
| T3.AC2 | Not missed: marked met (review-2.md:7). The blocker is recorded under scope, but it comes from how the check uses the helper. Worker names are resolved (attempt-2.diff:201-202), while the helper's patterns keep the template's literal text (attempt-2.diff:135) and are used as they are (attempt-2.diff:206-207). For a `./` template, no name can then fit another worker's own-template pattern (attempt-2.diff:223). | Move the helper unchanged and keep it as the only definition of the allowed fields. Inside the check only, add one pattern per worker built from that worker's resolved name. |
| T3.AC3 | Not missed: marked met (review-2.md:8), with 390 passed and 4 skipped (extras-2.log:20). | No change in behaviour. For the standard template the added pattern equals the standard pattern, so bundled lenses get the same answer. Run the three lens test files again, unedited. |
| T3.AC4 | Not missed: marked met (review-2.md:9). The call sits after the count is lowered and directly before `if failures:` (attempt-2.diff:240-244). | Put the call back in the same place. The check reads only the job. |

differs-by: The check builds each worker's own pattern from that worker's resolved record name, using the same function that produces the names it compares. Names and own patterns therefore cannot disagree about `./`, `x/../` or `{index}/../`. Attempt 1 compared both as written. Attempt 2 resolved only the names. The fix suggested in review-2.md:18 (match both forms of the name against the old patterns) would still accept `{index}/../{lens}-{index}{model_slug}.md`: the written name starts with `10/../` and worker 1's pattern with `1/../`, so they never match.

steps:
1. Redo the pure move from the reverted state. Take `worker_file_patterns` and the shortened `discover_succeeded_slots` exactly as in attempt-2.diff:9-24 and attempt-2.diff:92-161. Do not normalise anything inside the helper, because resume must read the same files as before. Run `env -u T2ProxyKey uv run pytest tests/swarm` and save it as `./artifacts/t3-move-swarm.log` before adding any test or check.

2. Write the tests before the check. Reuse the tests in attempt-2.diff:256-363, including the `test_public_surface` entry and the `run_cmd` test.

3. In `test_good_filename_template_is_accepted`, add `./{lens}-{index:02d}-{model_slug}.md`. It passes today, so name it as passing in the fail log. It guards against refusing every `./` template, which the task does not ask for.

4. Add this test to `tests/swarm/test_preflight.py`. All four cases must fail before the check exists, because nothing is raised:
   ```python
   @pytest.mark.parametrize("prefix", ["", "./", "x/../", "{index}/../"])
   def test_filename_template_clash_is_found_behind_extra_path_parts(
       lens_resolver_stub, target_loader, prefix
   ) -> None:
       # Worker 1 with a model named "0-x" would write the file of worker 10.
       spec = _spec_with_filename(prefix + "{lens}-{index}{model_slug}.md")
       spec["workers"]["count"] = 11
       spec["workers"]["models"] = [f"model-{i}" for i in range(11)]
       with pytest.raises(PreflightError) as excinfo:
           run_preflight(spec, target_loader=target_loader)
       assert _FILENAME_RULE in {f.rule for f in excinfo.value.failures}
   ```

5. Run the new tests with only the move in place and save `./artifacts/t3-fail.log`. Name the accepted-template cases there as passing today.

6. Add the constant, the `__all__` entry, the call in `run_preflight` and `check_filename_template` as in attempt 2, with the changes in steps 7 to 9. Keep `record_name` (attempt-2.diff:196-202) and the same-file test on resolved names (attempt-2.diff:208-212).

7. Directly after the loop that collects the helper's patterns (attempt-2.diff:205-207), add the resolved pattern for each worker:
   ```python
   # The helper's patterns keep the template's text, "./" and "/../"
   # included. Add each worker's pattern built from its resolved name, so
   # names and patterns are compared in the same form.
   mark = "swarmModelNameGoesHere"
   for index in range(count):
       own = re.escape(record_name(index, mark))
       own = own.replace(mark, r"(?P<slug>[^/\\]+)", 1).replace(mark, r"(?P=slug)")
       patterns[index].append(re.compile(own))
   ```
   The mark holds only letters, so `re.escape` leaves it alone. `record_name` already ends in `.meta.json`, so add no suffix. Keep the helper's patterns in the list, because they include the standard template's. Leave the pair loop and its two sample names (attempt-2.diff:213-227) as they are: they are the samples the task names.

8. Replace every sentence that promises more than the code does:
   - Sampling comment (attempt-2.diff:219-221): `shortcut: only two model names are tried per pair, "slot" and the other worker's two-digit number with "-x"; a clash that needs another model name is not found here. Add samples if such a template is used.` Say nothing about what resume does with a missed clash.
   - Docstring of the check (attempt-2.diff:165-171): say it refuses a template when the helper raises, when two workers' resolved names are the same for the sample model name, or when a sampled name of one worker fits a pattern of another. Add that passing does not prove that resume can read every file back. That also keeps it true for the `./runs/...` note (review-2.md:19).
   - Docstring of the constant (attempt-2.diff:83): `Issue 1765, part 04 -- the file-name template failed check_filename_template.`
   - Docstring of `record_name` (attempt-2.diff:197-198): `The worker's record file as a path inside the folder, after the path is resolved.`
   - Refusal text (attempt-2.diff:225-226): `lets a file of worker {index} fit the file-name pattern of worker {other}`.

9. Do not add a refusal for `./` or `./runs/...` templates as such. The review records that as a follow-up outside this task (review-2.md:19).

10. Run the eight test files listed at extras-2.log:7 and save `./artifacts/t3-pass.log`. Then run ruff on the same paths as extras-2.log:2. Confirm with `git status` that the three resume test files and the three lens test files are unchanged.

11. For the parent, no edit in this task: the limit Task 10 is told to write (plan line 288) is too strong. By reading, `./{lens}-1{model_slug}-{index}.md` passes both sample names with 11 workers. Worker 0 with a model named `0-x` then writes `<lens>-10-x-0.meta.json`, which resume matches to worker 10 only, with no ambiguity error. The note should not say that such a clash "needs more than 100 workers" or "is still refused at resume". I had read-only tools, so nothing in this advice was run.
