# Codebase context: branch names in IronClaude (read 10 Dec 2026)

> Correction after the debate: the 97-file count below is the first census. The analyzer variant found 6 false positives and 1 miss; the corrected figures are 92 real files (a 11, a-test 44, b 9, c 23, d 5; 59 name `integration`, 65 name `master`; 4 mirrors). `inventory.tsv` holds the corrected table, `inventory-census-raw.tsv` the first one. See `merged-requirements.md` section 3.

Source: this worktree, HEAD 8ba750f63 = `origin/integration` (checked: `git rev-parse`). `origin/master` is 51f0c9a13. `refs/remotes/origin/HEAD` points to `origin/master` (GitHub default branch is `master`). Tool tier: `primary` for the facts below (git grep and file reads, no MCP needed).

## 1. The census (how to rerun: `enrichment/census.sh`, rows in `enrichment/inventory.tsv`)

The brief says about 85 files name `integration` and about 74 name `master`. A loose word search says otherwise (`\bintegration\b` hits 313 files, mostly the English noun and the pytest marker; `\bmaster\b` 119). I used a strict search for explicit branch forms: `origin/<b>`, `refs/heads/<b>`, `<b> branch`, `branch <b>`, `--base <b>`, `into|against|onto|rebase|checkout <b>`, `branches: [..<b>..]`, arrows, and quoted literals in `.py`/`.sh`. Excluded: `.dev/`, `docs/testing`, `docs/releases`, `CHANGELOG.md`, `.github/rulesets/other-repos/` (other repos' rulesets).

Result: 97 real files (after removing 5 false positives where "integration" is the noun: `src/superclaude/commands/document.md`, its two mirrors, `commands/sc-implement.md`, and the `staging -> prod` line in `GFxAI_Master_Documentation_Template.md`). 63 name `integration`, 66 name `master`, none names `staging` as a branch yet. The strict count lands near the brief's figures; exact equality is not claimed (different regex).

| Kind | What | Files | Of which tests/fixtures to leave alone |
|---|---|---|---|
| a, code | Python and shell that run | 12 (9 originals + 3 mirrors) | |
| a, tests | tests | 46 | 11 recorded JSON fixtures; the rest are about 14 that assert this repo's real names and about 20 that build their own temp repo (`git init -b master`) or quote old issue text |
| b | skills, commands, core text the model reads | 10 (8 + 2 mirrors) | |
| c | docs | 24 | |
| d | GitHub reads these | 5 (2 ruleset JSON, 3 workflows) | |

Mirrors: `plugins/superclaude/**` is a tracked copy of `src/superclaude/**` (144 files) and the top-level `commands/`, `skills/`, `agents/` are older copies. 5 real rows are mirrors; each hits a source row twice.

Promotion-path files (describe daily to release): 12, not 29. They are `docs/developer-guide/{release-procedure,branch-protection,documentation-index,README,contributing-code}.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `.github/workflows/README.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5` ("every pull request into `integration` or `master` needs one approving review"), `scripts/complexity_facts.py:32` (`_RELEASE_BRANCHES = ("integration","master","main")`, a pull request whose head is one of these is a release PR), `tests/docs/test_release_procedure.py`, `tests/docs/test_branch_protection_rulesets.py`.

## 2. Where names are code that decides things (kind a)

- `src/superclaude/hooks/scripts/launch-level-pre-push.sh:19` `L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration)`
- `src/superclaude/hooks/scripts/launch-level-guard.sh:60` (text), `:873` (`master | main | integration) LL_CLASSES+='PROTECTED '`)
- `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py:36` `PROTECTED_BRANCHES = ("master", "main", "integration")`; `refs/safety.md:7,14,37` repeat it; the preflight already adds the target of `refs/remotes/origin/HEAD` (`safety.md:14`).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1508` self-test of the pre-push hook over `refs/heads/{main,master,integration}`.
- `scripts/apply_org_rulesets.py:35,40` `BRANCH_RULES_FILE = "protect-master.json"`, `FIXED_BRANCHES = ("integration", "master")`; `render_branch(branch)` (`:69-77`) copies `protect-master.json` and only changes `name`.
- `src/superclaude/cli/issue_watch/defaults.py:28` `APPROVERS_BRANCH = "integration"` (a daily-branch reader).
- `src/superclaude/cli/reflect/config.py:42-44` `_DEFAULT_BASE_BRANCH = "integration"`, with a comment that `master` "would compute the WRONG base".
- Already branch-neutral: `src/superclaude/commands/pr-submit.md:51` (`--base` defaults to the repo's `defaultBranchRef`), `sc-post-release-protocol/SKILL.md:348` (`--base <default-branch>`), `pr_submit/fsm.py:694` ("not a literal master assumption"). Consequence: with `origin/HEAD` = `master` (RELEASE), pr-submit's default base is RELEASE, but daily work must target DAILY. CLAUDE.md therefore names `--base integration` in the fallback command (`CLAUDE.md` Fallback block).

## 3. Kind d, files GitHub reads

- `.github/rulesets/protect-integration.json` and `protect-master.json` differ only in `name` and `ref_name.include` (diff after replacing both names with X is empty). `protect-release-tags.json` targets `refs/tags/v*`.
- `.github/workflows/test.yml:5,7`, `boundary-guard.yml:27`, `contract3-generator-constraint-lint.yml:25`: `branches: [master, integration]`.
- Applied by hand: `gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input .github/rulesets/<file>.json` (`docs/developer-guide/branch-protection.md:37-39`).
- Existing test `tests/docs/test_branch_protection_rulesets.py:20-23` pins `{"protect-master": "refs/heads/master", "protect-integration": "refs/heads/integration"}`.

## 4. How things reach other repos (decides the approach for kind b)

- `superclaude install` byte-copies skills, commands, hooks (`src/superclaude/cli/install_*.py`; the only `${...}` in it is the literal `${LITELLM_API_KEY}` kept for Claude Code, `install_mcp.py:105`). There is no placeholder step.
- `make verify-sync` compares `src/superclaude` against `.claude/` with `diff -q` / `diff -rq` (`Makefile:178,210,236,262,288`). Text filled in at install or sync-dev would differ from `src/` and fail that check. Several tests also compare plugin hooks to source (`tests/cli/test_install_hooks.py:733,792,858,869,977,1142`).
- Installed skills and hooks run in any repo (Coder has only `main`). Branch names belong to the repo being worked on, not to the install.
- Python: `requires-python >=3.10` (`pyproject.toml:16`), so `tomllib` (3.11+) is not available; `pyyaml>=6.0` is a dependency (`pyproject.toml:38`), `configparser` is stdlib.
- Tested here: `git config -f <file> --get roles.daily` prints the value; a missing key or file exits 1 with no output. `configparser` reads the same file (section `[roles]`, tab-indented keys).

## 5. Not checked (UNVERIFIED)

- Per-file judgment for the 46 test files beyond the lines read; counts split "assert real names" vs "own temp repo" are estimates.
- Whether GitHub's `pull_request` trigger without a `branches:` filter would raise CI cost (no stacked-PR data read).
- Other places GitHub keeps names outside the repo: repository default branch setting, required checks in settings, any merge queue. Not readable from here.
