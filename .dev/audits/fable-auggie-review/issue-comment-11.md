**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 11 of 17. The auggie pass did not run.**

### src-python L95. CI poller does not check --pr, so a bad value ends without the promised JSON line
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:36` (error-handling)
- Evidence:
```bash
--pr) PR="${2:-}"; shift 2 ;;
```
- Why: The sibling scripts require a positive integer. Here a value such as `None` reaches `jq --argjson pr "$PR"` at line 77 after `gh pr view` fails; jq rejects it and `set -e` ends the script with a non-zero status and no output, although the header promises exit 0 and one JSON line for every completed poll. `--pr` as the last argument makes `shift 2` fail the same silent way.
- Fix: Validate PR with the same `^[1-9][0-9]*$` test as poll-augment-review.sh line 18 and exit 2 with a message.
- Orchestrator check: poll-ci-checks.sh:36 takes --pr with no format check; a non-numeric value reaches `jq --argjson pr` at line 77 after gh pr view returns nothing, and under set -e (line 26) the script ends non-zero with no JSON line, against the header at line 18. poll-augment-review.sh and reply-resolve-thread.sh:46 do check the value.

### src-python L96. The merge probe can read a stale base when origin's fetch rule does not cover the base branch
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh:140` (correctness)
- Evidence:
```bash
if ! git_blocking fetch --no-tags origin "$BASE" >/dev/null 2>"$TMP/fetch.err"; then
```
- Why: git fetch origin <branch> updates refs/remotes/origin/<branch> only when the remote's configured fetch rule covers that branch. In a single-branch clone or one with a narrowed fetch rule the fetch succeeds but the tracking ref stays missing (the probe then fails safely) or stays at an old commit, and the probe reports clean or conflicting against that old base tip. resolve.py of this chunk passes an explicit mapping for exactly this reason.
- Fix: Fetch with an explicit mapping, +refs/heads/$BASE:refs/remotes/origin/$BASE, or resolve the base tip from FETCH_HEAD.
- Orchestrator check: probe-merge.sh:140-145 fetches 'origin $BASE' with no explicit mapping and then reads refs/remotes/origin/$BASE, whereas resolve.py:235-237 passes +refs/heads/<branch>:refs/remotes/origin/<branch>. A missing tracking ref fails safely at line 145; the stale case needs a clone whose fetch rule no longer covers a base branch it once fetched, which is rare.

### src-python L97. A retry after a failed resolve posts the reply a second time
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh:131` (correctness)
- Evidence:
```bash
gh api --method POST "repos/${REPO}/pulls/${PR}/comments/${COMMENT_ID}/replies" \
```
- Why: The only repeat guard is 'thread already resolved' (line 124). When the reply is posted and the resolve call then fails (exit 3 at line 144), the thread is still open, so the next run posts the same reply again. The header presents the script as safe to repeat.
- Fix: Before posting, look for an existing reply by the current login with the same body on that thread (the thread query can return the last comments), or add a resolve-only mode for the retry.
- Orchestrator check: reply-resolve-thread.sh:124 skips only a thread that is already resolved; the reply is posted at line 131 and a failed resolve exits 3 at line 144 with the thread still open, so a second run posts the reply again. The header (lines 8-9) claims only the already-resolved skip, so 'presented as safe to repeat' is a little stronger than the text.

### src-python L98. Review scripts fall back to gh's default repository, which for a fork can be the parent
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh:50` (api-contract)
- Evidence:
```bash
[ -n "$REPO" ] || REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || true)"
```
- Why: When --repo is not passed and `git remote get-url origin` gives nothing (the remote has another name, or the script runs from another checkout), the repository comes from a bare `gh repo view`, which uses gh's default and for a fork can resolve to the parent. This script then posts a comment there, and reply-resolve-thread.sh posts a reply and resolves a thread. The headers of these scripts say the target is never the upstream parent, and the project rule forbids a gh call that does not name the repository. The value from the sed at line 49 is also never checked to be owner/name.
- Fix: Remove the `gh repo view` fallback in the scripts that write (fail with exit 2 and ask for --repo), and check REPO against `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`.
- Orchestrator check: retrigger-review.sh:50, reply-resolve-thread.sh:57, set-draft-state.sh:78, poll-ci-checks.sh:48 and poll-augment-review.sh:22 all fall back to a bare `gh repo view` with no repository named, and the value from the sed on the line before is never checked. Lowered from medium: the fallback runs only when --repo is absent and the origin remote gives nothing, and which repository gh then picks is gh behaviour not shown in the repository.

### src-python L99. release.sh wait has no upper time bound and loops silently on an empty answer
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-protocol/scripts/release.sh:679` (error-handling)
- Evidence:
```bash
while :; do
```
- Why: The loop ends only on MERGED, an approved OPEN, CLOSED or NONE, or four named UNKNOWN reasons. If branch-landed.sh prints nothing (it fails to start, its stderr is discarded), prints another word, or the gh review read fails every time, no case matches and the script sleeps and reads again for ever without printing a line. An agent that started it sees only a hung command.
- Fix: Add a maximum wait (an environment setting with a default) that ends with a fail line, and count consecutive unreadable answers so that a helper that never answers ends the wait with why=wait_unreadable.
- Orchestrator check: release.sh:679-705: the loop returns only on MERGED, an approved OPEN, CLOSED, NONE or four named UNKNOWN reasons; an empty answer (stderr is discarded at 680), another word, or a gh review read that fails every time matches nothing and the script sleeps and reads again with no bound and no output.

### src-python L100. The merge-back step does not check that the pull request comes from this repository
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-protocol/scripts/release.sh:943` (security)
- Evidence:
```bash
list=$(gh pr list --repo "$REPO" --state open --base "$DEV" --head "$REL" --limit 20 \
```
- Why: cmd_merge reads isCrossRepository and stops on a pull request from another repository (line 770), but cmd_back, which makes the same pinned merge into the development branch, does not ask for that field. The --head filter of gh matches a branch name only, so a pull request from a fork whose branch has the release branch's name is listed here; if it is the only open one, approved and green, back merges it. cmd_state (line 300) and cmd_open (line 604) have the same gap, where such a pull request is reported as the release pull request or blocks the step as 'not exactly one'.
- Fix: Add isCrossRepository to the three gh pr list calls, drop cross-repository entries before counting, and in cmd_back also require the head commit to equal the tip of origin's release branch.
- Orchestrator check: release.sh:943-959 (cmd_back) asks only number, headRefOid, isDraft, reviewDecision and merges the single listed pull request, while cmd_merge at 759-770 also reads isCrossRepository and stops on it; lines 300-301 and 604 lack the field too. Lowered to low: that gh's --head filter lists a fork branch of the same name is gh behaviour not shown in the repository, and the pull request must still be approved and pass the checks at 953-958 before the merge.

### src-python L101. The list of dispatch runs is up to ten minutes old when it is used to rule out and to identify a build
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:222` (concurrency)
- Evidence:
```bash
BASELINE_IDS=$(jq -c '[.[].databaseId]' <<<"$LIST_DISPATCH")
```
- Why: LIST_DISPATCH is read once in cmd_run before scan_runs, which may then read run logs for up to SCAN_BOUND (600 seconds). check_in_flight and the baseline of identify_run both use that old list, so a dispatch another session started during the scan is not seen as in flight (a second build is started, which the in-flight check exists to prevent) and, when the dispatch output carries no run link, it can be taken as 'the run this dispatch created'. The later version check fails closed (uncertain), but the build this call really started is then left unwatched.
- Fix: Read the dispatch list again right before check_in_flight and take the baseline from that fresh read.
- Orchestrator check: build-template.sh:336-339 reads LIST_DISPATCH once before scan_runs, which may run up to SCAN_BOUND=600 seconds (58, 163); check_in_flight (194) and the baseline at 222 use that old list. The 'taken as this dispatch's run' case needs the other session's run to be listed before this call's own run; when both are listed identify_run ends uncertain run_ambiguous (257-259), and the version check at 315-318 fails closed.

### src-python L102. file-tests.sh header describes two different row expansions; the code does only one
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:77` (docs)
- Evidence:
```bash
#   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
```
- Why: Lines 70 to 72 say a group row becomes ONE row holding its Tier A, B and C entries, and that is what expand_rows in common.sh does. Lines 77 to 80 still say the row is split into Gnn and a second row GnnC, and the sentence at lines 72 to 73 breaks off in the middle ('taken as it is, with' followed by the fast-parent paragraph). The comment of select_rows in common.sh repeats the old form ('a Gnn goes with its GnnC row'). An agent that reads the header expects GnnC issues that are never filed.
- Fix: Delete the second Expansion paragraph, repair the cut-off sentence, and correct the select_rows comment in common.sh.
- Orchestrator check: file-tests.sh:70-72 says a group row becomes one row with its Tier A, B and C entries and the sentence breaks off at 'taken as it is, with'; lines 77-80 still describe a second GnnC row. common.sh:438-450 (expand_rows) appends one row per group, and the select_rows comment at common.sh:473 still says 'a Gnn goes with its GnnC row'.

### src-python L103. live-session.sh passes unchecked values that can be read as options by coder and orca
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:82` (security)
- Evidence:
```bash
} | coder ssh --wait yes "$WS" -- bash -s 2>&1)
```
- Why: This script has its own flag reader and checks only --head, --environment, --file and --path-first. The values of --workspace and --version reach coder ssh (line 82) and coder update (line 94) as plain arguments, and --folder and --terminal are passed on unchecked in the same way, so a value that starts with a dash is taken as an option of those programs. The shared reader in common.sh exists to prevent exactly this ('no later git or gh call can see an option-shaped or odd-looking value') but is not used here.
- Fix: Refuse a workspace, version, folder or terminal value that starts with a dash or holds a control character, and give the workspace and version the same plain-name pattern as --environment.
- Orchestrator check: live-session.sh:48-63 has its own flag reader and checks only --head, --environment, --file and --path-first; $WS is a bare argument of coder ssh (82, 87), coder update (94) and coder port-forward (108). The finding overstates the rest: --version (94), --folder (197, 200, 203) and --terminal (176, 213) are passed as the value of a named option, not as bare arguments, and --terminal must already be a handle in the run file (214, 228).

### src-python L104. live-session.sh holds a site-specific file path and port although its header says it holds none
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:87` (docs)
- Evidence:
```bash
installed() { coder ssh --wait yes "$WS" -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance" </dev/null 2>/dev/null | tr -d '[:space:]'; }
```
- Why: The header states that no workspace, environment or repository name is held in the script, but the installed commit is read from /etc/aidev02/ironclaude-provenance and the port forward goes to the fixed remote port 6768 (line 108). On a workspace built from another template the file is absent, the read is empty, and ready updates the workspace and then ends not_ready commit_differs after the full wait, with no hint that the path is the cause.
- Fix: Take the provenance file path and the server port as arguments or skill parameters like the other values, or state both in the header and name the missing file in the not_ready line.
- Orchestrator check: live-session.sh:4-5 says no workspace, environment or repository name is held, yet line 87 reads /etc/aidev02/ironclaude-provenance and lines 105 and 108 use the fixed remote port 6768. With the file absent installed() is empty, so ready runs coder update (94) and ends not_ready commit_differs after READY_BOUND (97); the line does print installed=unreadable, which is a weak hint the finding does not mention.

### src-python L105. setup saves the sourced environment file's variables into a file under /tmp with default permissions
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:126` (security)
- Evidence:
```bash
__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0; : >"$__rt_env.tmp" || __rt_bad env
```
- Why: The snapshot of variables is taken before the --source file is read (run_block prints the snapshot line, then the source line, then the block), so every variable the environment file sets counts as changed and is written to /tmp/<folder>.rt-env, and every exported one also into <folder>/.claude/settings.local.json. If that file carries keys or tokens they now sit in /tmp with the default file mode, readable by any other account on the workspace. The comment above says only what differs from the snapshot taken before the block is saved, which reads as if the sourced file were excluded. The .tmp name is fixed as well, so it follows a link another account placed there.
- Fix: Take the snapshot after the source line (or state that sourced values are saved on purpose), set umask 077 before the save step, and create the temporary file with mktemp next to its target.
- Orchestrator check: live-session.sh:77-81 sends the snapshot line first, then '. <source>', then the block, so variables set by the sourced file differ from the snapshot (148-150) and are written by the save step (126-138) to /tmp/<folder>.rt-env with no umask set and a fixed .tmp name; exported ones also go to settings.local.json (139-142). That the sourced file carries secrets, and that another account exists on the workspace, are assumptions the code does not show.

### src-python L106. The review report with its ledger is rewritten in place, not atomically
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:185` (data-integrity)
- Evidence:
```python
pathlib.Path(report_path).write_text(text, encoding="utf-8")
```
- Why: Every subcommand that records something (begin, seal, apply-grades, apply-audit, finalize) reads the whole report, changes it in memory and writes it back over the same file. A kill, a full disk or a tool timeout during the write leaves a cut-off file: the reviewer's prose and the sealed ledger are lost, and the tamper chain cannot be rebuilt. The other state writers of this chunk (remediate.py _write_atomic, resolve.py _write_text) write a temporary file and rename it.
- Fix: Write to a new temporary file in the same folder and os.replace it over the report.
- Orchestrator check: stoprule.py:180-185 writes the whole report with Path.write_text over the same file, and every recording step goes through it (append_records 188-199, begin 487, finalize 1580), while remediate.py:376-380 and resolve.py:672-683 write a temporary file and os.replace it. Lowered to low: the file is small, the window is tiny and the loss is one local review report, not shared or persisted data.

### src-python L107. A negative evidence line number makes almost the whole file the search window
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:282` (correctness)
- Evidence:
```python
window = "\n".join(file_lines[max(0, line - 4) : line + 3])
```
- Why: The evidence check is meant to find the quoted text within three lines of the stated line. The line value is only checked to be an integer, so a reviewer entry with line -5 gives the slice [0:-2], which is the whole file except its last two lines, and the text is marked verified wherever it sits. A value of true (a bool is an int) is accepted as well. The entry is model-written, so the locality rule can be bypassed by accident or on purpose.
- Fix: Refuse an evidence line that is a bool, below 1 or above the number of lines of the file (issue evidence-malformed) before building the window.
- Orchestrator check: stoprule.py:266-272 checks only isinstance(line, int) and line 282 slices file_lines[max(0, line - 4) : line + 3]; line -5 gives [0:-2], nearly the whole file, and True passes as an int. Lowered to low: the text must still be in the named file and the only effect is the 'verified' tag shown to the grader.

### src-python L108. begin reads the prior report's final records without the tamper check
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:431` (correctness)
- Evidence:
```python
check_prior_verdict(prior_text, prior_records)
```
- Why: On a re-review the only test of the prior report is that its last line equals the verdict recomputed from the records without the final and verdict records. The frozen prior findings are then taken from those very final records (prior_state), and neither the seal hash nor the chain links are verified here. A final record whose status was edited from confirmed to minor after the review is no longer a prior the next review must answer, and begin does not notice; only a separate check call would.
- Fix: Run the same verification as cmd_check on the prior report inside begin (or at least recompute final_records from the core records and compare) and stop with exit 6 on a difference.
- Orchestrator check: stoprule.py:430-431 and 1591-1599: begin only recomputes the verdict from the records without final and verdict and compares the last line; prior_state (371-385) then reads the frozen priors from the final records, and no seal hash, chain link or final-record recomputation is done in begin. Only cmd_check (1616-1629, 1716-1729) does those checks.

### src-python L109. remediate.py header says every subcommand but route takes --root; mark and complexity do not
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:4` (docs)
- Evidence:
```python
Subcommands (all but ``route`` take ``--root <checkout>``; failures print
```
- Why: mark (line 2398), medium-ids (line 2420) and complexity (line 2430) are registered with root=False, so a call that follows the header and passes --root to mark ends with an argparse usage error (exit 2), not with an E-REMEDIATE line and exit 1 as the header promises. The complexity subcommand is not in the header's list at all. mark also checks neither the package id nor its place under .dev/tasks/to-do, unlike the subcommands that go through _validate_package.
- Fix: Correct the header (name mark and complexity as taking --package and no --root, and list complexity), or accept --root on all three for a uniform call form.
- Orchestrator check: remediate.py:4 says all subcommands but route take --root, but mark (2383-2399) and complexity (2430) are added with root=False (medium-ids too, which the header does state at line 16), and complexity is missing from the list at lines 7-19; --root on these ends in argparse's own usage error. mark (961-979) checks only that the folder or contract is real, not the package id or its place, unlike _validate_package (824-856).

### src-python L110. Architecture lint silently passes files it cannot read or parse
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/tools/arch_lint.py:138` (error-handling)
- Evidence:
```python
except SyntaxError:
```
- Why: A file with a syntax error or an encoding problem returns an empty violation list, so the tool prints PASS for a file it never checked. A lint that exists to fail the build should not report success for unscanned input.
- Fix: Report the unreadable file on stderr and exit 2 (the documented invocation-error code).
- Orchestrator check: src/superclaude/tools/arch_lint.py:129-139 returns an empty list for an unreadable or unparsable file, and line 291 then prints PASS.

### src-python L111. Architecture lint misses function redefinitions, tuple targets and the entity-family patterns it claims to own
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/tools/arch_lint.py:214` (api-contract)
- Evidence:
```python
if isinstance(node, ast.ClassDef) and node.name in canonical_names:
```
- Why: Canonical names come from __all__, which includes the function roadmap_ids_pattern, but only assignments and class definitions are checked, so `def roadmap_ids_pattern` elsewhere is not flagged; a tuple target (`ID_PATTERNS, x = ...`) is not a Name node and is skipped too. Rule 2 compares literals only with ID_PATTERNS bodies, while the contracts module says ROADMAP_ENTITY_ID_FAMILIES is 'the single owner' of its bodies. The docstring's list of canonical names is also out of date, and the Makefile scans only src/superclaude/cli/, not 'every module'.
- Fix: Add FunctionDef and tuple-target handling, include the entity-family bodies in Rule 2, and correct the docstrings to the real scan scope.
- Orchestrator check: src/superclaude/tools/arch_lint.py:165-172 and 214 check only Name targets and class definitions, though __all__ (src/superclaude/contracts/__init__.py:295-306) includes the function roadmap_ids_pattern; lines 89-90 take literal bodies from ID_PATTERNS only, and Makefile:522 scans only src/superclaude/cli/. The docstring name list at lines 10-12 is out of date.

### src-python N1. Unreachable invariant guard in the severity router
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/pr_submit/severity_router.py:219` (dead-code)
- Evidence:
```python
if decision == "--depth quick --fix":
```
- Why: decision is assigned one of three module constants a few lines above, none of which is that string, so the raise can never run. It reads as a safety check but checks nothing.
- Fix: Remove it; the existing tests on route() already pin the three outputs.
- Orchestrator check: src/superclaude/pr_submit/severity_router.py:211-216 assigns one of the three constants defined at lines 56-58, none equal to the string tested at 219, so the raise at 220 cannot run.

### src-python N2. Scripts README describes a sync rule and file list that no longer match
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/scripts/README.md:12` (docs)
- Evidence:
```markdown
These scripts are copies from `plugins/superclaude/scripts/` for package distribution.
```
- Why: The folder also holds ic, which the README does not list and which has no copy in the plugin folder, so 'both locations must stay in sync' is already false. The closing line speaks of a future v5.0 while the package is at 6.5.0.
- Fix: List ic, state which folder is the source, and drop the v5.0 sentence.
- Orchestrator check: src/superclaude/scripts/README.md:7-8 lists two files and line 12 calls them copies of the plugin folder, but src/superclaude/scripts/ic exists with no copy under plugins/superclaude/scripts; line 20 speaks of a future v5.0.

### src-python N3. The usage line leaves out the precedent step, and the evidence step computes a value it never uses
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1790` (docs)
- Evidence:
```bash
[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|task|terminal|check (see the header of this file)"
```
- Why: The dispatcher on line 1796 accepts 'precedent' but the usage text does not list it. Lines 1389 and 1390 count the '## ' lines of the evidence file into 'cut' and then discard it.
- Fix: Add precedent to the usage text and delete lines 1389 and 1390.
- Orchestrator check: settle.sh:1790 lists issue|audit|evidence|task|terminal|check while line 1796 also accepts precedent; lines 1389-1390 count the '## ' lines into cut and discard it with ': "$cut"'.

### src-python N4. texts --prepare overwrites a text file that was already filled in
- Severity: **nit** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:537` (data-integrity)
- Evidence:
```python
_put(run / "texts.md", items_lib.make_stub(items))
```
- Why: Running texts --prepare a second time (for example on a resume that starts one step too early) replaces texts.md with a fresh stub without looking at what is there, so every what-and-why text and acceptance line already written, and already checked, is lost with no copy.
- Fix: Keep the filled blocks whose item key is still wanted, or refuse to overwrite a file that no longer holds only fill markers unless a flag says so.
- Orchestrator check: iterclick.py:535-540 writes a fresh stub over texts.md without looking at it. Lowered to nit: this is stated behaviour, refs/texts.md:7 says that running --prepare again starts the file over, and the step is set back to derive so the text must be checked again.

### src-python N5. A cut title can be 111 characters long, one more than the stated limit
- Severity: **nit** (reviewer grade nit; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py:32` (correctness)
- Evidence:
```python
return (head[:space] if space > 0 else head).rstrip() + "..."
```
- Why: The text is cut to 108 characters and three dots are added. When the first 108 characters hold no space the result is 111 characters, although the docstring says the title is cut to 110.
- Fix: Cut to TITLE_LIMIT - 3 before adding the dots.
- Orchestrator check: clickup plan.py:30-32 cuts to 108 characters and adds three dots; with no space in those 108 characters the result is 111, one over the 110 of the docstring at line 26 and TITLE_LIMIT at line 17.

### src-python: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)
- **Several helpers leave their documented exit codes when an unexpected exception type is raised** (api-contract, reviewer grade low): vcs.py documents exit 0, 64 and 69 but catches only LookupFailed and OSError, so ForbiddenArgv ends in a traceback with exit 1. models.py says refresh never fails but converts arguments unguarded. archive_workspace.py catches ArchiveError and OSError, so a ledger or plan that is not UTF-8 (UnicodeDecodeError) prints a traceback instead of an E-ARCHIVE code. Agents that branch on the exit code or on the first word of the output get a case their protocol text does not list. Fix: Give each entry point one last 'except Exception' that prints the helper's own failure line and returns its documented failure code. Files: `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`
- **The same origin-remote parse is written twice and accepts only three plain URL forms** (architecture, reviewer grade low): branch-landed.sh lines 90 to 100 and settle.sh lines 133 to 142 hold the same code. An origin URL with credentials in it (https://<user>@github.com/...), a trailing slash or an ssh host alias is answered with no_origin, so the whole closeout stops in workspaces whose remote is set that way. The two copies can drift apart. Fix: Move the parse into one sourced file and also strip a user part and a trailing slash. Files: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`
- **The ledger line patterns exist in two files and are kept equal by a test, not by one definition** (coupling, reviewer grade low): vcs_plan.py copies nine regular expressions from archive_workspace.py (its lines 231 to 264 say so) while unattended_report.py loads the same patterns from the sibling file by path. The copies are in different skills, so an install that updates one skill but not the other reads the same ledger with two grammars. The three readers also differ on purpose in how strict they are (the last line only, every line, every line plus header position), which is easy to miss. Fix: Keep the parity test, and state the strictness difference in one place that all three files point to. Files: `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`, `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`
- **Six different ways to replace a state file, three of them not atomic** (data-integrity, reviewer grade low): issue_allowed_files, issue_criteria, precedent_lookup, orca_worktree and jev_trial each have their own mkstemp-plus-rename helper (with three different rules for the file mode); estimate_lookup uses a fixed scratch name; estimate_filter writes the active-run pointer that a guard hook reads with a plain `write_bytes` (line 512), and merge_related_issues (207), build_shortlist (139 to 143), fetch_candidates (183), issue_prepare (1482) and eval_allowed_files (`write_json`, the manifest and `gold.json` included) write in place, so a crash or a second run leaves a half-written file. build_shortlist also deletes the old group files (line 134) before it looks the flagged numbers up, so a KeyError there leaves the folder without groups. Fix: Keep one small atomic-write helper (mkstemp in the target folder, copy the old mode, os.replace) and use it in every script; the scripts are standard library only, so the helper can be a sibling module imported the way jev_trial imports its siblings. Files: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`, `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py`, `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`, `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`, `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`
- **The repository argument is checked by six different patterns, and by none in two scripts** (security, reviewer grade low): Every script takes the repository from `--repo` and none falls back to the GitHub CLI's default, which is right. But `issue_criteria.py extract --repo` passes the value to `gh issue view --repo` unchecked (a `HOST/OWNER/REPO` value reaches another host), and the patterns of fetch_candidates, find_related_comment, precedent_lookup and clickup_claim accept `.` and `..` as owner or name (`../..` matches), which then stand in an API path such as `repos/<repo>/issues`. Only origin_repo.py rejects those two names and only issue_prepare.py uses GitHub's real name rules. The normal flow feeds these scripts from origin_repo.py, so this is a second line of defence that is uneven, not an open hole. Fix: Use one pattern (the one of issue_prepare.py) in every script, issue_criteria.py included. Files: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`, `src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py`, `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py`, `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py`
- **Three scripts start git or gh with no timeout** (error-handling, reviewer grade low): `issue_criteria._fetch_body` (line 492), `origin_repo.read_origin` (line 159), `jev_trial.store_dir` (line 285) and `eval_allowed_files.extract_checkout` (line 984) call subprocess with no timeout, so a `gh` that waits for a sign-in or a hanging network read blocks the claim until the Bash tool gives up; `store_dir` also lets a missing `git` raise. The other scripts of the folder all set a timeout and map it to a failed result. Fix: Add a timeout and treat its expiry as the same failure as a non-zero exit. Files: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py`, `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`
- **The constants block of refs/estimate.md is found by three different parsers** (architecture, reviewer grade low): `estimate_filter.registry_from_constants` (lines 446 to 468) and `estimate_lookup.read_registry_path` (557 to 579) use a regex that needs the fence at the start of a line and JSON that parses, but count blocks by different rules (a dict value versus the key being present); `estimate_lookup._constants_span` (805 to 811), used by `apply`, takes any fenced block in which the word `estimate_constants` appears on some line. A second fenced example that only mentions the word makes `apply` see no constants (phase 1, `definitions changed`) while `classify` and the filter still find the registry, although the filter's docstring says the classifier resolves its registry the same way. Fix: Keep one function for finding the block and import it in both scripts. Files: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`, `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`
- **Two scripts that work only in this project's own checkout ship inside the installed skill** (architecture, reviewer grade low): `jev_trial.py` is fixed to IronbellyOrg/IronClaude (line 50), keeps its state under `.dev/issues/1728/` of the main checkout and its docstring names test files of this repository; the create flow of every other project still runs `jev_trial.py start` on each filing, where it can only print `jev trial: off`. `eval_allowed_files.py` is a model eval that needs the sibling skill folder `ccsession-tag` (line 863), a checkout that holds the case commits and a gateway; it is frozen together with `issue_allowed_files.py`, so it has to sit beside it, but it is not a claim step. Neither does harm elsewhere (both refuse or switch off), they add code that agents in other projects can run by mistake. Fix: Leave them out of the installed copy (or move them to a development-only folder) once the trial and the eval are over; the trial's own docstring already lists what to delete. Files: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py`
- **Both approval gates rest on values the calling agent supplies itself** (security, reviewer grade medium): The scripts compare --by with the approver's id from the team file, the approval line with a code the same script printed a moment earlier, and, for approver-only rulings, only test that the source holds some text in quotation marks. Nothing ties these to a message a person sent, so an agent steered by text in an issue or a ClickUp task can produce every value itself. The real protection is the skill text and the configured writer account, not these checks. Fix: Say so plainly in the module headers, and where a stronger tie is available (a recorded chat message id, a dashboard response) store and check it. Files: `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py`
- **Most run files of the planning skill are written in place, and the wave state is changed after them** (data-integrity, reviewer grade low): Only the tables and state.json are written through a temporary file and a rename. facts.json, plan/map.json (which is part of the plan code), PLAN.md, the live read, the stubs, the flipped first lines and the rewritten record.md are written with write_text or write_bytes in place, and build map writes the new map before it clears wave 7. state.json, the ruling ids (R plus row count) and the approval ids (A plus row count) are read, changed and written with no lock, so two verbs at once can lose an update or give two rows one id. Fix: Use one small atomic write helper for every run file, clear the wave state before the first write of a rebuild, and take a lock file for the length of a verb. Files: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py`
- **Whether the write plan is current is decided by comparing file change times** (correctness, reviewer grade low): qa.plan_stale compares the change time of apply-plan.tsv with that of the map, the rulings and the newest live read, and build map and plan-writes take care to keep or touch times for that reason. Copying or restoring a run folder, or a file system with coarse time stamps, changes the answer in either direction, while the plan code and the digests already stored in the live read would give an answer that does not depend on time. Fix: Store in the live read and in a small side file the hashes the write plan was built from, and compare hashes. Files: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- **Installed skill scripts depend on files and names that exist only in this repository or on this site** (architecture, reviewer grade low): release.sh fixes the repository to IronbellyOrg/IronClaude (line 37) and, like prep_at in common.sh, runs scripts/release_prep.py and reads pyproject.toml, docs/releases/ and .github/branch-roles.conf of the checkout; run-test.sh runs docs/testing/release/e2e-install.sh; live-session.sh reads /etc/aidev02/ironclaude-provenance. The skills are copied to ~/.claude/skills for every project. In another project they stop safely (stop ORIGIN, REFUSE lines), but the stop text does not say that the skill is made for this repository only. Fix: State the single-repository scope in each script header and in the first refusal line, or keep these two skills out of the general install. Files: `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`
- **The same helper logic is written out in several scripts and can drift apart** (architecture, reviewer grade low): The private detached checkout that runs release_prep.py exists twice (prep_check in release.sh lines 439 to 455, prep_at in common.sh lines 228 to 241), as does the search for a sibling skill's script (release.sh, promote.sh, file-tests.sh, record.sh). The three pr-submit scripts each repeat is_sha, lower, the cleanup trap, the --worktree handling and the temporary folder setup. Four different ways of reducing the origin URL to owner/repo exist in this chunk (probe-merge.sh sed, common.sh origin_repo, release.sh is_fork_url, remediate.py _origin_repository) and they accept different URL forms. Fix: Give the pr-submit scripts one sourced helper file as the release-testing scripts have, and pin the duplicated prep-checkout and origin-reduction code with one shared test matrix. Files: `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-pr-submit-protocol/scripts/collect-conflict-evidence.sh`, `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh`, `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh`
- **Python entry points catch only their own error type, so bad model-written input ends in a traceback** (error-handling, reviewer grade low): stoprule.py main catches only Stop, remediate.py main only RemediateError and OSError, resolve.py entry nothing. Ledger lines, contracts and undo records are written or edited by models; a missing key, a wrong type or bytes that are not UTF-8 (read_text with encoding utf-8 raises a ValueError subclass) leave through a traceback with exit 1 instead of the documented refusal line and exit code (for example remediate.py restore indexes rec["created_contract"] at line 735). Fix: Add a last handler in each main for KeyError, TypeError and ValueError that prints the script's own bad-input line and returns its bad-input exit code. Files: `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`
- **The Orca program name is handled four different ways across the hooks** (architecture, reviewer grade medium): run-ledger-record.sh accepts orca, orca-ide and ORCA_CLI_COMMAND; the two guards accept only orca; worker-stop-guard.sh calls only orca. The Python side defaults to orca-ide. Two guards can be passed by using the other name. Fix: Define one rule for the Orca program name and apply it in all four scripts, with a test that runs each guard with both names. Files: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/scripts/run-ledger-record.sh`
- **About 230 lines of shell tokenizer are copied between two hooks** (anti-pattern, reviewer grade low): The awk scanner is the same text in both files (the header of the second says so). A fix to quoting, heredoc or wrapper handling has to be made twice and nothing checks that the copies still agree. Fix: Keep the copies (installed hooks are standalone files) but add a test that extracts the shared functions from both and compares them, or generate both from one source at build time. Files: `src/superclaude/hooks/scripts/block-bare-python.sh`, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
- **Session id is used in state file paths without a check in most freshness hooks** (security, reviewer grade low): freshness-subagent-start.sh restricts the id to letters, digits, dot, underscore and dash before it builds a path; the other hooks put the raw value into `$STATE_DIR/<kind>/$SESSION_ID.txt` and into hand-built JSON log lines (printf with %s). The value comes from Claude Code, so this is a hardening gap, not an open hole, but the hooks disagree and the start and stop counters would use different files for an odd id. Fix: Apply the same id check in every hook and build the log lines with jq. Files: `src/superclaude/hooks/scripts/freshness-pre-edit.sh`, `src/superclaude/hooks/scripts/freshness-post-read.sh`, `src/superclaude/hooks/scripts/freshness-user-prompt.sh`, `src/superclaude/hooks/scripts/freshness-session-start.sh`, `src/superclaude/hooks/scripts/freshness-subagent-stop.sh`, `src/superclaude/hooks/scripts/auggie-flag-clear.sh`
- **Two overlapping 'confidence and reflexion' stacks, both mostly placeholders, one with no caller** (architecture, reviewer grade low): pm_agent keeps mistakes in docs/memory/solutions_learned.jsonl and scores confidence from caller flags; execution keeps a different file (docs/memory/reflexion.json) and scores confidence from keyword matching. They do not share code or data, the keyword heuristics match substrings ('add' in 'address', 'fix' in 'prefix'), and nothing in src calls the execution engines except ParallelExecutor. Fix: Keep parallel.py, decide whether the pm_agent classes are a supported public API, and remove the rest. Files: `src/superclaude/pm_agent/confidence.py`, `src/superclaude/pm_agent/reflexion.py`, `src/superclaude/execution/reflection.py`, `src/superclaude/execution/self_correction.py`, `src/superclaude/execution/__init__.py`
- **Library constructors and read paths create folders and files in the working directory** (anti-pattern, reviewer grade low): ReflexionPattern, ReflectionEngine, SelfCorrectionEngine and RunLog all create folders (and one a JSON file) when constructed, by default under the current working directory. The pytest hook builds a ReflexionPattern inside any project that installs the package, and recovery.resume builds a RunLog on what is meant to be a read. Fix: Create folders on first write only. Files: `src/superclaude/pm_agent/reflexion.py`, `src/superclaude/execution/reflection.py`, `src/superclaude/execution/self_correction.py`, `src/superclaude/pr_submit/run_log.py`, `src/superclaude/pr_submit/recovery.py`
- **Constants and helpers repeated across pr_submit modules, kept equal only by tests** (coupling, reviewer grade low): The three branch result strings are defined three times (conflicts, merge_guard, recovery), the round defaults twice (loop_guard, fsm), the fix-key hash twice (models, run_log), the 40-hex check four times, and the default decline patterns twice inside detection.py. reviewers.py imports eleven underscore-named helpers from classifier.py and contract_setup imports four from detection.py. The import cycle that forces the copies (run_log imports merge_guard, which imports conflicts, which imports fsm) could be removed by moving the shared constants into models.py. Fix: Move the shared literals and small validators into models.py (which imports nothing) and import them everywhere. Files: `src/superclaude/pr_submit/conflicts.py`, `src/superclaude/pr_submit/merge_guard.py`, `src/superclaude/pr_submit/recovery.py`, `src/superclaude/pr_submit/loop_guard.py`, `src/superclaude/pr_submit/fsm.py`, `src/superclaude/pr_submit/models.py`, `src/superclaude/pr_submit/run_log.py`, `src/superclaude/pr_submit/reviewers.py`, `src/superclaude/pr_submit/contract_setup/diagnosis.py`
- **Local naive timestamps in the memory files** (correctness, reviewer grade nit): These modules stamp records with datetime.now().isoformat() (local time, no offset), while the pr_submit and contract_setup code uses UTC with an offset. Records written on machines in different zones cannot be ordered. Fix: Use datetime.now(timezone.utc). Files: `src/superclaude/pm_agent/reflexion.py`, `src/superclaude/execution/reflection.py`, `src/superclaude/execution/self_correction.py`

## Area: src/superclaude (commands, agents, core, rules, modes, skills, templates, examples)

Report: `.dev/audits/fable-auggie-review/primitives/REVIEW.md`. 110 findings.

### primitives H1. Qualitative QA agent runs with every permission prompt bypassed while it holds Bash, Write and web fetch tools
- Severity: **high** (reviewer grade high; claude reviewer + independent verifier agent + orchestrator's own read (both))
- File: `src/superclaude/agents/rf-qa-qualitative.md:4` (security)
- Evidence:
```markdown
permissionMode: bypassPermissions
```
- Why: The agent's job is to review documents, yet its frontmatter turns off all permission prompts and grants Read, Write, Edit, Bash, NotebookEdit, Agent, Task and team tools plus Tavily, WebFetch and WebSearch. Its own body (the Web Research Tooling section, line 123 onward) tells it to fetch external pages, so text on a fetched page or in the document under review can steer an agent that can run any shell command or overwrite any file with no person asked. The mode is not needed for a reviewer.
- Fix: Remove permissionMode: bypassPermissions and cut the tools list to what a reviewer needs (Read, Grep, Glob, the Tavily and web tools, and Write or Edit only if the in-place fix mode is kept).
- Orchestrator check: src/superclaude/agents/rf-qa-qualitative.md:4 sets permissionMode: bypassPermissions and lines 5-32 grant Write, Edit, Bash, Agent, Task and the web tools; the body tells the agent to fetch outside pages (the Web Research Tooling heading is at line 115, not 123). Graded as a latent security weakness. Corrections: the same mode is in rf-qa.md at line 4 (not line 2) and is the stated pattern of templates/documents/agent_template_qa.md:6, so it is a deliberate design, and the agent has a fix-in-place mode that needs Write or Edit; whether the host applies the field was not tested (hooks/scripts/estimate-agent-guard.sh:86-89 quotes the host docs saying it is ignored for plugin installs). Orchestrator's own read: rf-qa-qualitative.md:4 reads permissionMode: bypassPermissions and lines 5-11 list Write, Edit and Bash.

### primitives M1. audit-consolidator runs in plan mode but must write reports
- Severity: **medium** (reviewer grade medium; claude-only, verifier uncertain)
- File: `src/superclaude/agents/audit-consolidator.md:7` (correctness)
- Evidence:
```markdown
permissionMode: plan
```
- Why: The consolidator has Write in its roster and its job is to write the pass summary and the final report, but plan mode is the read-only mode, so the write is refused whenever the mode is honoured. The file also names its templates as templates/pass-summary.md and templates/final-report.md, a relative path that resolves to nothing from an agent installed in ~/.claude/agents.
- Fix: Remove permissionMode: plan from this agent and name the templates by their installed path under ~/.claude/skills/sc-cleanup-audit-protocol/ (with the project .claude copy as the second surface).
- Orchestrator check: src/superclaude/agents/audit-consolidator.md:4 has Write and line 7 has 'permissionMode: plan', and lines 128-129 name 'templates/pass-summary.md' and 'templates/final-report.md' by relative path (the real files are under src/superclaude/skills/sc-cleanup-audit-protocol/templates/). Whether plan mode refuses a subagent's Write is Claude Code behaviour that the repository cannot establish, and line 25 says the orchestrator passes the template, which weakens the path half of the claim.

### primitives M2. Audit agents must write their batch report but have no Write tool
- Severity: **medium** (reviewer grade high; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/audit-scanner.md:4` (correctness)
- Evidence:
```markdown
tools: Read, Grep, Glob
```
- Why: The agent body says it may only write its output report and gives an incremental save protocol that creates the output file before auditing, but the tools roster has no Write, Edit or Bash, so the agent cannot create any file. audit-analyzer, audit-comparator and audit-validator have the same roster and the same duty, and all four also carry permissionMode: plan. The cleanup-audit skill relies on each agent writing batch reports to disk, so the reports are either missing or must be rebuilt by the parent from reply text, which the protocol does not describe.
- Fix: Add Write to the four rosters and drop permissionMode: plan, or change the agents and the skill so the agent returns the report as text and the parent saves it.
- Orchestrator check: src/superclaude/agents/audit-scanner.md:4 reads 'tools: Read, Grep, Glob' while line 18 says 'You may only write your output report' and lines 123-128 tell it to create and update the output file; audit-analyzer.md:4/18/145, audit-comparator.md:4/19/118 and audit-validator.md:4/23 are the same, and sc-cleanup-audit-protocol/SKILL.md:68 says each agent writes batch reports to disk. The contradiction in the files is real; lowered from high because whether the report is actually lost depends on Claude Code enforcing the roster, which was not run here.

### primitives M3. Project manager agent tells itself to delete and archive project documents with no approval step
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/pm-agent.md:380` (data-integrity)
- Evidence:
```markdown
- Delete unused documentation
```
- Why: The monthly maintenance sections (lines 129-131, 380-381, 485-486, 683-685) list deleting old files, deleting unused documentation and merging duplicates as actions the agent takes, judged by its own reading of what is unused. No step asks the person. The same file says at line 261 that outdated memories are reported for the user to delete, and the output style forbids any delete, archive or move without explicit approval (pragmatic.md line 225). Graded medium and not high because the files are normally tracked in git and so can be restored.
- Fix: Change each delete, archive and merge action to a list of candidates reported to the person, as line 261 already does for memory files.
- Orchestrator check: src/superclaude/agents/pm-agent.md:129-131, 380-381, 485-486 and 683-685 list delete, archive and merge as actions the agent takes with no approval step, while line 261 only reports outdated memories for the user to delete and output-styles/pragmatic.md:225 forbids delete, archive or move without approval. The frontmatter (lines 1-7) restricts no file or shell tool, so the agent can act on it.

### primitives M4. rf-qa agents run with bypassPermissions and a broad tool set
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/agents/rf-qa.md:4` (security)
- Evidence:
```markdown
permissionMode: bypassPermissions
```
- Why: The agent's roster includes write, shell, web and delegation tools, and it reviews documents that can hold text from other people or from the web. With permission checks switched off, an instruction hidden in a reviewed document can run a command or an outward call with no prompt. rf-qa-qualitative has the same line. Only the frontmatter of these two files was read, so a guard in the body may narrow this.
- Fix: Drop bypassPermissions and give each agent the smallest roster its job needs, as workflow-reviser does for untrusted review reports.
- Orchestrator check: src/superclaude/agents/rf-qa.md:4 and rf-qa-qualitative.md:4 read 'permissionMode: bypassPermissions' with rosters at lines 5-32 that include Write, Edit, Bash, web tools, Agent and Task; the only narrowing found in the bodies is the spawn prompt's 'Fix authorization' field (rf-qa.md:51), which is an instruction, not a permission check. This is a latent weakness, not a shown exploit, and whether the mode is honoured for a subagent is runtime behaviour.

### primitives M5. closeout names an /sc:issue --plan flag that does not exist
- Severity: **medium** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `src/superclaude/commands/closeout.md:98` (api-contract)
- Evidence:
```markdown
| `/sc:issue` | Claims or files an issue; `/sc:issue --plan <N>` is how the orchestrator updates a plan after a not-done result |
```
- Why: issue.md has no --plan flag, and its own rule says exactly one of --claim or --create is required and anything else stops with the Usage block. An orchestrator that follows closeout after a not-done result runs a command that stops at once, so the plan is never updated. The same wording is repeated in the closeout skill's settle reference.
- Fix: Replace the reference with the real route for updating a plan after a not-done result (for example /sc:workflow on the existing plan), in both closeout.md and the skill reference.
- Orchestrator check: src/superclaude/commands/closeout.md:98 and skills/sc-closeout-protocol/refs/settle.md:138 and 146 name '/sc:issue --plan <N>'; issue.md lines 9, 29-48 list no --plan flag, line 56 stops unless exactly one of --claim or --create is given, and a search of skills/sc-issue-protocol finds no --plan.

