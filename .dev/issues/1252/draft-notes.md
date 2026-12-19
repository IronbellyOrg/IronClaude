# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. A contradiction line that lacks its category, the user's own words or its conflicting evidence belongs here instead. -->

- Mode mechanism is `PONYTAIL_DEFAULT_MODE=off` with plugin enabled, not disabling the plugin; manual activation and hook behavior: `/home/coder/.claude/plugins/cache/ironclaude/ponytail/5.3.3/hooks/ponytail-activate.js:31-35`, `ponytail-subagent.js:17-22`, `ponytail-mode-tracker.js:105-117`.
- Existing-user migration command and preservation of `lite`, `full`, and other choices: task instructions; `src/superclaude/cli/install_user_setup.py:243-262`; `tests/cli/test_install_user_setup.py:239-253`.
- Out-of-scope list: Pragmatic ladder changes, Pragmatic subagent injection, pin changes, plugin uninstall, and map-only switching: task instructions; `.dev/brainstorms/20261208-ponytail-vs-pragmatic/facts.md:17-30`.
- Off mode does not disable all plugin behavior; documented band and ledger behavior is separate: `docs/getting-started/installation.md:509-517`.
- Detailed evidence, estimates, comparison scores, non-convergence, benchmark caveats, and optional three-task check: `.dev/brainstorms/20261208-ponytail-vs-pragmatic/facts.md:17-30`, `adversarial/diff-analysis.md:9-18`, `adversarial/debate-transcript.md:743-764`, `adversarial/base-selection.md:206-224`, and `merged-recommendation.md:117-131`.
- Embedded in the body verbatim: merged-recommendation.md and facts.md (with the F5 word-count correction note). Other adversarial artifacts are listed by path only; that folder is not committed.
- Related issue #330 and other nonduplicate scout search hits: `.dev/issues/draft-20261208-184535-turn-ponytail-off-by-default-but-keep-it/scout.md:37-53`; task instructions.
- Files, checks, priority, base branch and command sequence: task instructions; `src/superclaude/cli/user_settings_defaults.json:12-15,31-38`, `tests/cli/test_install_user_setup.py:130,197,239-253`, `docs/getting-started/installation.md:431-436,520-530`, `CHANGELOG.md:5,336-340`, and `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:61-80`.
- Coder template behavior: verified by the orchestrator in repo IronbellyOrg/Coder at origin/HEAD 5c1a684e (install.sh runs superclaude install; managed-settings.d/10-retention.json sets only cleanupPeriodDays; no PONYTAIL or verbose key anywhere in templates/VSCode-AIDev02). The worker could not read that repo from this checkout.
- Full-suite regression gate and explicit `lite` preservation test: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:69`; `tests/cli/test_install_user_setup.py:239-253`.
- Codegraph and Auggie tools were unavailable; direct reads supplied the codebase pass.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category (reversed choice, dropped requirement, changed flag, or user-stated fact contradicted by verified code), the user's own words in quotes (or the flag as passed), and the conflicting evidence (draft text, or a path:line the worker read). A line missing any of the three parts belongs under New material. A worker's disagreement with a user-supplied flag is not a contradiction when the issue is filed with the user's flag. An addition that is the only evidence of a contradiction is listed here. Secrets rule: the worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from ~/.env, environment variables or credential files into the issue body or these notes; if the draft would contain such material, list that here (the place, never the value), so the contradiction question is asked. -->

- None
