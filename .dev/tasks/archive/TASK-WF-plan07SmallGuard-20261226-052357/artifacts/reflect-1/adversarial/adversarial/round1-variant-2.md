# Round 1 statement: advocate for variant 2

## Position summary
Variant 2 found the one fault that concerns what happens on this machine while the plan is being carried out: a test that the plan orders run can start real outside programs. Variant 1 is the stronger card on the planned product code, and I concede that variant 2 was wrong to call the scaffold check and the `fresh` mark (which delays deleting the previous codegraph version by one run) free of defects.

## Steelman of the other variant
Variant 1 tested the helper against a layout that none of the four planned cases builds: `.claude` itself is a link. It then walked the plan's by-hand check and the new note as a builder would, and found an acceptance line that probably cannot pass and advice text that no test checks. That is correct and useful work.

## Strengths claimed
1. **The regression run is not isolated.** Plan line 149 orders `test_install_failures.py` run. That test runs the real `install` and fakes only the codegraph step (test lines 132-139). User setup still runs (`main.py:249`).
2. **The problem is wider than my card said.** The Orca step looks for `orca-ide` or `orca` on the search path and runs `orca skills list`, then `orca skills install` (`install_user_setup.py:364-381`). The code's own comment says this step downloads over the network (lines 43-44). `/home/coder/.local/bin/orca` exists. A temporary home does not hide it.
3. **The browser step is also unguarded.** With no browser in the fresh home it calls `npx` if one is found (lines 620-640, 681-685).
4. **The test would not notice.** It only asserts that the read-only `.claude` stays empty (line 152).

## Weaknesses identified in the other variant
1. **Its `fresh` repair breaks the plan's own test.** "Set `fresh` true whenever a link actually moves" also covers the fourth call of plan line 54, which creates a deleted link and expects `fresh` to stay false.
2. **Its claim about pinning the old check is wrong once its fix is applied.** With the helper also refusing the real folder behind `.claude`, the helper alone refuses the linked-`.claude` case. A build without the old check still passes. A case that does pin it: `project-guidance/SKILL.md` is itself a link into `.claude/skills/`, so only the old check sees it.
3. **It missed the isolation fault.** It only says the dependent tests are unverified.

## Concessions
- **Linked `.claude`:** variant 1 is right. The helper compares only with the spelled path (plan lines 83-88). The old check follows an outward `README.md` link out of the real folder (`init_lite.py:206-217`), so both pass.
- **Browser and plugin steps:** I found no `npx` under `/usr/local`, `/usr/bin` or `~/.local/bin`, so a browser download probably cannot happen here. The plugin step runs no `claude` command in this test, because no settings file gets written, so no plugin is wanted (lines 457-460).
- **Not observed:** whether `orca` is on the test's search path, or really downloads under a temporary home, is unverified.
- **Not new:** the test already exists and also runs in the full suite.

## Position per diff point
- **S-001:** variant 1 (my extra sections were not asked for). No finding on the plan.
- **C-001:** variant 1. **Blocking (safety):** the command can still write inside `.claude/`. Repair: also refuse a step under `claude.resolve()`, and add a linked-`.claude` case.
- **C-002:** variant 1. **Blocking (decision: an acceptance check):** the inner `uv` should put its cache in the seeded home, so the listings differ. Unverified, since `UV_CACHE_DIR` may be set. Repair: run `superclaude` directly after the prefix.
- **C-003:** variant 1 is right that nothing checks the advice. **Medium:** lines 139-140 already require the words. The first review graded the similar names gap blocking, but names are computed and this is fixed text. Repair: assert both advice phrases.
- **C-004:** variant 1 on the fact. **Note:** nothing is written into `.claude/`. Repair: say "the folder of a scaffold file".
- **C-005:** variant 1. **Medium:** it takes a rollback of the pinned version, and only a re-downloadable program copy is lost. Repair: set `fresh` true only when a link that pointed at another recorded version folder is moved.
- **C-006:** variant 2. **Blocking (safety):** following Task 4 can break the source's "No test uses the network" rule (source line 62). Repair: add `PATH=/usr/local/bin:/usr/bin:/bin` to that run's prefix, which leaves out `~/.local/bin`, and use it for the full run too.
- **C-007:** neither needs action. No finding on the plan (the gap is in a review record).
- **X-001:** variant 1. Covered by C-001.
- **X-002:** variant 1 on the gap, but not on its repair. Covered by C-005.

## Shared assumptions
- **A-001: QUALIFY.** The prefix protects the home and cache folders if applied, but the task criteria omit it (line 26), and it never limits which programs are found.
- **A-002: REJECT.** The helper and the `fresh` rule both come from the source word for word, and both have gaps.
- **A-003: REJECT.** The download guard `box` covers only the codegraph test file (line 27). `test_install_failures.py` has no guard for Orca or the browser.

Not checked: nothing was run, and I used only file reads and searches.
