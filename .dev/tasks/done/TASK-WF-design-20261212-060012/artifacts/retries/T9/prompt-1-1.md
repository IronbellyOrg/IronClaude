f2a2f3bdfa7b2a4c32334a368dd70217423655a6
Review one task for spec compliance.

Task brief: ## Task 9: Add tests/commands/test_release_prep_command.py

Depends on: Task 7

Create `tests/commands/test_release_prep_command.py` (new), modelled on `tests/commands/test_closeout_command.py` (its tests: frontmatter fields, options table, STOP rules before Activation, line cap, Activation names the skill, no Unattended section, no source tree path, boundaries equal to the skill's Will Do and Will Not Do). Keep only the pins that apply to release-prep: frontmatter (`name`, `argument-hint`, no `model:`); the options table lists exactly `[X.Y.Z]` and `--pr`; `## STOP rules` before `## Activation`; at most 70 lines; the Activation section names `Skill sc:release-prep-protocol` and both skill paths; no `## Unattended mode` heading; the "never a worker" sentence is present; no `src/superclaude/` path; the Will and Will Not bullets match the skill's. Do not copy the closeout plugin-mirror test: this command has no plugin mirror.

Acceptance criteria (ids added by the orchestrator):
T9.AC1: `uv run pytest tests/commands/test_release_prep_command.py -v` passes.
T9.AC2: Removing the `## STOP rules` heading, or adding a `## Unattended mode` heading, makes a test fail.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: f2a2f3bdfa7b2a4c32334a368dd70217423655a6
Diff against the start snapshot: === new untracked file: tests/commands/test_release_prep_command.py (full contents) ===
     1	"""Pins for the /sc:release-prep command file, cut from the closeout command pins."""
     2	
     3	import re
     4	from pathlib import Path
     5	
     6	ROOT = Path(__file__).resolve().parents[2]
     7	COMMAND = ROOT / "src" / "superclaude" / "commands" / "release-prep.md"
     8	SKILL = (
     9	    ROOT / "src" / "superclaude" / "skills" / "sc-release-prep-protocol" / "SKILL.md"
    10	)
    11	TEXT = COMMAND.read_text(encoding="utf-8")
    12	SKILL_TEXT = SKILL.read_text(encoding="utf-8")
    13	
    14	
    15	def section(text: str, name: str) -> str:
    16	    found = re.search(
    17	        rf"^## {re.escape(name)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M
    18	    )
    19	    assert found, f"no section {name}"
    20	    return found.group(1)
    21	
    22	
    23	def frontmatter() -> dict:
    24	    head = TEXT.split("---\n", 2)[1]
    25	    return {
    26	        key.strip(): val.strip()
    27	        for key, _, val in (ln.partition(":") for ln in head.splitlines() if ":" in ln)
    28	    }
    29	
    30	
    31	def bullets(block: str) -> list[str]:
    32	    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]
    33	
    34	
    35	def test_frontmatter_fields():
    36	    fields = frontmatter()
    37	    assert fields["name"] == "release-prep"
    38	    assert fields["version"] and fields["description"]
    39	    assert fields["category"] == "workflow" and fields["complexity"]
    40	    assert "mcp-servers" in fields and "personas" in fields
    41	    assert fields["argument-hint"] == '"[X.Y.Z] [--pr <n>]"'
    42	
    43	
    44	def test_no_model_key_because_an_alias_only_policy_applies():
    45	    assert "model" not in frontmatter()
    46	
    47	
    48	def test_options_table_lists_exactly_the_two_arguments():
    49	    rows = [ln for ln in section(TEXT, "Options").splitlines() if ln.startswith("| `")]
    50	    assert [row.split("|")[1].strip() for row in rows] == ["`[X.Y.Z]`", "`--pr <n>`"]
    51	
    52	
    53	def test_stop_rules_come_before_activation():
    54	    assert TEXT.index("## STOP rules") < TEXT.index("## Activation")
    55	    stop = section(TEXT, "STOP rules")
    56	    for case in (
    57	        "leading `v`",
    58	        "`--pr` with no version",
    59	        "unknown flag",
    60	        "flag with no value",
    61	        "repeated flag",
    62	    ):
    63	        assert case in stop
    64	
    65	
    66	def test_command_is_at_most_70_lines():
    67	    assert len(TEXT.splitlines()) <= 70
    68	
    69	
    70	def test_activation_names_the_skill_and_both_copies():
    71	    activation = section(TEXT, "Activation")
    72	    assert "> Skill sc:release-prep-protocol" in activation
    73	    assert "~/.claude/skills/sc-release-prep-protocol/SKILL.md" in activation
    74	    assert ".claude/skills/sc-release-prep-protocol/SKILL.md" in activation.replace(
    75	        "~/", ""
    76	    )
    77	    assert "MANDATORY" in activation
    78	
    79	
    80	def test_no_unattended_mode_section():
    81	    assert "## Unattended mode" not in TEXT and "--unattended" not in TEXT
    82	
    83	
    84	def test_the_command_says_it_is_never_a_worker():
    85	    assert "never a worker" in TEXT
    86	
    87	
    88	def test_no_source_tree_path():
    89	    assert "src/superclaude/" not in TEXT
    90	
    91	
    92	def test_boundaries_match_the_skill_will_do_and_will_not_do():
    93	    boundaries = section(TEXT, "Boundaries")
    94	    will, will_not = boundaries.split("**Will Not:**")
    95	    assert bullets(will) == bullets(section(SKILL_TEXT, "Will Do"))
    96	    assert bullets(will_not) == bullets(section(SKILL_TEXT, "Will Not Do"))
    97	
    98	
    99	def test_related_commands_say_release_split_is_not_this_command():
   100	    related = section(TEXT, "Related Commands")
   101	    assert "/sc:release-testing" in related and "/sc:post-release" in related
   102	    assert "/sc:release-split" in related and "not this command" in related
   103	
   104	
   105	def test_no_em_or_en_dash():
   106	    assert "—" not in TEXT and "–" not in TEXT
=== untracked file src/superclaude/commands/release-prep.md: diff of the start snapshot (a/) against the file now (b/) ===
diff --git aa/src/superclaude/commands/release-prep.md b/b/src/superclaude/commands/release-prep.md
index 1f03211fa..a2000836b 100644
--- aa/b/src/superclaude/commands/release-prep.md
+++ b/b/src/superclaude/commands/release-prep.md
@@ -42,7 +42,7 @@ One line, printed last and also after a stop: `RELEASE_PREP <WORD> ... next: <te
 ## Boundaries
 **Will:**
 - Read the state before any write and print the script's last line.
-- Edit the five prep paths and nothing else.
+- Edit the five paths and nothing else.
 - Run the check before it stages and commits.
 - Open the prep pull request only through pr-submit.
 - Stop at the owner's hand merge.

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
