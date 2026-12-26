model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified; the Agent call takes only the aliases opus, sonnet, haiku or fable
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | The review marks this met (review-2.md:6). The gap is in the tests the logs cover: the refused templates (attempt-2.diff:286-295) have no case with the worker number directly before the model name and a rewritten path (`./`, `x/../`). So 390 tests passed (extras-2.log:20) with F3.6 open (review-2.md:18). | Redo the move and save its run. Then save a failing and a passing run that include the new path-spelling test (steps 1, 2 and 6). |
| T3.AC2 | The review marks this met (review-2.md:7). The open defect is in how the check uses the helper. It passes the template as written (attempt-2.diff:206) but compares resolved names (attempt-2.diff:201-202, 222-223), so the two sides are spelled differently. | The helper stays a pure move and the only place that builds patterns. The check calls it twice: on the template as written, for its refusals, and on a cleaned template, for the patterns. |
| T3.AC3 | Nothing was missed (review-2.md:8, extras-2.log:20). | No separate change. A template that is already clean comes out of the cleaning unchanged, so bundled lenses get the same answer as in attempt 2. |
| T3.AC4 | Nothing was missed (review-2.md:9). The call sits after the worker count is lowered (attempt-2.diff:240-242). | Keep the call at the same place, and read only the job's own fields. |

differs-by: The check rewrites the template into one clean path before it asks the helper for patterns, so names and patterns always use the same spelling. Attempt 1 compared raw with raw, and attempt 2 compared resolved names with raw patterns. The fix suggested in review-2.md:18 (try both spellings of the name) is not enough: `{index}/../{lens}-{index}{model_slug}.md` with 11 workers would still be accepted.

steps:
1. **Redo the pure move.** Create `worker_file_patterns` in `preflight.py` with the body at attempt-2.diff:106-161, and have `discover_succeeded_slots` call it as at attempt-2.diff:11-24. Change nothing else in resume. Run `tests/swarm` and save `./artifacts/t3-move-swarm.log` before going on.

2. **Write the tests first**, and save their failing run in `./artifacts/t3-fail.log`.
   - Reuse all tests at attempt-2.diff:263-333 and 347-362.
   - Add one test, `test_path_spelling_does_not_hide_a_clash`, with 11 workers and 11 models. Each case must be refused under `output.filename_template`:

     | template | lens name |
     |---|---|
     | `{lens}-{index}{model_slug}.md` | `bare-review` |
     | `./{lens}-{index}{model_slug}.md` | `bare-review` |
     | `x/../{lens}-{index}{model_slug}.md` | `bare-review` |
     | `{index}/../{lens}-{index}{model_slug}.md` | `bare-review` |
     | `a/{lens}/../{lens}-{index}{model_slug}.md` | empty string |

   - All five fail before the check exists, because no such rule exists. Only the accepted-template tests pass today; name them as passing in the log.

3. **Add the constant** `RULE_FILENAME_TEMPLATE` after the docstring of `RULE_INJECTION_GUARD`, and add it to `__all__`. Its docstring should say only: "The file-name template is refused before any model is called."

4. **Write `check_filename_template(job)`** in this order, inside one `try` that turns `ValueError`, `IndexError` and `KeyError` into the refusal:
   - a. Take the template, lens name, count and placeholder folder as at attempt-2.diff:173-178.
   - b. Call `worker_file_patterns(root, count, lens_name, template)` on the template as written and ignore the result. This gives the three helper refusals, including the empty lens name case (B3). It must come before the cleaning, because cleaning could hide a name that leaves the folder.
   - c. Compute `record_name(index, slug)` from the template as written, resolved inside the folder (attempt-2.diff:196-202). Refuse if two `slot` names are equal.
   - d. Build the cleaned template. The lens name goes in first, because an empty one changes which part `..` removes. `.md` is added before cleaning, because the helper strips it again.
     ```python
     text = ""
     for literal, field, spec, conversion in Formatter().parse(template):
         text += literal.replace("{", "{{").replace("}", "}}")
         if field is None:
             continue
         token = "{" + field
         token += f"!{conversion}" if conversion else ""
         token += (f":{spec}" if spec else "") + "}"
         if field == "lens":
             token = token.format(lens=lens_name)
             token = token.replace("{", "{{").replace("}", "}}")
         text += token
     if not text.endswith(".md"):
         text += ".md"
     clean = os.path.relpath(os.path.join(root, text), root)
     ```
     `os` is already imported in `preflight.py`. Import `Formatter` the way the helper does.
   - e. Build the per-worker patterns from `worker_file_patterns(root, count, lens_name, clean)`. The helper adds the standard template itself.
   - f. Keep the pair loop at attempt-2.diff:213-227: `record_name` with `slot` and with `f"{other:02d}-x"`, tested only against `patterns[other]`. Add no other sample names, because the task fixes these two.

5. **Make every sentence match the code.**
   - Docstring: list the three refusals. Say that names and patterns are compared after the path is cleaned. Do not say "whose worker files resume could not tell apart" (attempt-2.diff:165). Add: "It does not check that resume can find the files of a template written with `./` or `x/../`."
   - Replace the comment at attempt-2.diff:219-221 with: "shortcut: only `slot` and the other worker's two-digit number with `-x` are tried as model names; a clash that needs another model name is not found here." Drop "resume still refuses that clash". It is also false with two workers: with `./{lens}-{index}{model_slug}.md`, worker 0 and a model named `1-x` write `<lens>-01-x.meta.json`, which resume reads as worker 1's file.
   - Add one short comment on the cleaning: "shortcut: path parts produced by a number format (such as `/` as fill) are not cleaned."
   - Refusal message: drop "with index before model_slug" (attempt-2.diff:187-188), because `{lens}-{index}{model_slug}.md` follows that advice and is refused. Keep the three field names and the standard template as the example.

6. **Call the check** directly before `if failures:` as at attempt-2.diff:240-242, and add the name to `test_public_surface`. Run the eight test files at extras-2.log:7 and save `./artifacts/t3-pass.log`. Then run `ruff check` as at extras-2.log:2.

7. **Leave F3.7 as a follow-up** (review-2.md:19). `./runs/{lens}-{index:02d}-{model_slug}.md` stays accepted. Do not refuse it, do not change resume for it, and do not add a test that fixes this behaviour in place.

8. **Known limits to pass to the reviewer.** I worked this out by reading and ran nothing. The pair loop grows with the square of the worker count, as in attempt 2. The count is not lowered when the model pool is empty or the policy is `stop`, so a very large count would make the check slow there.
