# E2E Test Guide: `/sc:pr-submit` (`6.4.0`, tag `v6.4.0`, commit `f06c16c61`)

Anchor: v6.4.0 (f06c16c61), version 6.4.0

> **Supersedes** `docs/testing/master-51f0c9a1/user/D06-pr-submit.md`, which stays as history. What changed since that guide: the merge guard now holds the PR as a draft from create or attach until one final decision (it used to hold it only while a fix was unpublished); two new flags, `--frozen-head` and `--worktree <path>`; new halt reason `worktree_invalid`; new report fields `merge_guard_live`, `final_head_reviewed` and `unverified_medium_plus_count`; and one initial review trigger per reviewer right after the baseline. Steps 3 and 5 and Steps 15 and 16 are new; Step 17 replaces the old Step 13.

- **Capability:** `/sc:pr-submit` opens a pull request (PR) on the repository of your `origin` remote, or attaches to one with `--pr <N>`, and at `--monitor 1` to `3` (default 3) watches the Augment and Codex reviews. Level 1 proposes fixes only. Level 2 fixes in your working tree and stops before pushing. Level 3 fixes, pushes one commit per cycle, replies to and resolves the fixed threads, and asks each reviewer to look again. At level 3 it also holds the PR as a draft from create or attach until one final decision (`--merge-guard`, default `draft`). `--frozen-head` makes a run read-only for a PR whose head must not change. `--worktree <path>` runs the whole run in another worktree of the same repository.
- **Audience:** end user
- **Source of truth:** `src/superclaude/commands/pr-submit.md:8,28,39-40,44-98`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (sections "Required Input", "Worktree binding", "Output Contract" and the Wave 0 to Wave 8b bullets; cited below by name because line numbers shift); `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` (sections 2, 4, 6, 7); `src/superclaude/pr_submit/fsm.py` (`parse_args` line 141, `plan_gate_ok` 613, `pr_head_ok` 665, `worktree_same_repo` 692, `push_parent_ok` 711); `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (`gate`); the eight scripts in `src/superclaude/skills/sc-pr-submit-protocol/scripts/`
- **Est. time:** Tier A: 10 minutes. Tier B: 5 to 10 minutes. Tier C: 2 to 4 hours (UNVERIFIED estimate: it depends on reviewer latency and CI run time).

## What each tier needs

| Tier | Steps | Needs | Expected results |
|---|---|---|---|
| A, free and read-only | 1 to 7 | the installed `superclaude`, `gh`, `jq`, `uv`, `git`. No GitHub call, no model | derived from code **and run by the writer at the tag** (Steps 1 to 7: Python, git, `grep` and the scripts, run against a checkout of `v6.4.0`; see the note under "Tier A") |
| B, local files under `/tmp/d06` | 8 | `uv` and a network connection for the first `uv run` | the project files and test result were run by the writer; the GitHub repository creation is UNVERIFIED |
| C, GitHub and a Claude Code session | 9 to 17 | `gh auth login`, a repository you own, a Claude Code session (model use) | UNVERIFIED (not run: needs GitHub), written from the command and protocol files |

The writer never opened a PR or called GitHub. Every Tier C result is what the command file and the protocol say must happen, not something seen.

## Preconditions

- SuperClaude `6.4.0` installed: `superclaude --version` prints `SuperClaude, version 6.4.0`. Also check the files: if you have a checkout of tag `v6.4.0`, `diff ~/.claude/commands/sc/pr-submit.md <checkout>/src/superclaude/commands/pr-submit.md` prints nothing.
- `git`, `gh`, `jq` and `uv` on your `PATH`. The poll scripts stop without `gh` or `jq` (`scripts/poll-augment-review.sh:19-20`).
- Tier C only: `gh auth status` shows you logged in with permission to create a repository and push. Your `git` commit name and email are set. The Augment Code app and the Codex connector (`chatgpt-codex-connector`) are optional: a reviewer that shows no activity is recorded absent and ignored. With neither installed the run ends `terminal_augment_no_response`, so Steps 13, 14 and 17 cannot show the fix path. UNVERIFIED: this guide cannot check which apps your repository has. The `claude` CLI is logged in; every Tier C step uses model tokens.
- `/tmp/d06` does not exist (`[ ! -e /tmp/d06 ] && echo OK` prints `OK`). Every local file this guide creates is under `/tmp/d06` or a `mktemp -d` folder named in the step. No step edits your real `~/.claude`, but each Claude Code session writes its history there, and the hooks that `superclaude install` registers write state and log files under `~/.claude/state/` and `~/.claude/logs/` (no step controls this).
- Tier C creates real state on GitHub: one new repository, one branch, one PR, draft and ready changes, review replies, a fix commit and review trigger comments. Steps are tagged `[EXTERNAL]`. Use only the sandbox repository this guide creates and delete it in Cleanup.
- `/sc:pr-submit` is carried out by Claude following the command and skill files. Expected results check the PR on GitHub, git state and the run-log on disk, plus the exact strings those files fix. Other chat wording is judged on content.

## What you're verifying

- The installed command defaults to level 3, `--max-rounds` 4 with a hard cap of 6, `--poll-interval` minimum 30, `--conflict-max-tier` 0 and `--merge-guard draft`, lists `--frozen-head` and `--worktree`, and does not list `--yes`. The Python core enforces the same bounds, the head-binding check and the push-range check.
- `--frozen-head` caps the effective `--monitor` at 1 and the conflict tier at 0 before anything runs; `--worktree` is accepted by the parser and its same-repository check is true only for a worktree of the same repository.
- The plan gate refuses a branch that touches a plan package whose review failed, and passes a branch that touches none.
- `--monitor 0` only opens the PR (not as a draft). A checkout that is not the PR head stops with `pr_head_mismatch`. `--max-rounds 7` and `--poll-interval 10` are refused.
- `--monitor 1 --pr <N>` proposes and changes nothing. `--monitor 2 --pr <N>` edits only the working tree and stops before pushing. `--monitor 3 --frozen-head` never changes the PR. `--worktree` runs against the folder you name and halts with `worktree_invalid` for a folder that is not a worktree of the same repository.
- A bare `/sc:pr-submit --pr <N>` (level 3) makes the PR a draft at attach, keeps it a draft through every review, fix, push, reply and re-trigger, commits one fix per cycle on top of the PR head, pushes it without force, replies to and resolves the fixed threads, posts one trigger comment per reviewer at the start and one re-review comment per present reviewer after each fix push, and marks the PR ready once, at the final decision, only when every review and check on the final head is answered.

---

## Steps

### Tier A: free checks on your machine

For the Python checks, `PY` is the Python of your `superclaude` install (for example the pipx or `uv tool` virtual environment). The writer ran each Python line from a checkout of `v6.4.0` as `uv run --offline --no-sync python -I -B -c '<same code>'` with a throwaway `HOME`, which loads the same package code; running it with the installed `PY` is UNVERIFIED by the writer.

#### Step 1: The installed command surface `[FREE]`

**Do:**

```bash
superclaude --version
grep -n -e '^| `--monitor {0,1,2,3}` | 3 |' -e '^| `--max-rounds N` | 4 |' -e '^| `--pr <N>` |' -e '^| `--conflict-max-tier' -e '^| `--merge-guard' -e '^| `--frozen-head' -e '^| `--worktree' ~/.claude/commands/sc/pr-submit.md | cut -c1-70
grep -c -e '--yes' ~/.claude/commands/sc/pr-submit.md ~/.claude/skills/sc-pr-submit-protocol/SKILL.md
ls ~/.claude/skills/sc-pr-submit-protocol/scripts/
```

**Expected result:**

- `SuperClaude, version 6.4.0`.
- Seven lines numbered `48:`, `49:`, `55:`, `56:`, `57:`, `58:` and `59:`: `--monitor` default `3`, `--max-rounds` default `4` with "hard cap 6 (reject >6)", `--pr <N>` "Attach to an existing PR", `--conflict-max-tier` default `0`, `--merge-guard` default `draft`, `--frozen-head` default `off`, `--worktree <path>` default `current folder` (source: `src/superclaude/commands/pr-submit.md:48-49,55-59`; the writer ran the same `grep` on the tag's source file and got those seven line numbers).
- Both files report `:0`: `--yes` is not in the command or the skill (writer's run on the tag's source files).
- Eight scripts, in this order: `collect-conflict-evidence.sh`, `finish-merge.sh`, `poll-augment-review.sh`, `poll-ci-checks.sh`, `probe-merge.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh`, `set-draft-state.sh` (writer's `ls` at the tag).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: The core parser's defaults and bounds `[FREE]`

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p([]); print(a.monitor, a.max_rounds, a.poll_interval, a.timeout, a.silence_timeout, a.conflict_max_tier, a.merge_guard)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--max-rounds","7"])' 2>&1 | tail -n 1
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; print(p(["--max-rounds","6"]).max_rounds)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--poll-interval","10"])' 2>&1 | tail -n 1
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--yes"])' 2>&1 | tail -n 1; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

- `3 4 30 600 300 0 draft`: level 3, 4 rounds, 30 s poll, 600 s timeout, 300 s silence timeout, conflict tier 0, merge guard `draft` (source: `src/superclaude/pr_submit/fsm.py:33-45`).
- `ValueError: --max-rounds hard cap is 6` (source: `fsm.py:52,154-155`).
- `6`: the cap itself is accepted.
- `ValueError: --poll-interval minimum is 30 seconds` (source: `fsm.py:51,150-151`).
- `sc:pr-submit: error: unrecognized arguments: --yes`, then `exit=2`: the parser has no `--yes` (source: `fsm.py:97-138`, Python's `argparse`).
- All five outputs were produced by the writer's run against the tag (the `exit=2` was read from a separate run of the same line).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: `--frozen-head` and `--worktree` in the parser `[FREE]` (new)

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p(["--frozen-head"]); print(a.monitor, a.max_rounds, a.poll_interval, a.timeout, a.silence_timeout, a.conflict_max_tier, a.merge_guard, a.frozen_head)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p(["--monitor","3","--frozen-head","--conflict-max-tier","2"]); print(a.monitor, a.conflict_max_tier, a.frozen_head)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p(["--monitor","0","--frozen-head"]); print(a.monitor, a.conflict_max_tier, a.frozen_head)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p(["--monitor","3","--conflict-max-tier","2"]); print(a.monitor, a.conflict_max_tier, a.frozen_head)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; a=p(["--pr","5","--worktree","/tmp/x"]); print(a.worktree, a.pr, a.monitor)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; print(p([]).worktree)'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import FROZEN_HEAD_REPORT as r, PROPOSE_PROMPT as q; print(r); print(q)'
```

**Expected result:**

- `1 4 30 600 300 0 draft True`: with no `--monitor`, `--frozen-head` lowers the default level 3 to 1 and leaves everything else at its default (source: `fsm.py:49,160-163`).
- `1 0 True`: an explicit `--monitor 3` and `--conflict-max-tier 2` are both clamped (level 1, tier 0).
- `0 0 True`: level 0 stays 0 (the clamp is `min(monitor, 1)`).
- `3 2 False`: without `--frozen-head` the same two values pass through unchanged.
- `/tmp/x 5 3`: `--worktree` is stored as given and does not change the level; the parser does not check that the folder exists (the skill does, in Step 5's way).
- `None`: with no `--worktree` the field is empty and the current folder is used.
- Two lines: `head is frozen: nothing was edited, committed, pushed or replied to; fixes belong in a separate pull request or a new commit on the source branch`, then `fix these? y/n`. A frozen-head run prints the first in place of the second (source: `fsm.py:55-62,1032`; `commands/pr-submit.md:58`).
- All seven outputs were produced by the writer's run against the tag (`FROZEN_HEAD_MAX_MONITOR = 1`, `fsm.py:49`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4: The head-binding, push-range and plan-gate checks `[FREE]`

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import pr_head_ok as h; s="a"*40; print(h("test/x", s, "test/x", s, False), h("other", s, "test/x", s, False), h("test/x", s, "test/x", "b"*40, False), h("test/x", s, "test/x", s, True), h("test/x", s, "test/x", s, True, allow_cross_repo=True))'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import push_parent_ok as p; s="a"*40; print(p([s], s), p([s, "b"*40], s), p([], s), p(["b"*40], s))'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import plan_gate_ok as g; print(g("{\"status\":\"ok\",\"refusals\":[]}"), g("{\"status\":\"refused\",\"refusals\":[1]}"), g(""), g("nope"))'
"$PY" -I -B -c 'from superclaude.pr_submit.fsm import worktree_same_repo as w; print(w("/r/.git","/r/.git"), w("/r/.git/","/r/./.git"), w("/r/.git","/q/.git"), w("rel/.git","/r/.git"), w(None,"/r/.git"), w("","/r/.git"), w("null","/r/.git"))'
```

**Expected result:**

- `True False False False True`: the same branch and commit passes; a different branch name fails; a different commit fails; a PR head on a fork fails unless allowed (the skill allows it only below level 3, where nothing is pushed) (source: `fsm.py:638-689`; skill "Wave 0 head binding").
- `True False False False`: a fix commit with exactly one parent equal to the PR head passes; a merge commit (two parents), a root commit (none) and a wrong parent fail (source: `fsm.py:711-729`; skill "Wave 6" pre-push head guard).
- `True False False False`: only a parsed `status: ok` with no refusals passes; a refusal, an empty string and malformed JSON fail closed (source: `fsm.py:613-631`; skill "Wave 0 plan gate").
- `True True False False False False False`: two equal absolute paths pass (also after `normpath`: a trailing slash and a `./` are ignored); different folders, a relative path, `None`, an empty string and `"null"` all fail closed (source: `fsm.py:692-708`). This is the check behind `worktree_invalid`.
- All four lines were produced by the writer's run against the tag.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: The `--worktree` same-repository check on real folders `[FREE]` (new)

The skill decides `worktree_invalid` from two `git` reads and the Step 4 function (skill "Worktree binding", Resolution). This step runs the same reads on three throwaway repositories. Nothing outside the `mktemp` folder is touched.

**Do:**

```bash
PY="$(dirname "$(readlink -f "$(command -v superclaude)")")/python"
T=$(mktemp -d /tmp/d06-wt.XXXXXX) && [ -n "$T" ]
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
git init -q -b main "$T/main" && git -C "$T/main" commit -q --allow-empty -m base
git -C "$T/main" worktree add -q -b feature/x "$T/linked"
git init -q -b main "$T/other" && git -C "$T/other" commit -q --allow-empty -m base
for d in main linked other; do top=$(git -C "$T/$d" rev-parse --show-toplevel); com=$(git -C "$T/$d" rev-parse --path-format=absolute --git-common-dir); echo "$d: top=${top#$T/} common=${com#$T/}"; done
CUR=$(git -C "$T/main" rev-parse --path-format=absolute --git-common-dir)
for d in linked other; do TGT=$(git -C "$T/$d" rev-parse --path-format=absolute --git-common-dir); "$PY" -I -B -c 'import sys; from superclaude.pr_submit.fsm import worktree_same_repo as w; print(sys.argv[1], w(sys.argv[2], sys.argv[3]))' "$d" "$TGT" "$CUR"; done
E=$(mktemp -d /tmp/d06-empty.XXXXXX); git -C "$E" rev-parse --show-toplevel; echo "exit=$?"
```

**Expected result:**

- `main: top=main common=main/.git`, `linked: top=linked common=main/.git`, `other: top=other common=other/.git`: the linked worktree reports its own folder as top but the main repository's `.git` as the shared data folder (the writer ran these reads with the same `git -C ... rev-parse` forms and got the same three folder relations, with the full `/tmp/...` prefix in place of `$T/`).
- `linked True` and `other False`: a linked worktree of the same repository passes; an unrelated repository fails.
- For the empty folder: `fatal: not a git repository (or any of the parent directories): .git` and `exit=128`: the first read fails, which the skill treats as a failed read and halts with `worktree_invalid` (source: skill "Worktree binding": "A failed read, an empty `WT` or a False result → HALT"). git version used by the writer: 2.47.3; the message wording can differ in other versions.
- Cleanup of this step: `cd /tmp && rm -rf /tmp/d06-wt.* /tmp/d06-empty.*`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: The CI-wait preflight and the script argument checks `[FREE]`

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

- A count of at least `1` (`2` on the writer's `gh`), then `ci ok`: both preflight prerequisites hold. If either fails, every `--monitor 1` to `3` run stops before it opens or attaches to a PR and names the missing one (source: skill "Required Input", CI-wait preflight; `commands/pr-submit.md:30`).
- `poll-augment-review: missing/invalid --pr <N>`, `exit=2` (source: `poll-augment-review.sh:18`).
- `poll-ci-checks: missing required --pr <N>`, `exit=2` (source: `poll-ci-checks.sh:43`).
- `retrigger-review: invalid --pr value (must be a positive integer): abc`, `exit=2` (source: `retrigger-review.sh:41`).
- `set-draft-state: missing mode (--read or --to draft|ready)`, `exit=2` (source: `set-draft-state.sh:71`).
- `set-draft-state: invalid --pr value (must be a positive integer): abc`, `exit=2` (source: `set-draft-state.sh:70`).
- `reply-resolve-thread: missing/invalid --comment-id <ID>`, `exit=2` (source: `reply-resolve-thread.sh:47`).
- No script reaches `gh` or the network. All messages were produced by the writer's run of the tag's scripts (run with a throwaway `HOME` from the checkout; the `gh pr checks --help` count was `2` on the writer's `gh`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: The plan gate `[FREE]`

The skill runs this gate before it opens or attaches to any PR, except with `--frozen-head`, which skips it (skill "Wave 0 plan gate" and "Wave 0 frozen head"). It is read-only. The commands build a throwaway git repository in a `mktemp` folder, so nothing outside that folder is touched.

**Do:**

```bash
R=~/.claude/skills/sc-workflow-protocol/scripts/remediate.py
G=$(mktemp -d /tmp/d06-gate.XXXXXX) && [ -n "$G" ] && cd "$G" && {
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
  rm -rf -- "${P:?}"
  uv run --no-project "$R" gate --root . 2>&1 >/dev/null; echo "exit=$?"
}
```

**Expected result:**

- A: `{"status":"ok","refusals":[]}` then `exit=0`.
- B: `{"status":"refused","refusals":["E-PLAN-REVIEW-FAIL","E-PLAN-CONTRACT"]}` then `exit=1`. Then two error lines on stderr: `E-PLAN-REVIEW-FAIL: TASK-WF-demo-20260101-000000: review_verdict: is 'FAIL', not PASS` and `E-PLAN-CONTRACT: TASK-WF-demo-20260101-000000: reviewed_plan_sha256: a review verdict is present but the reviewed plan digest is absent`.
- C: one error line `E-PLAN-CONTRACT: no --base given and refs/remotes/origin/HEAD is not set; pass --base <ref>`, then `exit=1`.
- In a real run a refusal makes `/sc:pr-submit` halt before anything is created, status `terminal_halted`, reason `plan_gate_refused`, naming each refused package (source: skill "Wave 0 plan gate"; `remediate.py`, `gate`). A, B and C were run by the writer against the tag's `remediate.py` (with `--offline` added to `uv run` and a throwaway `HOME`). The halt itself is UNVERIFIED (not run: needs a Claude Code session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local files under /tmp/d06

#### Step 8: Build the sandbox project `[LOCAL-WRITE]`

The sandbox is a tiny Python project that passes the three validation gates the skill runs at level 2 and 3: targeted `uv run pytest`, `make lint` and `uv run ruff format --check src/ tests/` (skill "VAL"). Its seeded defect (`average` divides by `len(values) - 1`) is in the PR diff only, so a reviewer can flag it while every gate stays green.

**Do:** (needs a network connection for the first `uv run`). Run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest.

```bash
[ ! -e /tmp/d06 ] || { echo "STOP: remove /tmp/d06 first; do not paste the rest of this block"; false; }
mkdir -p /tmp/d06/sbx/src/sandbox /tmp/d06/sbx/tests && cd /tmp/d06/sbx && {
git init -q -b main .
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
}
```

**Expected result:** `1 passed in <time>s`, `All checks passed!`, `3 files already formatted`, two commits (`feat: add average` then `chore: sandbox skeleton`) and an empty `git status --porcelain`. The seeded defect is in `src/sandbox/calc.py` and the test passes before and after a fix, so the validation gates can pass (source: the writer ran this exact project in a throwaway folder at the tag: `1 passed in 0.01s`, `All checks passed!`, `3 files already formatted`, and the two commits; skill "VAL"). Whether a reviewer flags the defect is UNVERIFIED.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: GitHub, reviewers and interactive Claude Code sessions

Every step below acts on a real PR, so each is tagged `[EXTERNAL]`, and each runs an interactive Claude Code session (model tokens). Steps 13, 14 and 17 can take tens of minutes each. Start every session with `cd /tmp/d06/sbx && claude` (Step 16 names its own folder), type the `/sc:` line exactly as shown, and allow the `gh`, `git`, `uv` and `make` calls Claude Code asks about inside `/tmp/d06/sbx`. All Tier C expected results are UNVERIFIED (not run: needs GitHub), derived from the files named in each step.

After Step 10, set `N` (and `OWNER`, if this terminal is not the one that ran Step 9) in your first terminal and define this snapshot helper there:

```bash
cd /tmp/d06/sbx && B=$(cat /tmp/d06/branch) && OWNER=$(gh api user -q .login) && N=<PR number from Step 10>
snap() { gh pr view "$N" --repo "$OWNER/pr-submit-sandbox" --json url,state,isDraft,headRefName,headRefOid,commits --jq '"\(.url) \(.state) draft=\(.isDraft) \(.headRefName) \(.headRefOid) commits=\(.commits|length)"'; echo "issue_comments=$(gh api "repos/$OWNER/pr-submit-sandbox/issues/$N/comments?per_page=100" --jq length) review_comments=$(gh api "repos/$OWNER/pr-submit-sandbox/pulls/$N/comments?per_page=100" --jq length)"; }
```

The first `snap` line must always start with `https://github.com/<OWNER>/pr-submit-sandbox/pull/`.

#### Step 9: Create the sandbox repository and publish the branch `[EXTERNAL]`

**Do:**

```bash
cd /tmp/d06/sbx && B=$(cat /tmp/d06/branch) && OWNER=$(gh api user -q .login) && [ -n "$B" ] && [ -n "$OWNER" ] && {
echo "$OWNER"
if gh repo view "$OWNER/pr-submit-sandbox" >/dev/null 2>&1; then echo "STOP: $OWNER/pr-submit-sandbox already exists and is not yours to reuse. Do NOT run the rest of this block or the repository delete in Cleanup; pick another name everywhere in this guide."; else
  gh repo create "$OWNER/pr-submit-sandbox" --private --source . --remote origin && touch /tmp/d06/repo-created-by-this-guide
fi
if test -e /tmp/d06/repo-created-by-this-guide; then
  git push -q origin main && git push -q -u origin "$B"
else
  echo "STOP: the sandbox repository was not created by this guide; do not continue (the pushes below were skipped)"
fi
git remote -v
git ls-remote --heads origin
}
```

**Expected result:** UNVERIFIED (not run: needs GitHub). The whole block is one group behind `cd /tmp/d06/sbx && ... $B and $OWNER set`: if the folder from Step 8 is missing or `gh` has no login, nothing in it runs and nothing is printed, so no repository is created from another folder. `gh repo create` makes `<OWNER>/pr-submit-sandbox` and adds it as `origin` without pushing. `git remote -v` shows only `origin` pointing at that repository. `git ls-remote --heads origin` prints two lines: `refs/heads/main` (the skeleton commit) and `refs/heads/test/d06-pr-submit` (with the same `<sha>` as `git rev-parse HEAD`). Because `main` holds only the skeleton commit, the PR has a diff. The command does not push the branch for you: it opens a PR from an existing head with `gh pr create --head <head>` (source: skill "Wave 0"; the repository creation and push are standard `gh` and `git` behaviour, UNVERIFIED here).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: `--monitor 0` opens the PR and nothing else `[EXTERNAL]`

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

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- Claude resolves the repository from `origin`, runs the plan gate (Step 7, status `ok`), opens the PR with `gh pr create --repo <OWNER>/pr-submit-sandbox --base main --head test/d06-pr-submit ...` (no `--draft`: the command carries `--draft` only at level 3 with the guard on), verifies the returned URL and stops. At level 0 the state machine never leaves idle (source: skill "Wave 0", "Wave 0 plan gate"; `commands/pr-submit.md:25,35`).
- `snap` prints `https://github.com/<OWNER>/pr-submit-sandbox/pull/<N> OPEN draft=false test/d06-pr-submit <sha> commits=1`, then comment counts (any comments come from reviewer apps that review on PR open). The base line is `main cross=false`.
- `ls: cannot access '.dev/pr-monitor': No such file or directory`: level 0 never arms the monitor, so no run-log is written (source: skill "Wave 0"; `fsm.py:91-94`, `armed` is true only at level 1 and above).
- FAIL if the URL has an owner other than yours, if `draft=true`, or if `gh pr list --repo "$OWNER/pr-submit-sandbox" --head "$B" --state all --json number --jq length` prints anything but `1`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: A checkout that is not the PR head stops with `pr_head_mismatch` `[EXTERNAL]`

**Do:** `cd /tmp/d06/sbx && { snap > /tmp/d06/before11 && git switch -q -c d06-other; }` (the `cd` makes the `git switch` run in the sandbox repository and nowhere else), then in a session:

```text
/sc:pr-submit --monitor 1 --pr <N>
```

After it stops, `/exit`, then:

```bash
cd /tmp/d06/sbx && {
  snap | diff /tmp/d06/before11 - && echo "PR unchanged"
  ls .dev/pr-monitor 2>&1
  git switch -q "${B:?}" && git branch -q -D d06-other && git branch --show-current
}
```

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- The run halts before monitoring with status `terminal_halted`, reason `pr_head_mismatch`, and a message that PR #`<N>`'s head `test/d06-pr-submit`@`<sha>` does not match your checkout `d06-other`@`<sha>`. It tells you not to close the PR, to check out the head branch and make it equal the PR head, then to re-run with `--pr <N>` (source: skill "Wave 0 head binding" and the Error Handling row; `commands/pr-submit.md:28`; check function from Step 4). The wording is Claude's; those elements must be there.
- `PR unchanged`; `.dev/pr-monitor` still does not exist (the head binding runs before Wave 1 creates the run-log at levels below 3); the last line is `test/d06-pr-submit`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: `--max-rounds 7` and `--poll-interval 10` are refused `[EXTERNAL]`

**Do:** `snap > /tmp/d06/before12`, then in a session:

```text
/sc:pr-submit --monitor 1 --pr <N> --max-rounds 7
```

`/exit`, then in a second session:

```text
/sc:pr-submit --monitor 1 --pr <N> --poll-interval 10
```

`/exit`, then `snap | diff /tmp/d06/before12 - && echo "PR unchanged"; ls .dev/pr-monitor 2>&1`.

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session). Each run refuses its flag before attaching. The first names the hard cap of 6 (the core's text is `--max-rounds hard cap is 6`, `fsm.py:52`; "Reject `> 6`", skill "Required Input"). The second names the 30-second minimum (`--poll-interval minimum is 30 seconds`, `fsm.py:51`). UNVERIFIED: the chat wording, because the skill does not run the Python parser itself. `PR unchanged` and no `.dev/pr-monitor` folder. FAIL if a monitor starts.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: `--monitor 1 --pr <N>` proposes and changes nothing `[EXTERNAL]`

**Do:** wait until any reviewer apps you installed have posted their first review on the PR (open the PR page). Then `snap > /tmp/d06/before13; git rev-parse HEAD`, and in a session (the shortened timeouts keep a no-reviewer run short):

```text
/sc:pr-submit --monitor 1 --pr <N> --silence-timeout 60 --timeout 180
```

When it asks `fix these? y/n`, answer `n`. When it reports its final status, `/exit`, then:

```bash
snap | diff /tmp/d06/before13 - && echo "PR unchanged"
git status --porcelain; git rev-parse HEAD
ls .dev/pr-monitor/pr-"$N"-*/
jq -r '.event_type + " " + (.reviewer // "")' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl | sort | uniq -c
```

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- The preflight (Step 6) and the head binding pass, and the monitor arms once (source: skill "Required Input", "Wave 0 head binding", "Wave 1").
- A run folder `.dev/pr-monitor/pr-<N>-<timestamp>/` holding `monitor-run-<N>.jsonl` (the authoritative log) and possibly `state.snapshot.json` (source: `src/superclaude/pr_submit/run_log.py:88-89`). The event list includes `monitor_armed` (`models.py:50`). The folder is ignored by git (the sandbox `.gitignore` from Step 8). No `draft_guard_requested` row exists: the guard acts only at level 3.
- With verified findings of Medium severity or higher: Claude shows the diagnosis, asks exactly `fix these? y/n`, applies no edit and ends with status `proposed` (source: `fsm.py:55`; skill "Wave 4"; status list `commands/pr-submit.md:64`). Low or Nit findings are only reported.
- The report lists each reviewer as `present`, `absent` or `incomplete` (skill "Output Contract"). A reviewer that never shows activity is recorded with a `reviewer_absent` event and ignored (skill Error Handling).
- With no reviewer app responding: the status is `terminal_augment_no_response`, with advice to check the app's trigger mode, allowlist and quota and to comment `augment review` by hand. Level 1 never posts a comment itself: the single silence poke exists only at level 3 (`fsm.py:830-831`, `monitor_ordinal >= 3`). After that the skill waits on PR checks; a sandbox with no workflows has none, which the skill treats as no Actions, not as a clean review. This is Inconclusive for the fix path, not a FAIL.
- `PR unchanged` (including `draft=false`: the guard does nothing below level 3), an empty `git status`, and `HEAD` equal to the value printed before: level 1 edits, commits, pushes and posts nothing (`commands/pr-submit.md:127`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14: `--monitor 2 --pr <N>` fixes locally and stops before pushing `[EXTERNAL]`

**Do:** `snap > /tmp/d06/before14; git rev-parse HEAD`, then in a session:

```text
/sc:pr-submit --monitor 2 --pr <N>
```

When it reports its final status, `/exit`, then:

```bash
snap | diff /tmp/d06/before14 - && echo "PR unchanged"
git status --porcelain; git rev-parse HEAD; git diff --stat
```

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- For verified Medium-or-higher findings: Claude applies the fixes in the working tree, runs the validation gates in order (targeted `uv run pytest`, `make lint`, `uv run ruff format --check src/ tests/`), then halts with status `halt_before_push`: no commit, no push, no reply. Before the first edit it records the files you had already changed, so a fix never silently mixes with your own work (source: skill "Wave 4", "Wave 5", "VAL"; `commands/pr-submit.md:37,64`). The run also prints `PR #<N> is still mergeable; this run's fixes are local only.` (source: skill "Output Contract", `merge_guard` row; `commands/pr-submit.md:87`).
- `PR unchanged` (including `draft=false`: the merge guard acts only at level 3, `commands/pr-submit.md:87`); `git status` lists the edited files (for the seeded defect, ` M src/sandbox/calc.py`); `HEAD` is unchanged; `git diff --stat` shows the fix.
- If a validation gate fails on a check unrelated to the fix, the run stops without pushing; record the failing gate as a note, not a `/sc:pr-submit` FAIL.
- With no reviewer findings there is nothing to fix and no local edit; that is Inconclusive, not FAIL.
- FAIL if a commit was made, anything was pushed or a comment was posted.

Then discard the local fix so the next steps start from the PR head. Run this only in the sandbox clone (the `cd` fails, and nothing is discarded, anywhere else): `cd /tmp/d06/sbx && { git restore --staged --worktree . && git status --porcelain; }` (remove by hand any untracked file it still lists).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15: `--frozen-head` reads and reports, and changes nothing `[EXTERNAL]` (new)

**Do:** `snap > /tmp/d06/before15; git rev-parse HEAD`, then in a session (the typed `--monitor 3` is the repo rule for this flag and is clamped to 1; the shortened timeouts keep a no-reviewer run short):

```text
/sc:pr-submit --monitor 3 --frozen-head --pr <N> --silence-timeout 60 --timeout 180
```

When it reports its final status, `/exit`, then:

```bash
snap | diff /tmp/d06/before15 - && echo "PR unchanged"
git status --porcelain; git rev-parse HEAD
jq -r '.event_type' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl | grep -c -E '^(draft_guard_requested|draft_guard_settled|push_decision|push_initiated|push_completed|reply_posted|thread_resolved|rereview_requested)$'
```

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- The run arms at level 1, polls both reviewers, classifies, verifies and diagnoses, and does not run the plan gate (source: skill "Wave 0 frozen head"; `commands/pr-submit.md:58`; Step 3 for the clamp).
- With verified findings: status `proposed`, and the report says the head is frozen and the fixes belong in a separate pull request or a new commit on the source branch; it does not print `fix these? y/n` (source: skill "Output Contract", frozen-head paragraph; `fsm.py:59-62,1032`). `push_count`, `reply_count` and `applied_edits` are 0. A run that ends `proposed` with verified findings does not wait for CI.
- `PR unchanged`, including the draft flag and both comment counts: a frozen run posts no trigger comment, no re-trigger and no silence poke, and makes no draft or ready call. An empty `git status` and the same `HEAD`.
- The last command prints `0`: none of the write events of the guard, the push triad, replies, resolves or re-triggers is in the run log.
- With no reviewer response the status is `terminal_augment_no_response` and nothing is posted (the silence poke needs level 3, `fsm.py:830-831`). Inconclusive for the findings path, not a FAIL.
- FAIL if the PR, its comments, its draft state or the branch changed.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16: `--worktree <path>` runs in another worktree, and a bad path halts `[EXTERNAL]` (new)

This step needs the PR branch checked out in a second worktree while the session starts in a folder on `main`.

**Do:**

```bash
cd /tmp/d06/sbx && {
  snap > /tmp/d06/before16
  git switch -q main && git worktree add -q /tmp/d06/wt "${B:?}" && git -C /tmp/d06/wt branch --show-current
  mkdir -p /tmp/d06/not-a-worktree && git -C /tmp/d06/not-a-worktree init -q -b main
}
```

In a session started in `/tmp/d06/sbx` (now on `main`):

```text
/sc:pr-submit --monitor 1 --pr <N> --worktree /tmp/d06/wt --silence-timeout 60 --timeout 180
```

Answer `n` to `fix these? y/n`, `/exit`, then in a second session in the same folder:

```text
/sc:pr-submit --monitor 1 --pr <N> --worktree /tmp/d06/not-a-worktree
```

`/exit`, then:

```bash
cd /tmp/d06/sbx && {
  snap | diff /tmp/d06/before16 - && echo "PR unchanged"
  ls /tmp/d06/sbx/.dev/pr-monitor/; ls -d /tmp/d06/wt/.dev/pr-monitor 2>&1
  git -C /tmp/d06/sbx branch --show-current; git -C /tmp/d06/wt status --porcelain
  git worktree remove --force /tmp/d06/wt && rm -rf /tmp/d06/not-a-worktree && git switch -q "${B:?}" && git branch --show-current
}
```

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- First line prints `test/d06-pr-submit`: the worktree holds the PR branch.
- First session: the path passes the same-repository check (Step 5), and the head binding reads the branch and commit from `/tmp/d06/wt`, not from the folder the session started in, so it passes although `/tmp/d06/sbx` is on `main` (without `--worktree` the same line would stop with `pr_head_mismatch`, Step 11). Every `git`, `make` and `uv` call and the plan gate act on `/tmp/d06/wt`. The run ends like Step 13 (`proposed`, or `terminal_augment_no_response` with no reviewer) (source: skill "Worktree binding", Resolution, "Every command runs in `$WT`" and "Head binding"; `commands/pr-submit.md:28,59`).
- Second session: `terminal_halted`, reason `worktree_invalid`, before anything is created, with a message that the path is not a worktree of this repository, to pass the folder where the PR branch is checked out or to run the command from that folder (source: skill "Worktree binding" and Error Handling; the check is Step 5's `worktree_same_repo`). No PR change and no run folder is made by this session (the run-log appears only after the check passes).
- `PR unchanged`. The run folder from the first session is under `/tmp/d06/sbx/.dev/pr-monitor/` (the run log stays in the folder the command was started from); the `ls -d` for `/tmp/d06/wt/.dev/pr-monitor` prints `ls: cannot access '/tmp/d06/wt/.dev/pr-monitor': No such file or directory`. The worktree is clean (empty `git status --porcelain`). The last line prints `test/d06-pr-submit`.
- The wording of both sessions is Claude's; the reason names and the facts above must be there.
- FAIL if any run file appears inside `/tmp/d06/wt`, if the PR changed, or if the bad path did not stop the run.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17: A bare `/sc:pr-submit --pr <N>` runs level 3, holds the PR as a draft from attach to the final decision, and pushes `[EXTERNAL]` (replaces the old Step 13)

**Do:** `snap > /tmp/d06/before17; OLD=$(git rev-parse HEAD); echo "$OLD"`. In a second terminal, watch the draft state while the session runs: `while true; do date +%T; gh pr view "$N" --repo "$OWNER/pr-submit-sandbox" --json isDraft -q .isDraft; sleep 20; done` (stop it with Ctrl-C afterwards). The PR is ready (`draft=false`) when you start. Then in a session:

```text
/sc:pr-submit --pr <N>
```

Let it run until it reports its final status, `/exit`, then:

```bash
snap
git fetch -q origin && git log --format='%h parent=%p %s' "$OLD..origin/$B"
gh api "repos/$OWNER/pr-submit-sandbox/issues/$N/comments?per_page=100" --jq '.[] | select(.body | test("^(auggie review|@codex review)$")) | .body'
jq -c 'select(.event_type=="draft_guard_requested" or .event_type=="draft_guard_settled") | {event_type, cycle_id, to, purpose, outcome, cause}' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl
jq -c 'select(.event_type=="rereview_requested") | {cycle_id, reviewer}' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl
jq -r '.event_type' .dev/pr-monitor/pr-"$N"-*/monitor-run-"$N".jsonl | grep -E '^(push_decision|push_initiated|push_completed|reply_posted|thread_resolved)$' | sort | uniq -c
```

**Expected result:** UNVERIFIED (not run: needs GitHub and a Claude Code session).

- No `--monitor` means level 3 (source: `fsm.py:33`; `commands/pr-submit.md:25,48`).
- **Draft from attach.** `--pr <N>` makes the PR a draft first, before the plan gate: your watch flips from `false` to `true` right at the start and stays `true` through every review, fix, push, reply, re-trigger and the CI wait. It does not flip back to `false` after a fix push (that was the old behaviour). The run log opens with `draft_guard_requested` (`cycle_id` `run`, `to` `draft`, `purpose` `attach`) and `draft_guard_settled` (`outcome` `confirmed`) (source: `commands/pr-submit.md:89`; skill "Wave 0 create-or-attach engage"; `refs/merge-guard.md` section 2, Attach path). Once the engage settles, the run prints the clear command `gh pr ready <N> --repo <OWNER>/pr-submit-sandbox` (the wording around it is Claude's).
- **Initial triggers.** Right after the baseline, before any finding exists, the run posts one trigger comment per configured reviewer: `auggie review` and `@codex review`. They are in the comment list of the third command and in the fifth command as two rows with `cycle_id` `run` (one per reviewer). This is not counted as a re-review round (source: skill "Wave 1 initial triggers"; `refs/merge-guard.md` section 2, "Initial review triggers"; `reviewers.py:64-70` for the two phrases).
- **Fix cycles.** With a verified Medium-or-higher finding routed to a fix, `git log "$OLD..origin/$B"` lists one fix commit per remediation cycle, at most 4 (the default `--max-rounds`), oldest first. The first one's `parent=` is `$OLD` and each later one's parent is the commit before it. `$OLD` is still on the branch, so nothing was force-pushed, and `main` did not move (source: skill "Wave 6": one commit per cycle staging only the edited paths, pushed only when it is exactly one commit on top of the PR head and never forced; `fsm.py:711-729`). The PR stays a draft during each push. After each fixing push, one re-review comment per present reviewer follows the reply and resolve, so those comments are posted while the PR is a draft (source: skill "Wave 6 merge guard"). The last `jq` line shows `push_decision`, `push_initiated` and `push_completed` per push and `reply_posted` and `thread_resolved` per fixed thread; the `rereview_requested` rows with `cycle_id` `fix-1`, `fix-2` follow the `run` rows (source: `models.py:73-78,89`; `refs/merge-guard.md` section 2, cycle ids).
- **One final decision.** The PR is marked ready only once, at the end, and only on the path that would report clean: the reviewers are clean or report-only, CI is clean (or the repository has no workflows, which the sandbox has) and the final `mergeable` re-read does not conflict. Before that call the run replies to every bot finding thread that has no reply (a fixed one cites the fix SHA; a Low or Nit finding "not changed: Low/Nit, report-only"; an unverified one "not established: ..."). The run log shows a `draft_guard_requested` row with `to` `ready` and `purpose` `final`, then `draft_guard_settled` with `outcome` `confirmed`. After that call the run keeps watching for late reviews (the post-ready window): a new verified Medium-or-higher finding, a moved head or an armed auto-merge puts the PR back to `draft` (a `to` `draft` request with `purpose` `post_ready`) (source: `commands/pr-submit.md:90`; `refs/merge-guard.md` section 4).
- **Final report.** The report gives a status from the list in `commands/pr-submit.md:64`, the `reviewers` map, and these fields (skill "Output Contract"): `merge_guard` (`released` after a clean final release; `held` with the reason and the clear command `gh pr ready <N> --repo <OWNER>/pr-submit-sandbox` for every other exit), `merge_guard_live` (the PR's live state at the exit, printed first when it disagrees with `merge_guard`), `final_head_reviewed` (`yes`, `no` or `unknown`) and `unverified_medium_plus_count`. After the review loop it waits for PR checks; a CI run longer than `--timeout` ends that wait, which is a note, not a FAIL.
- **Final `snap`.** `draft=false` and `merge_guard: released` only after a clean final release. Any other outcome (a validation failure, a halt before the push, the round cap, no reviewer response, a hold at the final decision, a ready call that could not be confirmed) leaves `draft=true` with `merge_guard: held` and the reason (source: `refs/merge-guard.md` section 6 and its outcome table).
- **No reviewer response.** The initial triggers are still posted. The run ends `terminal_augment_no_response`; at level 3 it posts one `augment review` comment once the silence window passes (`fsm.py:830-831`), nothing is fixed, the final decision is never reached and the PR stays `draft=true` with `merge_guard: held`. Inconclusive for the fix path, not a FAIL.
- FAIL if `$OLD` is gone from the branch, any commit landed on `main`, a cycle pushed more than one commit, a thread was resolved without a pushed fix, your watch shows `false` before the run log has the `to` `ready` request with `purpose` `final`, any `to` `ready` request has another purpose, the PR ended as a draft with no `merge_guard: held` report, or any PR outside your sandbox repository was touched.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional but recommended)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `"$PY" -I -B -c 'from superclaude.pr_submit.fsm import parse_args as p; p(["--monitor","4"])' 2>&1 \| tail -n 1` (set `PY` as in Step 2) | `sc:pr-submit: error: argument --monitor: invalid choice: 4 (choose from 0, 1, 2, 3)` (writer's run; the bracket wording can differ with your Python version) | `fsm.py:100-102` | ☐ |
| `[FREE]` Same with `p(["--conflict-max-tier","3"])` | `error: argument --conflict-max-tier: invalid choice: 3 (choose from 0, 1, 2)` | `fsm.py:123-129` | ☐ |
| `[FREE]` Same with `p(["--merge-guard","maybe"])` | `error: argument --merge-guard: invalid choice: 'maybe' (choose from 'draft', 'off')` | `fsm.py:130-135` | ☐ |
| `[FREE]` Same with `p(["--pr","0"])` | `ValueError: --pr must be a positive PR number` | `fsm.py:158-159` | ☐ |
| `[FREE]` Same with `p(["--frozen-head","x"])` | `error: unrecognized arguments: x`: the flag takes no value | `fsm.py:136`; `commands/pr-submit.md:58` | ☐ |
| `[FREE]` Same with `print(p(["--silence-timeout","900","--timeout","600"]).silence_timeout)` | `600`: the silence timeout is clamped to `--timeout` | `fsm.py:169`; `commands/pr-submit.md:52` | ☐ |
| `[EXTERNAL]` Run Step 17 with `--merge-guard off` | The run prints `Remediation is unprotected: --merge-guard off.` once, never makes the PR a draft and posts no initial trigger comment; `merge_guard` reports `off` | `commands/pr-submit.md:57`; skill "Wave 0 merge-guard hook" | ☐ |
| `[EXTERNAL]` Make the PR a draft by hand first (`gh pr ready "$N" --repo "$OWNER/pr-submit-sandbox" --undo`), then run Step 17 | The run treats the draft as yours: it makes no draft call and never marks the PR ready; `merge_guard` reports `off`, and the settle row has cause `already_draft` | `commands/pr-submit.md:89`; `refs/merge-guard.md` section 2 (`SKIP_ALREADY_DRAFT`) and section 6 | ☐ |
| `[EXTERNAL]` In the checkout leave a merge in progress (for example `git merge --no-commit --no-ff <a branch that changes the same file>` so it stops with conflicts; undo it afterwards with `git merge --abort`), then run Step 13 | Halts before creating or attaching: `terminal_halted`, reason `foreign_op_in_progress`; finish or abort the merge, then re-run | skill "Wave 0" and Error Handling | ☐ |
| `[EXTERNAL]` Before Step 17, make a local commit on top of the PR head and do not push it | Halts at the pre-push guard with `terminal_halted`, reason `push_range_mismatch`; nothing pushed; the message lists the other local commits; the PR is left a draft with `merge_guard: held` | skill "Wave 6" and Error Handling; `fsm.py:711-729`; `refs/merge-guard.md` section 6 | ☐ |
| `[EXTERNAL]` Interrupt Step 17 with Esc while it waits, then run `/sc:pr-submit --resume <repo>/.dev/pr-monitor/pr-<N>-<ts>/monitor-run-<N>.jsonl` | It rebuilds its state from the run-log and continues; a PR left held as a draft by the earlier run is reported, or its post-ready window reopened, first; no ready call is made except through the final decision; no second push of the same fix. A run that used `--frozen-head` stays frozen on resume, because the run log records it (`rebuild_state()["frozen_head"]`, `run_log.py:215-217`); type `--worktree` again if the first run used it: the run log does not record it | `commands/pr-submit.md:41,58,59,118`; `run_log.py:215-217`; `refs/merge-guard.md` section 7 (rows 3a, 3b) | ☐ |
| `[EXTERNAL]` A PR whose branch conflicts with `main`, run at `--monitor 1` with the default `--conflict-max-tier` | The run reports a per-path conflict plan and does not edit or resolve anything (cap 0 detects and reports only) | `commands/pr-submit.md:56,66-68` | ☐ |

## Cleanup

```bash
if test -e /tmp/d06/repo-created-by-this-guide; then gh repo delete "$OWNER/pr-submit-sandbox" --yes; else echo "not deleting any repository: this guide did not create one"; fi
cd /tmp && rm -rf /tmp/d06 /tmp/d06-gate.* /tmp/d06-wt.* /tmp/d06-empty.*
```

The first command is `[EXTERNAL]` and runs only when Step 9 created the repository (the marker file `/tmp/d06/repo-created-by-this-guide` exists): it deletes the sandbox repository with its PR, branches and review threads (it needs the `delete_repo` scope; run `gh auth refresh -s delete_repo` first if `gh` says it is missing). The last removes the local project, its virtual environment, the run-logs and the snapshot files, the worktree of Step 16, and the throwaway repository folders Steps 5 and 7 made (`/tmp/d06-wt.*`, `/tmp/d06-empty.*`, `/tmp/d06-gate.*`, names only this guide uses). The Tier C sessions stay in Claude Code's own session history, and the hook state and log files they wrote under `~/.claude/state/` and `~/.claude/logs/` stay. No step changed your SuperClaude install.

## Overall result

☐ **PASS**: capability works as documented for `6.4.0` (tag `v6.4.0`)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 f06c16c616e3ad767b18319465cbd1cb9be7d78c (version 6.4.0)`
