# E2E Test Guide: `/sc:pr-submit` (`6.1.0` metadata, master `51f0c9a1`)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

> **Supersedes** `docs/testing/v5.0.0/user/D07-pr-submit.md`. That guide checks `--max-rounds` default 2 and cap 5. At this anchor the default is 4 and the cap is 6. This guide also adds `--merge-guard`, `--conflict-max-tier`, `--resume`, the plan gate, the foreign-operation stop and the push-range stop.

- **Capability:** `/sc:pr-submit` opens a pull request (PR) on the repository of your `origin` remote, or attaches to one with `--pr <N>`, and at `--monitor 1` to `3` (default 3) watches the Augment and Codex reviews. Level 1 proposes fixes only. Level 2 fixes in your working tree and stops before pushing. Level 3 fixes, pushes one commit per cycle, replies to and resolves the fixed threads, and asks each reviewer to look again. At level 3 it also holds the PR as a draft while a fix is unpublished (`--merge-guard`, default `draft`).
- **Audience:** end user
- **Source of truth:** `src/superclaude/commands/pr-submit.md:8,25-60,83-94`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:229-278,298-315,329-371`; `src/superclaude/pr_submit/fsm.py:32-46,82-158,590-687`; `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1209-1290`; `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`; the eight scripts in `src/superclaude/skills/sc-pr-submit-protocol/scripts/`
- **Est. time:** Tier A: 5 minutes. Tier B: 5 to 10 minutes. Tier C: 1 to 3 hours (UNVERIFIED estimate: it depends on reviewer latency and CI run time).

## What each tier needs

| Tier | Steps | Needs | Expected results |
|---|---|---|---|
| A, free and read-only | 1 to 5 | the installed `superclaude`, `gh`, `jq`, `uv`, `git`. No GitHub call, no model | derived from code **and run by the writer at the anchor** |
| B, local files under `/tmp/d06` | 6 | `uv` and a network connection for the first `uv run` | the project files and test result were run by the writer; the GitHub repository creation is UNVERIFIED |
| C, GitHub and a Claude Code session | 7 to 13 | `gh auth login`, a repository you own, a Claude Code session (model use) | UNVERIFIED (not run: needs GitHub), written from the command and protocol files |

The writer never opened a PR or called GitHub. Every Tier C result is what the command file and the protocol say must happen, not something seen.

## Preconditions

- SuperClaude installed from the commit under test: `superclaude --version` prints `SuperClaude, version 6.1.0`. The tag `v6.1.0` prints the same text, so also check the files: if you have a checkout of master `51f0c9a1`, `diff ~/.claude/commands/sc/pr-submit.md <checkout>/src/superclaude/commands/pr-submit.md` prints nothing.
- `git`, `gh`, `jq` and `uv` on your `PATH`. The poll scripts stop without `gh` or `jq` (`scripts/poll-augment-review.sh:19-20`).
- Tier C only: `gh auth status` shows you logged in with permission to create a repository and push. Your `git` commit name and email are set. The Augment Code app and the Codex connector (`chatgpt-codex-connector`) are optional: a reviewer that shows no activity is recorded absent and ignored (`SKILL.md:364-366`). With neither installed the run ends `terminal_augment_no_response`, so Steps 11 to 13 cannot show the fix path. UNVERIFIED: this guide cannot check which apps your repository has. The `claude` CLI is logged in; every Tier C step uses model tokens.
- `/tmp/d06` does not exist (`[ ! -e /tmp/d06 ] && echo OK` prints `OK`). Every local file this guide creates is under `/tmp/d06` or a `mktemp -d` folder named in the step. No step edits your real `~/.claude`, but each Claude Code session writes its history there, and the hooks that `superclaude install` registers write state and log files under `~/.claude/state/` and `~/.claude/logs/` (no step controls this).
- Tier C creates real state on GitHub: one new repository, one branch, one PR, review replies, a fix commit and re-review comments. Steps are tagged `[EXTERNAL]`. Use only the sandbox repository this guide creates and delete it in Cleanup.
- `/sc:pr-submit` is carried out by Claude following the command and skill files. Expected results check the PR on GitHub, git state and the run-log on disk, plus the exact strings those files fix. Other chat wording is judged on content.

## What you're verifying

- The installed command defaults to level 3, `--max-rounds` 4 with a hard cap of 6, `--poll-interval` minimum 30, `--conflict-max-tier` 0 and `--merge-guard draft`, and does not list `--yes`. The Python core enforces the same bounds, the head-binding check and the push-range check.
- The plan gate refuses a branch that touches a plan package whose review failed, and passes a branch that touches none.
- `--monitor 0` only opens the PR. A checkout that is not the PR head stops with `pr_head_mismatch`. `--max-rounds 7` and `--poll-interval 10` are refused.
- `--monitor 1 --pr <N>` proposes and changes nothing. `--monitor 2 --pr <N>` edits only the working tree and stops before pushing. A bare `/sc:pr-submit --pr <N>` (level 3) commits one fix per cycle on top of the PR head, pushes it without force, replies to and resolves the fixed threads, and posts one re-review comment per present reviewer. While the fix is unpublished the PR is a draft.

---

## Steps

### Tier A: free checks on your machine

#### Step 1: The installed command surface `[FREE]`

**Do:**

```bash
superclaude --version
grep -n -e '^| `--monitor {0,1,2,3}` | 3 |' -e '^| `--max-rounds N` | 4 |' -e '^| `--pr <N>` |' -e '^| `--conflict-max-tier' -e '^| `--merge-guard' ~/.claude/commands/sc/pr-submit.md | cut -c1-70
grep -c -e '--yes' ~/.claude/commands/sc/pr-submit.md ~/.claude/skills/sc-pr-submit-protocol/SKILL.md
ls ~/.claude/skills/sc-pr-submit-protocol/scripts/
```

**Expected result:**

- `SuperClaude, version 6.1.0`.
- Five lines numbered `46:`, `47:`, `53:`, `54:` and `55:`: `--monitor` default `3`, `--max-rounds` default `4` with "hard cap 6 (reject >6)", `--pr <N>` "Attach to an existing PR", `--conflict-max-tier` default `0`, `--merge-guard` default `draft` (source: `src/superclaude/commands/pr-submit.md:46-47,53-55`; run by the writer on the anchor file).
- Both files report `:0`: `--yes` is not in the command or the skill (writer's run on the anchor files).
- Eight scripts, in this order: `collect-conflict-evidence.sh`, `finish-merge.sh`, `poll-augment-review.sh`, `poll-ci-checks.sh`, `probe-merge.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh`, `set-draft-state.sh` (writer's `ls` at the anchor).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: The core parser's defaults and bounds `[FREE]`

**Do:** (uses the Python of your `superclaude` install, for example the pipx or `uv tool` virtual environment)

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p([]); print(a.monitor, a.max_rounds, a.poll_interval, a.timeout, a.silence_timeout, a.conflict_max_tier, a.merge_guard)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--max-rounds","7"])' 2>&1 | tail -n 1
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; print(p(["--max-rounds","6"]).max_rounds)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--poll-interval","10"])' 2>&1 | tail -n 1
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--yes"])' 2>&1 | tail -n 1; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

- `3 4 30 600 300 0 draft`: level 3, 4 rounds, 30 s poll, 600 s timeout, 300 s silence timeout, conflict tier 0, merge guard `draft` (source: `src/superclaude/pr_submit/fsm.py:32-46`).
- `ValueError: --max-rounds hard cap is 6` (source: `fsm.py:46,137-138`).
- `6`: the cap itself is accepted.
- `ValueError: --poll-interval minimum is 30 seconds` (source: `fsm.py:45,133-134`).
- `sc:pr-submit: error: unrecognized arguments: --yes`, then `exit=2`: the parser has no `--yes` (source: `fsm.py:82-121`, Python's `argparse`).
- All five outputs were produced by the writer's run against the anchor install.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: The head-binding and push-range checks `[FREE]`

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import pr_head_ok as h; s="a"*40; print(h("test/x", s, "test/x", s, False), h("other", s, "test/x", s, False), h("test/x", s, "test/x", "b"*40, False), h("test/x", s, "test/x", s, True), h("test/x", s, "test/x", s, True, allow_cross_repo=True))'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import push_parent_ok as p; s="a"*40; print(p([s], s), p([s, "b"*40], s), p([], s), p(["b"*40], s))'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import plan_gate_ok as g; print(g("{\"status\":\"ok\",\"refusals\":[]}"), g("{\"status\":\"refused\",\"refusals\":[1]}"), g(""), g("nope"))'
```

**Expected result:**

- `True False False False True`: the same branch and commit passes; a different branch name fails; a different commit fails; a PR head on a fork fails unless allowed (the skill allows it only below level 3, where nothing is pushed) (source: `fsm.py:615-666`; `SKILL.md:300`).
- `True False False False`: a fix commit with exactly one parent equal to the PR head passes; a merge commit (two parents), a root commit (none) and a wrong parent fail (source: `fsm.py:669-687`; `SKILL.md:309`).
- `True False False False`: only a parsed `status: ok` with no refusals passes; a refusal, an empty string and malformed JSON fail closed (source: `fsm.py:590-608`; `SKILL.md:299`).
- All three lines were produced by the writer's run against the anchor install.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4: The CI-wait preflight and the script argument checks `[FREE]`

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
gh pr checks --help | grep -c -e '--json'
"$PY" -I -B -c 'import superclaude.pr_submit.ci; print("ci ok")'
cd /tmp
S=~/.claude/skills/sc-pr-submit-protocol/scripts
bash $S/poll-augment-review.sh; echo "exit=$?"
bash $S/poll-ci-checks.sh; echo "exit=$?"
bash $S/retrigger-review.sh --pr abc; echo "exit=$?"
bash $S/set-draft-state.sh --pr 5; echo "exit=$?"
bash $S/set-draft-state.sh --pr abc --read; echo "exit=$?"
bash $S/reply-resolve-thread.sh --pr 5; echo "exit=$?"
```

**Expected result:**

- A count of at least `1` (`2` on the writer's `gh`), then `ci ok`: both preflight prerequisites hold. If either fails, every `--monitor 1` to `3` run stops before it opens or attaches to a PR and names the missing one (source: `SKILL.md:248-253`; `commands/pr-submit.md:30`).
- `poll-augment-review: missing/invalid --pr <N>`, `exit=2` (source: `poll-augment-review.sh:18`).
- `poll-ci-checks: missing required --pr <N>`, `exit=2` (source: `poll-ci-checks.sh:43`).
- `retrigger-review: invalid --pr value (must be a positive integer): abc`, `exit=2` (source: `retrigger-review.sh:41`).
- `set-draft-state: missing mode (--read or --to draft|ready)`, `exit=2` (source: `set-draft-state.sh:55`).
- `set-draft-state: invalid --pr value (must be a positive integer): abc`, `exit=2` (source: `set-draft-state.sh:54`).
- `reply-resolve-thread: missing/invalid --comment-id <ID>`, `exit=2` (source: `reply-resolve-thread.sh:47`).
- No script reaches `gh` or the network. All messages were produced by the writer's run of the anchor scripts.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: The plan gate `[FREE]`

The skill runs this gate before it opens or attaches to any PR (`SKILL.md:299`). It is read-only. The commands build a throwaway git repository in a `mktemp` folder, so nothing outside that folder is touched.

**Do:**

```bash
R=~/.claude/skills/sc-workflow-protocol/scripts/remediate.py
G=$(mktemp -d /tmp/d06-gate.XXXXXX) && [ -n "$G" ] && cd "$G"
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
git init -q -b main . && echo base > README.md && git add README.md && git commit -qm base
git update-ref refs/remotes/origin/main HEAD && git switch -q -c feature/x
echo "--- A: branch touches no plan package"
uv run --no-project "$R" gate --root . --base origin/main 2>/dev/null | jq -c '{status, refusals: [.refusals[].code]}'; echo "exit=${PIPESTATUS[0]}"
P=.dev/tasks/to-do/TASK-WF-demo-20260101-000000; mkdir -p "$P"
printf 'review_verdict: FAIL\nopen_blockers: []\n' > "$P/return-contract.yaml"
echo "--- B: branch touches a plan package whose review failed"
uv run --no-project "$R" gate --root . --base origin/main 2>/dev/null | jq -c '{status, refusals: [.refusals[].code]}'; echo "exit=${PIPESTATUS[0]}"
uv run --no-project "$R" gate --root . --base origin/main 2>&1 >/dev/null
echo "--- C: no --base and no origin/HEAD"
rm -rf "$P"
uv run --no-project "$R" gate --root . 2>&1 >/dev/null; echo "exit=$?"
```

**Expected result:**

- A: `{"status":"ok","refusals":[]}` then `exit=0`.
- B: `{"status":"refused","refusals":["E-PLAN-REVIEW-FAIL","E-PLAN-CONTRACT"]}` then `exit=1`. Then two error lines on stderr: `E-PLAN-REVIEW-FAIL: TASK-WF-demo-20260101-000000: review_verdict: is 'FAIL', not PASS` and `E-PLAN-CONTRACT: TASK-WF-demo-20260101-000000: reviewed_plan_sha256: a review verdict is present but the reviewed plan digest is absent`.
- C: one error line `E-PLAN-CONTRACT: no --base given and refs/remotes/origin/HEAD is not set; pass --base <ref>`, then `exit=1`.
- In a real run a refusal makes `/sc:pr-submit` halt before anything is created, status `terminal_halted`, reason `plan_gate_refused`, naming each refused package (source: `SKILL.md:299`; `remediate.py:980-1079,1209-1290`). A, B and C were run by the writer against the anchor script. The halt itself is UNVERIFIED (not run: needs a Claude Code session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local files under /tmp/d06

#### Step 6: Build the sandbox project `[LOCAL-WRITE]`

The sandbox is a tiny Python project that passes the three validation gates the skill runs at level 2 and 3: targeted `uv run pytest`, `make lint` and `uv run ruff format --check src/ tests/` (`SKILL.md:322-325`). Its seeded defect (`average` divides by `len(values) - 1`) is in the PR diff only, so a reviewer can flag it while every gate stays green.

**Do:** (needs a network connection for the first `uv run`)

```bash
[ ! -e /tmp/d06 ] || { echo "remove /tmp/d06 first"; false; }
mkdir -p /tmp/d06/sbx/src/sandbox /tmp/d06/sbx/tests && cd /tmp/d06/sbx && git init -q -b main .
printf '.venv/\n.ruff_cache/\n.pytest_cache/\n__pycache__/\n.dev/pr-monitor/\n' > .gitignore
cat > pyproject.toml <<'EOF'
[project]
name = "sandbox"
version = "0.0.0"
requires-python = ">=3.10"

[dependency-groups]
dev = ["pytest", "ruff"]

[tool.uv]
package = false

[tool.pytest.ini_options]
pythonpath = ["src"]
EOF
printf 'lint:\n\tuv run ruff check .\n' > Makefile
: > src/sandbox/__init__.py
git add -A && git commit -qm "chore: sandbox skeleton"
git switch -q -c test/d06-pr-submit && echo test/d06-pr-submit > /tmp/d06/branch
cat > src/sandbox/calc.py <<'EOF'
def average(values):
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(values) / (len(values) - 1)
EOF
cat > tests/test_calc.py <<'EOF'
from sandbox.calc import average


def test_average_is_positive():
    assert average([2, 4]) > 0
EOF
PYTHONDONTWRITEBYTECODE=1 uv run pytest -q -p no:cacheprovider 2>&1 | tail -n 1
make lint 2>&1 | tail -n 1
uv run ruff format --check src/ tests/ 2>&1 | tail -n 1
git add -A && git commit -qm "feat: add average" && git log --oneline | cat && git status --porcelain
```

**Expected result:** `1 passed in <time>s`, `All checks passed!`, `3 files already formatted`, two commits (`feat: add average` then `chore: sandbox skeleton`) and an empty `git status --porcelain`. The seeded defect is in `src/sandbox/calc.py` and the test passes before and after a fix, so the validation gates can pass (source: the writer ran this exact project in a throwaway folder: same three outputs; `SKILL.md:322-325`). Whether a reviewer flags the defect is UNVERIFIED.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: GitHub, reviewers and interactive Claude Code sessions

Every step below acts on a real PR, so each is tagged `[EXTERNAL]`, and each runs an interactive Claude Code session (model tokens). Steps 11 to 13 can take tens of minutes each. Start every session with `cd /tmp/d06/sbx && claude`, type the `/sc:` line exactly as shown, and allow the `gh`, `git`, `uv` and `make` calls Claude Code asks about inside `/tmp/d06/sbx`. All Tier C expected results are UNVERIFIED (not run: needs GitHub), derived from the files named in each step.

After Step 8, set `N` (and `OWNER`, if this terminal is not the one that ran Step 7) in your first terminal and define this snapshot helper there:

```bash
cd /tmp/d06/sbx && B=$(cat /tmp/d06/branch) && OWNER=$(gh api user -q .login) && N=<PR number from Step 8>
snap() { gh pr view "$N" --repo "$OWNER/pr-submit-sandbox" --json url,state,isDraft,headRefName,headRefOid,commits --jq '"\(.url) \(.state) draft=\(.isDraft) \(.headRefName) \(.headRefOid) commits=\(.commits|length)"'; echo "issue_comments=$(gh api "repos/$OWNER/pr-submit-sandbox/issues/$N/comments?per_page=100" --jq length) review_comments=$(gh api "repos/$OWNER/pr-submit-sandbox/pulls/$N/comments?per_page=100" --jq length)"; }
```

The first `snap` line must always start with `https://github.com/<OWNER>/pr-submit-sandbox/pull/`.

#### Step 7: Create the sandbox repository and publish the branch `[EXTERNAL]`

**Do:**

```bash
cd /tmp/d06/sbx && B=$(cat /tmp/d06/branch) && OWNER=$(gh api user -q .login) && echo "$OWNER"
if gh repo view "$OWNER/pr-submit-sandbox" >/dev/null 2>&1; then echo "STOP: $OWNER/pr-submit-sandbox already exists and is not yours to reuse. Do NOT run the rest of this block or the repository delete in Cleanup; pick another name everywhere in this guide."; else
  gh repo create "$OWNER/pr-submit-sandbox" --private --source . --remote origin && touch /tmp/d06/repo-created-by-this-guide
fi
test -e /tmp/d06/repo-created-by-this-guide || echo "STOP: the sandbox repository was not created by this guide; do not continue"
git push -q origin main
git push -q -u origin "$B"
git remote -v
git ls-remote --heads origin
```

**Expected result:** `gh repo create` makes `<OWNER>/pr-submit-sandbox` and adds it as `origin` without pushing. `git remote -v` shows only `origin` pointing at that repository. `git ls-remote --heads origin` prints two lines: `refs/heads/main` (the skeleton commit) and `refs/heads/test/d06-pr-submit` (with the same `<sha>` as `git rev-parse HEAD`). Because `main` holds only the skeleton commit, the PR has a diff. The command does not push the branch for you: it opens a PR from an existing head with `gh pr create --head <head>` (source: `SKILL.md:298`; the repository creation and push are standard `gh` and `git` behaviour, UNVERIFIED here).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: `--monitor 0` opens the PR and nothing else `[EXTERNAL]`

**Do:** in a session started in `/tmp/d06/sbx`:

```text
/sc:pr-submit --monitor 0 --head test/d06-pr-submit --title "test(d06): pr-submit sandbox, do not merge" --body "Sandbox PR for D06. Closed when the test ends."
```

Note the PR number, `/exit`, set `N` and define `snap` (see above), then:

```bash
snap
gh pr view "$N" --repo "$OWNER/pr-submit-sandbox" --json baseRefName,isCrossRepository --jq '"\(.baseRefName) cross=\(.isCrossRepository)"'
ls .dev/pr-monitor 2>&1
```

**Expected result:**

- Claude resolves the repository from `origin`, runs the plan gate (Step 5, status `ok`), opens the PR with `gh pr create --repo <OWNER>/pr-submit-sandbox --base main --head test/d06-pr-submit ...`, verifies the returned URL and stops. At level 0 the state machine never leaves idle (source: `SKILL.md:298-299`; `commands/pr-submit.md:25,35`).
- `snap` prints `https://github.com/<OWNER>/pr-submit-sandbox/pull/<N> OPEN draft=false test/d06-pr-submit <sha> commits=1`, then comment counts (any comments come from reviewer apps that review on PR open). The base line is `main cross=false`.
- `ls: cannot access '.dev/pr-monitor': No such file or directory`: level 0 never arms the monitor, so no run-log is written (source: `SKILL.md:298`; `fsm.py:76-79`).
- FAIL if the URL has an owner other than yours, or if `gh pr list --repo "$OWNER/pr-submit-sandbox" --head "$B" --state all --json number --jq length` prints anything but `1`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: A checkout that is not the PR head stops with `pr_head_mismatch` `[EXTERNAL]`

**Do:** `snap > /tmp/d06/before9 && git switch -q -c d06-other`, then in a session:

```text
/sc:pr-submit --monitor 1 --pr <N>
```

After it stops, `/exit`, then:

```bash
snap | diff /tmp/d06/before9 - && echo "PR unchanged"
ls .dev/pr-monitor 2>&1
git switch -q "$B" && git branch -q -D d06-other && git branch --show-current
```

**Expected result:**

- The run halts before monitoring with status `terminal_halted`, reason `pr_head_mismatch`, and a message that PR #`<N>`'s head `test/d06-pr-submit`@`<sha>` does not match your checkout `d06-other`@`<sha>`. It tells you not to close the PR, to check out the head branch and make it equal the PR head, then to re-run with `--pr <N>` (source: `SKILL.md:300,361`; `commands/pr-submit.md:28`; check function from Step 3). The wording is Claude's; those elements must be there.
- `PR unchanged`; `.dev/pr-monitor` still does not exist (the head binding runs before Wave 1 creates the run-log, `SKILL.md:300-303`); the last line is `test/d06-pr-submit`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: `--max-rounds 7` and `--poll-interval 10` are refused `[EXTERNAL]`

**Do:** `snap > /tmp/d06/before10`, then in a session:

```text
/sc:pr-submit --monitor 1 --pr <N> --max-rounds 7
```

`/exit`, then in a second session:

```text
/sc:pr-submit --monitor 1 --pr <N> --poll-interval 10
```

`/exit`, then `snap | diff /tmp/d06/before10 - && echo "PR unchanged"; ls .dev/pr-monitor 2>&1`.

**Expected result:** each run refuses its flag before attaching. The first names the hard cap of 6 (the core's text is `--max-rounds hard cap is 6`, `fsm.py:46`; "Reject `> 6`", `SKILL.md:235`). The second names the 30-second minimum (`--poll-interval minimum is 30 seconds`, `fsm.py:45`; `SKILL.md:236`). UNVERIFIED: the chat wording, because the skill does not run the Python parser itself. `PR unchanged` and no `.dev/pr-monitor` folder. FAIL if a monitor starts.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: `--monitor 1 --pr <N>` proposes and changes nothing `[EXTERNAL]`

**Do:** wait until any reviewer apps you installed have posted their first review on the PR (open the PR page). Then `snap > /tmp/d06/before11; git rev-parse HEAD`, and in a session (the shortened timeouts keep a no-reviewer run short):

```text
/sc:pr-submit --monitor 1 --pr <N> --silence-timeout 60 --timeout 180
```

When it asks `fix these? y/n`, answer `n`. When it reports its final status, `/exit`, then:

```bash
snap | diff /tmp/d06/before11 - && echo "PR unchanged"
git status --porcelain; git rev-parse HEAD
ls .dev/pr-monitor/pr-"$N"-*/
jq -r '.event_type + " " + (.reviewer // "")' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl | sort | uniq -c
```

**Expected result:**

- The preflight (Step 4) and the head binding pass, and the monitor arms once (source: `SKILL.md:248-253,300,303`).
- A run folder `.dev/pr-monitor/pr-<N>-<timestamp>/` holding `monitor-run-<N>.jsonl` (the authoritative log) and possibly `state.snapshot.json` (source: `src/superclaude/pr_submit/run_log.py:88-89`). The event list includes `monitor_armed` (`models.py:50`). The folder is ignored by git (the sandbox `.gitignore` from Step 6).
- With verified findings of Medium severity or higher: Claude shows the diagnosis, asks exactly `fix these? y/n`, applies no edit and ends with status `proposed` (source: `fsm.py:49`; `SKILL.md:307`; status list `commands/pr-submit.md:60`). Low or Nit findings are only reported.
- The report lists each reviewer as `present`, `absent` or `incomplete` (`SKILL.md:271`). A reviewer that never shows activity is recorded with a `reviewer_absent` event and ignored (`SKILL.md:364-365`).
- With no reviewer app responding: the status is `terminal_augment_no_response`, with advice to check the app's trigger mode, allowlist and quota and to comment `augment review` by hand. Level 1 never posts a comment itself: the single silence poke exists only at level 3 (`fsm.py:789`; `SKILL.md:77,366`). After that the skill waits on PR checks; a sandbox with no workflows has none, which the skill treats as no Actions, not as a clean review (`SKILL.md:313`). This is Inconclusive for the fix path, not a FAIL.
- `PR unchanged`, an empty `git status`, and `HEAD` equal to the value printed before: level 1 edits, commits, pushes and posts nothing (`commands/pr-submit.md:121`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: `--monitor 2 --pr <N>` fixes locally and stops before pushing `[EXTERNAL]`

**Do:** `snap > /tmp/d06/before12; git rev-parse HEAD`, then in a session:

```text
/sc:pr-submit --monitor 2 --pr <N>
```

When it reports its final status, `/exit`, then:

```bash
snap | diff /tmp/d06/before12 - && echo "PR unchanged"
git status --porcelain; git rev-parse HEAD; git diff --stat
```

**Expected result:**

- For verified Medium-or-higher findings: Claude applies the fixes in the working tree, runs the validation gates in order (targeted `uv run pytest`, `make lint`, `uv run ruff format --check src/ tests/`), then halts with status `halt_before_push`: no commit, no push, no reply. Before the first edit it records the files you had already changed, so a fix never silently mixes with your own work (source: `SKILL.md:307-308,322-325`; `commands/pr-submit.md:37,60`). The run also prints `PR #<N> is still mergeable; this run's fixes are local only.` (source: `SKILL.md:266`; `commands/pr-submit.md:83`).
- `PR unchanged` (including `draft=false`: the merge guard acts only at level 3, `commands/pr-submit.md:83`); `git status` lists the edited files (for the seeded defect, ` M src/sandbox/calc.py`); `HEAD` is unchanged; `git diff --stat` shows the fix.
- If a validation gate fails on a check unrelated to the fix, the run stops without pushing; record the failing gate as a note, not a `/sc:pr-submit` FAIL.
- With no reviewer findings there is nothing to fix and no local edit; that is Inconclusive, not FAIL.
- FAIL if a commit was made, anything was pushed or a comment was posted.

Then discard the local fix so Step 13 starts from the PR head: `git restore --staged --worktree . && git status --porcelain` (remove by hand any untracked file it still lists).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: A bare `/sc:pr-submit --pr <N>` runs level 3, holds the PR as a draft and pushes `[EXTERNAL]`

**Do:** `snap > /tmp/d06/before13; OLD=$(git rev-parse HEAD); echo "$OLD"`. In a second terminal, watch the draft state while the session runs: `while true; do date +%T; gh pr view "$N" --repo "$OWNER/pr-submit-sandbox" --json isDraft -q .isDraft; sleep 20; done` (stop it with Ctrl-C afterwards). Then in a session:

```text
/sc:pr-submit --pr <N>
```

Let it run until it reports its final status, `/exit`, then:

```bash
snap
git fetch -q origin && git log --format='%h parent=%p %s' "$OLD..origin/$B"
gh api "repos/$OWNER/pr-submit-sandbox/issues/$N/comments?per_page=100" --jq '.[] | select(.body | test("^(auggie review|@codex review)$")) | .body'
jq -r '.event_type' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl | grep -E '^(draft_guard_requested|draft_guard_settled|push_decision|push_initiated|push_completed|reply_posted|thread_resolved|rereview_requested)$' | sort | uniq -c
```

**Expected result:**

- No `--monitor` means level 3 (source: `fsm.py:32`; `commands/pr-submit.md:25,46`).
- With a verified Medium-or-higher finding routed to a fix: the PR becomes a draft before any edit (`isDraft` flips to `true` in your watch), and becomes ready again only after the fix push is confirmed on the PR head and before any reply, resolve or re-review comment. The final `snap` shows `draft=false` (source: `commands/pr-submit.md:83-87`; `SKILL.md:306,310`; `refs/merge-guard.md` sections 2 and 4). Whether the Augment and Codex reviews and CI behave normally on a draft or on the ready change is documented as unverified until the owner's disposable-PR run (`commands/pr-submit.md:94`), so a reviewer that stays quiet on the ready change is a note, not a FAIL.
- `git log "$OLD..origin/$B"` lists one fix commit per remediation cycle, at most 4 (the default `--max-rounds`), oldest first. The first one's `parent=` is `$OLD` and each later one's parent is the commit before it. `$OLD` is still on the branch, so nothing was force-pushed, and `main` did not move (source: one commit per cycle staging only the edited paths, pushed only when it is exactly one commit on top of the PR head and never forced, `SKILL.md:309,344`; `fsm.py:669-687`).
- After each fixing push, one re-review comment per present reviewer: `auggie review` for Augment, `@codex review` for Codex (source: `src/superclaude/pr_submit/reviewers.py:63-70`; `refs/detection-contract.md:29,34`). The output of the `jq` line shows `draft_guard_requested` and `draft_guard_settled` (one pair to draft, one to ready), `push_decision`, `push_initiated` and `push_completed` per push, `reply_posted` and `thread_resolved` per fixed thread, and `rereview_requested` per re-triggered reviewer (source: `models.py:73-78,89,102-103`; `refs/merge-guard.md:43-44`).
- The final report gives a status from the list in `commands/pr-submit.md:60`, the `reviewers` map and `merge_guard: released` (or `held` with the reason and the clear command `gh pr ready <N> --repo <OWNER>/pr-submit-sandbox`; `SKILL.md:266`). After the review loop it waits for PR checks; a CI run longer than `--timeout` ends that wait, which is a note, not a FAIL.
- With no reviewer response the run ends `terminal_augment_no_response`; at level 3 it posts one `augment review` comment once the silence window passes (`fsm.py:789`; `SKILL.md:66-71`), nothing is fixed and no draft change happens (the guard needs a routed finding). Inconclusive for the fix path.
- FAIL if `$OLD` is gone from the branch, any commit landed on `main`, a cycle pushed more than one commit, a thread was resolved without a pushed fix, the PR is left as a draft with no `merge_guard: held` report, or any PR outside your sandbox repository was touched.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional but recommended)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--monitor","4"])' 2>&1 \| tail -n 1` (set `PY` as in Step 2) | `sc:pr-submit: error: argument --monitor: invalid choice: 4 (choose from 0, 1, 2, 3)` (writer's run; the bracket wording can differ with your Python version) | `fsm.py:85-87` | ☐ |
| `[FREE]` Same with `p(["--conflict-max-tier","3"])` | `error: argument --conflict-max-tier: invalid choice: 3 (choose from 0, 1, 2)` | `fsm.py:108-114` | ☐ |
| `[FREE]` Same with `p(["--merge-guard","maybe"])` | `error: argument --merge-guard: invalid choice: 'maybe' (choose from 'draft', 'off')` | `fsm.py:115-120` | ☐ |
| `[FREE]` Same with `p(["--pr","0"])` | `ValueError: --pr must be a positive PR number` | `fsm.py:141-142` | ☐ |
| `[FREE]` Same with `print(p(["--silence-timeout","900","--timeout","600"]).silence_timeout)` | `600`: the silence timeout is clamped to `--timeout` | `fsm.py:148`; `commands/pr-submit.md:50` | ☐ |
| `[EXTERNAL]` Run Step 13 with `--merge-guard off` | The run prints `Remediation is unprotected: --merge-guard off.` once and never makes the PR a draft; `merge_guard` reports `off` | `commands/pr-submit.md:55`; `SKILL.md:241,302` | ☐ |
| `[EXTERNAL]` In the checkout leave a merge in progress (for example `git merge --no-commit --no-ff <a branch that changes the same file>` so it stops with conflicts; undo it afterwards with `git merge --abort`), then run Step 11 | Halts before creating or attaching: `terminal_halted`, reason `foreign_op_in_progress`; finish or abort the merge, then re-run | `SKILL.md:298,358` | ☐ |
| `[EXTERNAL]` Before Step 13, make a local commit on top of the PR head and do not push it | Halts at the pre-push guard with `terminal_halted`, reason `push_range_mismatch`; nothing pushed; the message lists the other local commits | `SKILL.md:309,362`; `fsm.py:669-687` | ☐ |
| `[EXTERNAL]` Interrupt Step 13 with Esc while it waits, then run `/sc:pr-submit --resume <repo>/.dev/pr-monitor/pr-<N>-<ts>/monitor-run-<N>.jsonl` | It rebuilds its state from the run-log and continues; a PR left held as a draft by the earlier run is reported or released first; no second push of the same fix | `commands/pr-submit.md:39,58`; `SKILL.md:302,373`; `refs/merge-guard.md:160-191` | ☐ |
| `[EXTERNAL]` A PR whose branch conflicts with `main`, run at `--monitor 1` with the default `--conflict-max-tier` | The run reports a per-path conflict plan and does not edit or resolve anything (cap 0 detects and reports only) | `commands/pr-submit.md:54,64,68` | ☐ |

## Cleanup

```bash
if test -e /tmp/d06/repo-created-by-this-guide; then gh repo delete "$OWNER/pr-submit-sandbox" --yes; else echo "not deleting any repository: this guide did not create one"; fi
cd /tmp && rm -rf /tmp/d06 /tmp/d06-gate.*
```

The first command is `[EXTERNAL]` and runs only when Step 7 created the repository (the marker file `/tmp/d06/repo-created-by-this-guide` exists): it deletes the sandbox repository with its PR, branches and review threads (it needs the `delete_repo` scope; run `gh auth refresh -s delete_repo` first if `gh` says it is missing). The last removes the local project, its virtual environment, the run-logs and the snapshot files, and the throwaway repository folders Step 5 made (`/tmp/d06-gate.*`, a name only this guide uses). The Tier C sessions stay in Claude Code's own session history, and the hook state and log files they wrote under `~/.claude/state/` and `~/.claude/logs/` stay. No step changed your SuperClaude install.

## Overall result

☐ **PASS**: capability works as documented for master `51f0c9a1` (metadata `6.1.0`)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `master 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 (untagged, version metadata 6.1.0)`
