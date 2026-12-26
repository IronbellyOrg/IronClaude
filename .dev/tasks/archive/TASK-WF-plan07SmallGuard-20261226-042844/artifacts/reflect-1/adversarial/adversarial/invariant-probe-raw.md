Checked with no finding: counts (7 failing, 5 passing, len(urls) of 1 and 2); a relative link, "..", a project reached through a link, a missing .claude and a linked .claude in the helper; the autouse HOME fixture against the existing tests and conftest.py; no shipped agent or template file name holds "differ". Nothing was run or edited.

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: The four scaffold cases prove that the helper follows links one at a time, including relative links and chains of links.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Plan line 38 links point straight into .claude/ (the fixtures will most naturally use full paths). A wrong helper that reads each link only once, or mishandles relative links, passes all four. It still writes through project-guidance -> ../alias -> ../.claude/skills/x when x links out. Change: "Case linked-skill: `project-guidance` is a relative link `../alias`, and `.dev/alias` is a relative link `../.claude/skills/x`."

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: The refusal also holds with --force over an existing user file, which is the data loss that made this repair a safety blocker.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: No case on plan line 38 uses --force or has an existing target. A build that checks only missing targets passes all four, then replaces the user's SKILL.md (init_lite.py:276-278; line 204 promises protection under every flag). Change: "In linked-skill, `shared-x/SKILL.md` holds user text and the run adds `--force`; its bytes are unchanged and `refs` is not created (this replaces the neither-file-exists and empty-folder assertions for this case)."

ID: INV-003
CATEGORY: collection_boundaries
ASSUMPTION: An exact note list with one edited file proves that every differing kept file is named.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The victim is the first file in sorted order (test_install_keep.py:388, :427), and the installers skip files in that same order. A build that names only the first skipped file, once any file differs, passes. So does a count of all skipped files. Plan line 15 requires every differing file. Change: "When `row.kept_note`, also edit `row.victims(target)[-1]`; the note list is exactly the two keys in order, and the message holds `⚠️  2 kept`."

ID: INV-004
CATEGORY: state_variables
ASSUMPTION: The repaired reuse test proves that both links are set again.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The ~/.local/bin link is the user's in every call, so only `current` is ever restored (install_codegraph.py:251-264). A build that repoints only `current` passes, but never repairs the command link after a stopped upgrade. Source line 26 requires both. Change line 42: "Last, delete `~/.local/bin/codegraph` and call again: `len(urls)` is still 1 and that link points at the version folder's `bin/codegraph`."

ID: INV-005
CATEGORY: state_variables
ASSUMPTION: The third call proves that `fresh` (the mark that keeps the previous version one more run) is otherwise left as it is.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The test only shows that false stays false. A build that writes `fresh = not complete_as_read` passes all three calls. It clears a true mark, so the old version is deleted one run early (install_codegraph.py:377-380). Change: "Then set `fresh` true, with `complete` true, and call again: `fresh` is still true."

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The new check runs only when --scaffold is given.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 64 says so, but no test runs without --scaffold on a linked project. A build that checks every run passes all tests and makes the plain audit refuse. Change line 38: "In case project-guidance, after the assertions, a run without `--scaffold` exits 0 and writes the report."

ID: INV-007
CATEGORY: sufficiency_challenge
ASSUMPTION: A record of files and bytes under .claude/ shows that a refused run wrote nothing.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan lines 38 and 73. A build that creates the target folders first and then refuses leaves an empty .claude/skills/refs, which a file-only record cannot see. The report-file assertion does not catch it. Change line 38: "records every file and folder under `.claude/` and the bytes of each file".

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: A link loop is refused cleanly by the helper's 40-hop limit.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: On Python 3.10 to 3.12 the older check runs first, and resolve() (init_lite.py:206) should raise on a loop, so the user sees a traceback, not the refusal. It happens before any write, so it fails safely. No change needed.

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The test inputs pass every gate, and the seven named tests really fail on today's code.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Scaffold: no target exists, so init_lite.py:276 skips nothing, including the dangling README link. Reuse: the user's stub prints 1.5.0, so :273-278 falls through; the folder is listed, so :296 is skipped; `current` is deleted and recreated at :255-263; the user's link is left alone at :258-260. Today's code downloads twice. Notes: agents and templates print no "differ" today.

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: The helper and the earlier refusal do not break the existing scaffold tests.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: A plain-file `refs` is not a link and not under .claude/, so test_scaffold_partial_failure_prints_written_file (test_init_lite.py:238-261) still ends in FileExistsError. The rerun and --force tests (:302-353) use no links.

ID: INV-011
CATEGORY: count_divergence
ASSUMPTION: The new note-list assertion keeps the core case passing before and after the change.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The core header is one line (install_core.py:117-121). The next block starts with a blank line (:140), which ends the list. Only the edited file differs on a fresh install.

ID: INV-012
CATEGORY: guard_conditions
ASSUMPTION: --output and the report write open no new hole beside the stated limits.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The scaffold check runs before init_lite.py:354, and the report keeps its own check (:247). The linked-file limit of the report write is already listed as a follow-up outside this plan.

ID: INV-013
CATEGORY: sufficiency_challenge
ASSUMPTION: The reworded "writes only under tmp_path, no real home reads" criterion can be met by a right build.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The wording allows reading shipped and repository files, which sit under the real home here. The HOME fixtures and the command prefix (plan line 22) keep installer defaults away from the real ~/.claude.
