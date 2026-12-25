> **The auggie pass did not run.** This is a manual review in the format of `/sc:auggie-review`, not a successful run of that command. The command needs the `auggie` program, which is not installed on the machine, so the command itself is recorded as failed (`.dev/audits/fable-auggie-review/cli/return-contract.yaml`).

## In plain words

Background: The owner asked for an extensive code review of the whole code base with `/sc:auggie-review`, on the model Fable 5.2. The command stopped at its first step because the `auggie` program is missing. The coordinator's decision tool recommended doing the review by hand in the command's format, so that is what this is: one reviewer agent read each part of the code and wrote findings, a second, separate agent re-read the real lines for every finding and marked it confirmed, refuted or uncertain, and a script checked that the quoted line of every finding really is in the cited file. The author of this report also read the cited lines of thirteen of the fifteen findings that stayed at grade high (the two not read are the reflect gate that hardcodes a clean result and the swarm resume that uses default settings).

What each answer does: No answer needed. This is a report. Nothing in the code was changed. Each finding names a file, a line, the evidence and a suggested fix; whether to fix any of them, and in which issue, is for the owner to decide later.

Risks: Every agent in this review is the same model (Fable 5.2), so the reviewer and the checker can share a blind spot. No code and no test was run: every finding comes from reading. A finding marked "confirmed" means a second reader agreed with it from the code, not that the failure was reproduced. The tests and the documents were searched and sampled, not read in full, so the absence of a finding there proves little. The observations that span several files were not re-checked by a second agent.

## How to read the grades

- **critical**: would block a merge (an exploitable security hole, data loss, a crash on the normal path).
- **high**: should be fixed soon (wrong behaviour on a real path, a security weakness, a broken promise of the command line).
- **medium**: a real weakness with a concrete consequence.
- **low**: real, but cheap to live with.
- **nit**: wording or style.

The grade shown is the checker's grade when the checker confirmed the finding. A finding the checker marked uncertain is kept one grade lower than the reviewer gave, unless the grading rules set a floor for its kind. A refuted finding is dropped and listed in the area's `audit.log`.

## What was covered and what was not

Covered (the area folders hold one `REVIEW.md` and one `audit.log` each):

| Area | What it holds | How it was read |
|---|---|---|
| `cli` | `src/superclaude/cli`, 457 files, about 152,000 lines | Every source file read in full by a reviewer (a second pass read the 20 files the first pass only skimmed). Not read: some swarm lens and template files, 16 evaluation suite YAML files (searched only), fixture data. |
| `src-python` | The other Python packages under `src/superclaude`, the hooks, and the scripts that ship inside skills (about 106 files) | Read in full, except empty package marker files and three MCP documents. One reviewer tested a single finding in a throwaway git repository under `/tmp`, against instructions; nothing in this repository was touched. |
| `primitives` | Commands, agents, core files, rules, modes, output styles, skills (Markdown), templates, examples | All command files and all main skill files read in full. Many skill reference and template files were only searched by pattern. Not read: nine prompt files under `src/superclaude/rules/prompts`, `file_conventions.md`, `MODE_Business_Panel.md`, `pragmatic-helper.md`, and most document templates. |
| `scripts-ci-root` | `scripts`, `.github`, and the root build files | 51 of 67 files read in full, all four workflows and every shell script among them. Partly read: `scripts/worktree_cleanup.py` (about 800 of 6,094 lines), `scripts/ci_selection.py` (about 700 of 2,356 lines). Only searched: the five `scripts/reflect_*.py` files. |
| `tests` | `tests`, 1,725 files, about 597,000 lines | Sampled: 61 files read in full (every `conftest.py` in the first two groups and most shared helpers), about 70 read in part, the rest only searched for known test defects. About 14 shared helpers in the third group were only searched. The check for tests that replace the function under test was not done in the third group. |
| `plugins-docs` | `plugins`, the root `agents`, `commands` and `skills` folders, `docs`, and the root documents | 21 files read in full. The copies were compared byte for byte with `src/superclaude`. About 325 documents and `CHANGELOG.md` were only searched for commands and paths, which were then checked against the real code. |

Not covered at all:

- `.dev` (about 57,000 tracked files of task records, past run output and archives; not source code).
- Anything that needs the network: whether the pinned GitHub action versions exist, the live repository rules, the behaviour of the GitHub command line tool, Orca, tmux, Docker or Claude Code themselves.
- Running anything: no test, no build, no hook and no command was executed.
