# Task 1: quoted test source

Written by `.dev/issues/1793/tools-d3/gen_t1.py build`. Every line in a block is `<line number>: <source line>`, copied from the file named in the comment above the block. `gen_t1.py verify` compares each one with its file again.

File keys: E = `tests/commands/test_auggie_review_engine.py`, R = `tests/commands/test_auggie_review_revagent.py`, C = `tests/commands/test_auggie_review_remediation_chain.py`, W = `tests/skills/test_worker_contract.py`.

## Test bodies

### B1 E `test_skill_required_input_and_output_contract` lines 283-289

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=283-289 -->
~~~~~text
283: def test_skill_required_input_and_output_contract():
284:     req = section(SKILL, "## Required Input (STOP if missing)")
285:     assert "--force" in req and "`git diff --merge-base <base>`" in req
286:     out = section(SKILL, "## Output Contract")
287:     assert "| `degraded` |" in out and "`search:absent`, `search:failed`" in out
288:     assert "by the outcome table in Wave 3" in _bullet(out, "| `status` |")
289:     assert "Wave 2: Review Pass" in section(SKILL, "## Wave Structure")
~~~~~

### B2 E `test_wave1_one_diff_command_per_mode` lines 300-317

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=300-317 -->
~~~~~text
300: def test_wave1_one_diff_command_per_mode():
301:     assert WAVE1.count("git diff --output=") == 2
302:     assert (
303:         WAVE1.count("`git diff --output=<evidence>/diff.patch <merge base> <head>`")
304:         == 1
305:     )
306:     assert (
307:         WAVE1.count("`git diff --output=<evidence>/diff.patch --merge-base <base>`")
308:         == 1
309:     )
310:     assert "read from the working tree" in _bullet(WAVE1, "   - Diff:")
311:     assert "never from a file list reported by GitHub" in WAVE1
312:     for mark in ("added", "changed", "renamed", "deleted", "binary"):
313:         assert mark in _bullet(WAVE1, "2. Collect the **changed-file list**"), mark
314:     assert (
315:         "restart Wave 1 once" in WAVE1
316:         and "moves again, stop with status `failed`" in WAVE1
317:     )
~~~~~

### B3 E `test_skill_local_diff_guards` lines 248-253

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=248-253 -->
~~~~~text
248: def test_skill_local_diff_guards():
249:     diff = _bullet(WAVE0, "   - Diff:")
250:     assert "A right-hand side other than `HEAD`" in diff and "STOP:" in diff
251:     assert "`Untracked files: excluded; use --snapshot to review them.`" in diff
252:     assert "Never run `git add -N`" in diff
253:     assert "A symbolic link that leaves the repository is not followed." in diff
~~~~~

### B4 E `test_skill_snapshot_guards` lines 256-266

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=256-266 -->
~~~~~text
256: def test_skill_snapshot_guards():
257:     snap = WAVE0[WAVE0.index("   - Snapshot:") : WAVE0.index("5. Compute")]
258:     assert "one readable file, or one directory" in snap
259:     assert "- File: exactly that file is in scope, also when it is untracked" in snap
260:     assert "- Directory: exactly the files under that folder are in scope" in snap
261:     for guard in (
262:         "exactly the selected target is in scope",
263:         "a symbolic link that leaves the repository is not followed",
264:         "never reads its own output folder as part of the target",
265:     ):
266:         assert guard in _bullet(snap, "- Guards:"), guard
~~~~~

### B5 E `test_skill_head_gh_pr_commands_pass_repo` lines 201-208

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=201-208 -->
~~~~~text
201: def test_skill_head_gh_pr_commands_pass_repo():
202:     # A `gh pr` command line names its pull request; a bare mention does not.
203:     lines = [ln for ln in SKILL_HEAD.splitlines() if re.search(r"gh pr \w+ <", ln)]
204:     assert lines
205:     for ln in lines:
206:         assert "--repo <owner>/<repo>" in ln, ln
207:     assert REPO_STOP in WAVE0
208:     assert "`git remote get-url origin`" in WAVE0
~~~~~

### B6 E `test_error_table_rows` lines 1104-1123

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1104-1123 -->
~~~~~text
1104: def test_error_table_rows():
1105:     rows = [ln for ln in ERRORS.splitlines() if ln.startswith("| ")][1:]
1106:     names = [ln.split("|")[1].strip() for ln in rows]
1107:     for new in (
1108:         "A commit cannot be fetched",
1109:         "The head moves twice during collection",
1110:         "The repository does not match the pull request",
1111:         "Code search unavailable",
1112:         "Reviewer reply invalid",
1113:         "Local content changed during the run",
1114:         "A pass fails",
1115:     ):
1116:         assert names.count(new) == 1, new
1117:     assert not [n for n in names if "missing" in n]
1118:     size = next(ln for ln in rows if ln.startswith("| Over 5000 counted lines"))
1119:     assert (
1120:         "`Diff too large (<N> lines). Narrow the target, or rerun with --force.`"
1121:         in size
1122:     )
1123:     assert REVAGENT_MISSING in ERRORS and REVAGENT_UNSUPPORTED in ERRORS
~~~~~

### B7 E `test_wave1_size_rules` lines 372-385

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=372-385 -->
~~~~~text
372: def test_wave1_size_rules():
373:     size = WAVE1[WAVE1.index("5. **Size.**") : WAVE1.index("6. **Chunks.**")]
374:     for needle in (
375:         "Count everything first, in counted lines",
376:         "Patch headers and context lines are not counted.",
377:         "The order is always: count, leave out, count again.",
378:         "Leave out `.dev/**` and count again.",
379:         "`Diff too large (<N> lines). Narrow the target, or rerun with --force.`",
380:         "A snapshot path inside `.dev/` is never left out.",
381:         "lists the subfolders of the reviewed path with their counted lines",
382:         "for a single file, or a folder with no subfolders, it lists that file or folder with its counted lines",
383:     ):
384:         assert needle in size, needle
385:     assert "--focus" not in size
~~~~~

### B8 R `test_error_handling_rows` lines 102-108

<!-- quote file=tests/commands/test_auggie_review_revagent.py lines=102-108 -->
~~~~~text
102: def test_error_handling_rows():
103:     rows = [ln for ln in ERRORS.splitlines() if ln.startswith("| `--revagent`")]
104:     assert len(rows) == 2
105:     missing, unsupported = rows
106:     assert MISSING_MSG in missing and UNSUPPORTED_MSG in unsupported
107:     for row in rows:
108:         assert "STOP at Wave 0" in row and row.rstrip().endswith("| None |")
~~~~~

### B9 E `test_skill_pinned_commits` lines 211-230

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=211-230 -->
~~~~~text
211: def test_skill_pinned_commits():
212:     pr = WAVE0[WAVE0.index("   - PR: fetch") : WAVE0.index("   - Diff:")]
213:     for needle in (
214:         "headRefOid,baseRefOid,state,mergeCommit,changedFiles,isCrossRepository",
215:         "`git fetch --no-tags origin <headRefOid>`",
216:         "`git cat-file -e <headRefOid>^{commit}`",
217:         "fetch `refs/pull/<N>/head` once",
218:         "stop with status `failed`",
219:         "the first parent of the merge commit",
220:         "`git rev-parse <merge commit>^1`",
221:         "for any other pull request, `baseRefOid`",
222:         "Never a branch name and never today's branch tip.",
223:         # the base of an open pull request is fetched too, or the merge-base command fails
224:         "`git fetch --no-tags origin <baseRefOid>`",
225:         "`git cat-file -e <baseRefOid>^{commit}`",
226:         "if that fetch fails, stop with status `failed`",
227:         "`git merge-base <base side> <head>`",
228:         "No checkout, branch or worktree is made.",
229:     ):
230:         assert needle in pr, needle
~~~~~

### B10 E `test_skill_revagent_step_first_and_messages_unchanged` lines 191-198

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=191-198 -->
~~~~~text
191: def test_skill_revagent_step_first_and_messages_unchanged():
192:     assert WAVE0.index("1. Validate `--revagent`") < WAVE0.index(
193:         "git rev-parse --is-inside-work-tree"
194:     )
195:     assert REVAGENT_MISSING in WAVE0 and REVAGENT_UNSUPPORTED in WAVE0
196:     step3 = WAVE0[WAVE0.index("3. Validate environment") : WAVE0.index("4. Resolve")]
197:     checks = [ln for ln in step3.splitlines() if ln.strip().startswith("- ")]
198:     assert len(checks) == 2 and "`gh auth status`" in checks[1]
~~~~~

### B11 E `test_wave1_file_count_rows_and_empty_diff` lines 320-336

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=320-336 -->
~~~~~text
320: def test_wave1_file_count_rows_and_empty_diff():
321:     for row in (
322:         "| None here, some at GitHub | Stop, status `failed` |",
323:         "| Fewer here | Review, status `partial` |",
324:         "| Equal | No effect |",
325:         "| More here | A note in the report header; nothing else changes |",
326:     ):
327:         assert row in WAVE1, row
328:     assert "`git diff --no-renames --name-only <merge base> <head>`" in WAVE1
329:     empty = _bullet(WAVE1, "An empty diff")
330:     for needle in (
331:         "`No changes to review`",
332:         "status `success`",
333:         "no agent run",
334:         "unless GitHub reports changed files",
335:     ):
336:         assert needle in empty, needle
~~~~~

### B12 E `test_wave3_outcome_table` lines 910-925

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=910-925 -->
~~~~~text
910: def test_wave3_outcome_table():
911:     assert SKILL.count("| Status | When |") == 1
912:     rows = {
913:         m[1]: m[2]
914:         for m in re.finditer(r"^\| `(success|partial|failed)` \| (.*) \|$", WAVE3, re.M)
915:     }
916:     assert set(rows) == set(OUTCOME_REASONS)
917:     for status, reasons in OUTCOME_REASONS.items():
918:         for reason in reasons:
919:             holders = [s for s, text in rows.items() if reason in text]
920:             assert holders == [status], (reason, holders)
921:     assert (
922:         "Zero findings after a complete review is a different result from all "
923:         "findings dropped or everything skipped"
924:     ) in WAVE3
925:     assert "Missing search alone does not lower the status" in WAVE3
~~~~~

### B13 E `test_command_examples_and_flow` lines 1207-1212

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1207-1212 -->
~~~~~text
1207: def test_command_examples_and_flow():
1208:     assert COMMAND.count("--snapshot src/superclaude/cli/coord_standing/") == 2
1209:     assert "--snapshot src/superclaude/cli/ " not in COMMAND
1210:     flow = _bullet(COMMAND, "2. **Validate environment**")
1211:     assert "git working tree" in flow and "`gh` authed (if PR target)" in flow
1212:     assert "External tool" not in COMMAND and "Auggie" not in COMMAND
~~~~~

### B14 E `test_command_unattended_section_keeps_every_line` lines 1185-1191

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1185-1191 -->
~~~~~text
1185: def test_command_unattended_section_keeps_every_line():
1186:     lines = section(COMMAND, "## Unattended mode").rstrip("\n").splitlines()
1187:     assert lines[-2:] == [POSTING_LATER, ""] or lines[-1] == POSTING_LATER
1188:     kept = "\n".join(ln for ln in lines if ln != POSTING_LATER).rstrip("\n")
1189:     assert _sha(kept) == UNATTENDED_BEFORE
1190:     assert "It pushes, commits and stages nothing." in kept
1191:     assert "nothing is posted to the PR" in kept and "nested/impact-<n>/" in kept
~~~~~

### B15 R `test_validation_precedes_env_check_and_is_depth_independent` lines 92-99

<!-- quote file=tests/commands/test_auggie_review_revagent.py lines=92-99 -->
~~~~~text
92: def test_validation_precedes_env_check_and_is_depth_independent():
93:     step = WAVE0.index("1. Validate `--revagent`")
94:     assert step < WAVE0.index("git rev-parse --is-inside-work-tree")
95:     assert "applies at every `--depth`" in WAVE0
96:     assert "never falls back to the default" in WAVE0
97:     flow1 = _line(CMD, "1. **Parse arguments**")
98:     assert "`--revagent`" in flow1 and "before step 2" in flow1
99:     assert "missing or unsupported value STOPs" in flow1
~~~~~

### B16 W `test_classification_table_has_no_stale_entries` lines 5330-5335

<!-- quote file=tests/skills/test_worker_contract.py lines=5330-5335 -->
~~~~~text
5330: def test_classification_table_has_no_stale_entries():
5331:     live = {(path, verb, line) for path, verb, line, _ in _scan_write_verbs()}
5332:     stale = sorted(set(WRITE_VERB_CLASSIFICATION) - live)
5333:     assert not stale, "classified lines no longer present:\n" + "\n".join(
5334:         f"{p} [{v}] {ln[:120]}" for p, v, ln in stale
5335:     )
~~~~~

### B17 W `test_unattended_section_content` lines 1821-1823

<!-- quote file=tests/skills/test_worker_contract.py lines=1821-1823 -->
~~~~~text
1821: @pytest.mark.parametrize("cmd", sorted(UNATTENDED_EXPECT))
1822: def test_unattended_section_content(cmd):
1823:     _check_unattended_section(_unattended_section(cmd), UNATTENDED_EXPECT[cmd])
~~~~~

### B18 E `test_wave2_pull_request_content_from_numbered_copies_only` lines 749-752

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=749-752 -->
~~~~~text
749: def test_wave2_pull_request_content_from_numbered_copies_only():
750:     rule = _bullet(WAVE2, "For a pull request the lead reads file content")
751:     assert "from the numbered copies only" in rule and "never from the checkout" in rule
752:     assert "A file that has no copy" in rule and "gets one appended first" in rule
~~~~~

### B19 E `test_wave3_report_header` lines 879-907

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=879-907 -->
~~~~~text
879: def test_wave3_report_header():
880:     template = WAVE3[WAVE3.index("````markdown") : WAVE3.index("\n````\n")]
881:     labels = (
882:         "**Target**",
883:         "**Reviewer**",
884:         "**Generated**",
885:         "**Source PR**",
886:         "**Base ↔ Head**",
887:         "**Content source**",
888:         "**Code search**",
889:         "**Codegraph**",
890:         "**Not reviewed**",
891:         "**Coverage status**",
892:         "**Stats**",
893:     )
894:     places = [template.index(f"\n{label}: ") for label in labels]
895:     assert places == sorted(places)
896:     for form in HEADER_FORMS:
897:         assert f"\n   {form}\n" in WAVE3, form
898:     for line in (
899:         "- **Source**: main | reviewer | both",
900:         "- Review passes: <N> (completed: <N>, failed: <N>)",
901:         "- Chunks with two sources: <N> of <M>",
902:         "- Findings dropped during grounding: <N> (see `audit.log`)",
903:         "- Reviewer agent model: <value|frontmatter default>",
904:         "- Lead model: <identifier | unavailable>",
905:     ):
906:         assert line in template, line
907:     assert "Token cost" not in WAVE3
~~~~~

### B20 E `test_wave1_size_bounds` lines 359-369

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=359-369 -->
~~~~~text
359: @pytest.mark.parametrize(
360:     ("count", "row"),
361:     [
362:         (1500, "up to 1500"),
363:         (1501, "1501 to 5000"),
364:         (5000, "1501 to 5000"),
365:         (5001, "over 5000"),
366:     ],
367: )
368: def test_wave1_size_bounds(count, row):
369:     assert _size_row(count) == row
~~~~~

### B21 E `test_wave1_chunks` lines 388-398

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=388-398 -->
~~~~~text
388: def test_wave1_chunks():
389:     chunks = WAVE1[WAVE1.index("6. **Chunks.**") : WAVE1.index("7. **Numbered copies")]
390:     for needle in (
391:         "numbered `01`, `02`",
392:         "1500 counted lines, 256 KiB of text or 15 files",
393:         "split between hunks",
394:         "split after every 1500 counted lines, with no overlap",
395:         "`--force` bypasses none of these chunk limits.",
396:     ):
397:         assert needle in chunks, needle
398:     assert chunks.index("split between hunks") < chunks.index("split after every 1500")
~~~~~

### B22 E `test_skill_data_rule_and_command_rules_before_wave0` lines 269-280

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=269-280 -->
~~~~~text
269: def test_skill_data_rule_and_command_rules_before_wave0():
270:     assert DATA_RULE in BEFORE_WAVE0
271:     assert BEFORE_WAVE0.index("**Hallucination contract**") < BEFORE_WAVE0.index(
272:         DATA_RULE
273:     )
274:     rules = BEFORE_WAVE0[BEFORE_WAVE0.index("**Command rules**") :]
275:     for needle in (
276:         "is never typed into command text",
277:         "is written with the Write tool, not through the shell",
278:         "A path is used in a command only in single quotes.",
279:     ):
280:         assert needle in rules, needle
~~~~~

### B23 E `test_prompts_data_rule_and_masking` lines 128-132

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=128-132 -->
~~~~~text
128: def test_prompts_data_rule_and_masking():
129:     how = section(PROMPTS, "## How to do a pass")
130:     assert DATA_RULE in how
131:     assert "[REDACTED]" in how
132:     assert "[REDACTED]" in section(PROMPTS, "## Finding shape")
~~~~~

### B24 E `test_agent_data_rule_and_reading_rule_for_numbered_copies` lines 1350-1362

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1350-1362 -->
~~~~~text
1350: def test_agent_data_rule_and_reading_rule_for_numbered_copies():
1351:     assert DATA_RULE in section(AGENT, "## Data rule")
1352:     reading = section(AGENT, "## Reading rules")
1353:     assert (
1354:         "read the reviewed files only from the numbered copies named in the manifest"
1355:         in reading
1356:     )
1357:     assert "When `checkout_is_reviewed` is `no`" in reading
1358:     # A caller outside the diff: the agent asks, the lead adds the copy and runs it again.
1359:     ask = "`not_covered` as `needs a copy of <path>`"
1360:     assert ask in reading and ask in _bullet(WAVE2, "**Copies asked for.**")
1361:     assert "never gets more than two agent runs" in WAVE2
1362:     assert "When that spawn is already used" in _bullet(WAVE2, "**Copies asked for.**")
~~~~~

### B25 E `test_wave2_searched_name_never_in_command_text` lines 743-746

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=743-746 -->
~~~~~text
743: def test_wave2_searched_name_never_in_command_text():
744:     rule = _bullet(WAVE2, "3. **The lead's own text searches.**")
745:     assert "never typed into command text" in rule
746:     assert "names file with `-f`" in rule and "Grep tool" in rule
~~~~~

### B26 E `test_posting_path_rule` lines 1008-1011

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1008-1011 -->
~~~~~text
1008: def test_posting_path_rule():
1009:     rule = _bullet(POSTING, "A path enters a command only when it matches")
1010:     assert PATH_PATTERN in rule and "in single quotes" in rule
1011:     assert "listed as not reviewed (`unusual file name`)" in rule
~~~~~

### B27 E `test_wave3_secrets_check_audit_forms_and_lowering` lines 928-957

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=928-957 -->
~~~~~text
928: def test_wave3_secrets_check_audit_forms_and_lowering():
929:     step = WAVE3[WAVE3.index("9. **Secrets check**") : WAVE3.index("**Outcome.**")]
930:     for shape in TOKEN_SHAPES:
931:         assert f"\n   {shape}\n" in step, shape
932:     for needle in (
933:         "With the Grep tool",
934:         "asking for file names only",
935:         "`audit.log` by its own path",
936:         "mask the text with `[REDACTED]` and check again",
937:         "do not post, and the status is `partial`",
938:         "Masking is done by the model, and this check knows these shapes only",
939:     ):
940:         assert needle in step, needle
941:     forms = WAVE3[
942:         WAVE3.index("8. Write `<output-dir>/audit.log`") : WAVE3.index("9. **Secrets")
943:     ]
944:     for word in ("READ", "SEARCH", "PASS", "GROUND", "MERGE", "GRADE"):
945:         assert re.search(rf"^   {word} <", forms, re.M), word
946:     assert (
947:         "The lowering of a finding that only one source made applies only to "
948:         "findings raised in a chunk with two sources"
949:     ) in WAVE3
950:     assert "`source: main | reviewer | both`" in WAVE3
951:     summary = WAVE3[WAVE3.index("<!-- SC:AUGGIE-REVIEW:SUMMARY") :]
952:     assert (
953:         "status: <success|partial|failed>" in summary
954:         and "review_passes: <N>" in summary
955:     )
956:     for place in ("| Output folder |", "| Evidence folder |"):
957:         assert place in WAVE3, place
~~~~~

### B28 E `test_wave2_order_two_sources_and_no_lead_finding` lines 687-698

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=687-698 -->
~~~~~text
687: def test_wave2_order_two_sources_and_no_lead_finding():
688:     assert "the lead saves all its findings first, then the agent runs start" in WAVE2
689:     assert "after the lead has saved the findings of all its passes" in SPAWN
690:     assert (
691:         "A chunk has two sources only when the agent's reply for it is valid "
692:         "and its `not_covered` list is empty."
693:     ) in WAVE2
694:     assert "passes no lead finding" in WAVE2
695:     assert WAVE2.index("4. **Lead passes.**") < WAVE2.index(SPAWN)
696:     assert "before it reads the next chunk" in _bullet(
697:         WAVE2, "`<output-dir>/findings-<chunk>.json`"
698:     )
~~~~~

### B29 E `test_wave3_match_rule_and_step_name` lines 851-868

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=851-868 -->
~~~~~text
851: def test_wave3_match_rule_and_step_name():
852:     assert "3. **File:line validation pass** (non-negotiable):" in WAVE3
853:     rule = _bullet(WAVE3, "**Match rule.**")
854:     for needle in (
855:         "white space collapsed",
856:         "masked parts (`[REDACTED]`) skipped",
857:         "at least one visible, non-blank, unmasked piece of text",
858:     ):
859:         assert needle in rule, needle
860:     assert (
861:         "one correction to the nearest matching occurrence is allowed and logged"
862:         in WAVE3
863:     )
864:     assert (
865:         "On a tie or no match the finding is dropped and logged, never downgraded."
866:         in WAVE3
867:     )
868:     assert "confirm the line is within the diff hunks" in WAVE3
~~~~~

### B30 E `test_wave3_pull_request_lines_checked_in_numbered_copies` lines 844-848

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=844-848 -->
~~~~~text
844: def test_wave3_pull_request_lines_checked_in_numbered_copies():
845:     rule = _bullet(WAVE3, "For a pull request each cited line is checked")
846:     assert "in the numbered copy of the reviewed commit" in rule
847:     assert "never in the checkout" in rule
848:     assert "a cited file with no copy gets one appended first" in rule
~~~~~

### B31 E `test_wave2_depth_rows_and_search_rules` lines 664-684

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=664-684 -->
~~~~~text
664: def test_wave2_depth_rows_and_search_rules():
665:     for row in (
666:         "| `quick` | Find users of the changed names | 3 | Nothing |",
667:         "| `standard` | Find users of the changed names outside the diff and read them | 8 | Nothing |",
668:         "| `deep` | As standard | 12, for the lead and for the agent |",
669:     ):
670:         assert row in WAVE2, row
671:     assert "starting values, not measured ones" in WAVE2
672:     assert "Reading source is never limited by the search allowance." in WAVE2
673:     for rule in (
674:         "- Tool not listed: record `search:absent`",
675:         "- `BRANCH_NOT_FOUND`: one retry with the default branch",
676:         "- A transient error (a timeout or a server error): one retry.",
677:         "- An authentication failure: no retry.",
678:         "- Still failing: record `search:failed` with the first line of the error",
679:         "A result is a lead about pushed code and never proof about the changed code.",
680:         "An empty answer is not proof of absence.",
681:         "local text search",
682:     ):
683:         assert rule in WAVE2, rule
684:     assert SEARCH_TOOL in _bullet(WAVE2, "2. **Code search.**")
~~~~~

### B32 E `test_codegraph_fallback_covers_every_state` lines 1474-1475

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1474-1475 -->
~~~~~text
1474: def test_codegraph_fallback_covers_every_state():
1475:     check_codegraph_fallback(SKILL, AGENT)
~~~~~

### B33 E `test_codegraph_two_conditions_in_skill_and_agent` lines 1470-1471

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1470-1471 -->
~~~~~text
1470: def test_codegraph_two_conditions_in_skill_and_agent():
1471:     check_codegraph_two_conditions(SKILL, AGENT)
~~~~~

### B34 E `test_posting_step` lines 986-1005

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=986-1005 -->
~~~~~text
986: def test_posting_step():
987:     assert "--input <output-dir>/inline-<n>.json" in POSTING
988:     assert "-f body=" not in SKILL
989:     compare = POSTING.index("Compare the head first, before both post commands")
990:     assert compare < POSTING.index("gh pr review <PR>") < POSTING.index("gh api repos/")
991:     assert "--json headRefOid" in _bullet(POSTING, "Compare the head first")
992:     moved = _bullet(POSTING, "When the head moved")
993:     for needle in (
994:         MOVED_LINE,
995:         "as the first line of `REVIEW.md`",
996:         "`partial (pull request moved before posting)`",
997:         "posts only the summary",
998:         "No inline comment is posted then",
999:     ):
1000:         assert needle in moved, needle
1001:     inline = _bullet(POSTING, "Inline comments for each Critical and High finding")
1002:     assert "`commit_id` (the reviewed head commit)" in inline
1003:     assert "only for a finding with `in_diff: true`" in inline
1004:     assert "inside the captured changed ranges" in inline
1005:     assert "With the Write tool" in inline
~~~~~

### B35 C `test_chain_order` lines 69-71

<!-- quote file=tests/commands/test_auggie_review_remediation_chain.py lines=69-71 -->
~~~~~text
69: @pytest.mark.parametrize("name", SURFACES)
70: def test_chain_order(name):
71:     assert _in_order(SURFACES[name](), CHAIN_ORDER), name
~~~~~

### B36 C `test_dispatch_literals` lines 79-90

<!-- quote file=tests/commands/test_auggie_review_remediation_chain.py lines=79-90 -->
~~~~~text
79: def test_dispatch_literals():
80:     step4 = SURFACES["skill step 4"]()
81:     assert "never `--handoff implement`" in step4
82:     assert "never `--handoff implement`" in REF
83:     for literal in (
84:         "Skill sc:workflow-protocol",
85:         "--handoff none",
86:         "/sc:implement <pkg>/<id>.md",
87:         "/sc:reflect --mode post",
88:         "does NOT auto-execute",
89:     ):
90:         assert literal in step4, literal
~~~~~

### B37 E `test_rubric_keeps_its_line_count_and_every_table_row` lines 1264-1267

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=1264-1267 -->
~~~~~text
1264: def test_rubric_keeps_its_line_count_and_every_table_row():
1265:     lines = RUBRIC.splitlines()
1266:     assert len(lines) == RUBRIC_LINES_BEFORE
1267:     assert [ln for ln in lines if ln.startswith("|")] == RUBRIC_TABLE_ROWS_BEFORE
~~~~~

### B38 E `test_skill_evidence_folder` lines 233-245

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=233-245 -->
~~~~~text
233: def test_skill_evidence_folder():
234:     step5 = _bullet(WAVE0, "5. Compute `target_slug`")
235:     for needle in (
236:         "`.dev/evidence/<target-slug>-<YYYYMMDDHHMMSS>/`",
237:         "whatever the output folder is called",
238:         "plain `mkdir`",
239:         "fails when the folder exists",
240:         "`-2`, then `-3`",
241:         "`.dev/evidence/.gitignore` is missing",
242:         "the single line `*`",
243:     ):
244:         assert needle in step5, needle
245:     assert "content_source:" in WAVE0 and "code_search:" in WAVE0
~~~~~

### B39 E `test_copy_block_writes_flat_numbered_copies` lines 505-567

<!-- quote file=tests/commands/test_auggie_review_engine.py lines=505-567 -->
~~~~~text
505: def test_copy_block_writes_flat_numbered_copies(tmp_path):
506:     repo = _repo(tmp_path)
507:     odd = "odd dir/we+ird @name.txt"
508:     (repo / "odd dir").mkdir()
509:     for name, text in (
510:         ("changed.txt", "old\n"),
511:         ("deleted.txt", "gone\n"),
512:         ("before.txt", "same content, long enough to be seen as a rename\n" * 5),
513:         (odd, "odd old\n"),
514:         ("pay$load.txt", "x\n"),
515:     ):
516:         (repo / name).write_text(text)
517:     base = _commit_all(repo, "base")
518:     (repo / "changed.txt").write_text("new\n")
519:     (repo / "added.txt").write_text("added\n")
520:     (repo / "deleted.txt").unlink()
521:     (repo / "before.txt").rename(repo / "after.txt")
522:     (repo / odd).write_text("odd new\n")
523:     (repo / "pay$load.txt").write_text("y\n")
524:     head = _commit_all(repo, "head")
525: 
526:     # The lead's part: paths.tsv from the name-status list, usual names only.
527:     fields = _git(repo, "diff", "--name-status", "-z", base, head).split("\0")[:-1]
528:     rows, i = [], 0
529:     while i < len(fields):
530:         letter = fields[i][0]
531:         path = fields[i + 2] if letter in "RC" else fields[i + 1]
532:         i += 3 if letter in "RC" else 2
533:         if re.fullmatch(r"[A-Za-z0-9._/@+ -]+", path):
534:             rows.append((letter, path))
535:     ev = tmp_path / "evidence"
536:     ev.mkdir()
537:     (ev / "paths.tsv").write_text("".join(f"{s}\t{p}\n" for s, p in rows))
538:     assert ("R", "after.txt") in rows and all(p != "pay$load.txt" for _, p in rows)
539: 
540:     block = (
541:         _copy_block()
542:         .replace("<evidence>", str(ev))
543:         .replace("<head>", head)
544:         .replace("<merge base>", base)
545:     )
546:     before = (_git(repo, "rev-parse", "HEAD"), _git(repo, "ls-files", "-s"))
547:     subprocess.run(
548:         ["bash", "-c", block], cwd=repo, check=True, env={**os.environ, **_GIT_ENV}
549:     )
550:     after = (_git(repo, "rev-parse", "HEAD"), _git(repo, "ls-files", "-s"))
551: 
552:     assert before == after and _git(repo, "status", "--porcelain") == ""
553:     manifest = [ln.split("\t") for ln in (ev / "manifest.tsv").read_text().splitlines()]
554:     assert [m[0] for m in manifest] == [f"{n:04d}.txt" for n in range(1, len(rows) + 1)]
555:     assert sorted(p.name for p in ev.iterdir()) == sorted(
556:         [m[0] for m in manifest] + ["manifest.tsv", "paths.tsv"]
557:     )
558:     by_path = {m[2]: (ev / m[0]).read_text() for m in manifest}
559:     revs = {m[2]: m[1] for m in manifest}
560:     assert by_path == {
561:         "added.txt": "added\n",
562:         "after.txt": "same content, long enough to be seen as a rename\n" * 5,
563:         "changed.txt": "new\n",
564:         "deleted.txt": "gone\n",
565:         odd: "odd new\n",
566:     }
567:     assert revs["deleted.txt"] == base and revs["changed.txt"] == head
~~~~~
