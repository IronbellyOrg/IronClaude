# Diff Analysis: fix proposal Comparison

Variant labels used below: **A** = variant-1 (fix-1, root-cause lens: one Wave 3 read-back bullet), **B** = variant-2 (fix-2, architect lens: Wave 3 read-back plus one fixed sentence plus a Return contract clause), **C** = variant-3 (fix-3, test-strategy lens: Return contract paragraph, Will Not bullet in both files, Outputs sentence, three-part test). All three are Mode A copies (`variant-N-original.md`); no agent spec applies, advocates run on the session model.

## Metadata
- Generated: 2026-12-18T08:05:45Z
- Variants compared: 3
- Total differences found: 20 (16 debated diff points S/C/X/A, plus 4 unique contributions)
- Categories: structural (3), content (9), contradictions (3), unique (4), shared assumptions (1 promoted)
- Source requirements (from `.dev/issues/1448/criteria.md`): REQ-1448001 (held draft said in plain words with its reason, no command, three-sentence limit and final line kept); REQ-1448002 (the skill's Wave 3 exit AND Return contract cover a held draft and prohibit relaying commands from the submission report); REQ-1448003 (the skill's Will Not Do and the command's Will Not carry the same boundary); REQ-1448004 (a text test checks the held-draft instructions in all requested locations and fails on the current text)

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Where the rule is placed | One new sub-bullet under Wave 3 (input boundary) | Wave 3 sub-bullet plus a short clause in the Return contract | New paragraph in the Return contract (output boundary), plus Will Not bullets and a command Outputs sentence; Wave 3 untouched | High |
| S-002 | Files edited | `SKILL.md` only | `SKILL.md` only | `SKILL.md`, `release-prep.md` and the test file | Medium |
| S-003 | Shape of the proposal | Prose with one quoted bullet | Prose with two additions | Adds an edge-case table, a pinned-test checklist and a three-part test spec | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity |
|---|-------|--------------------|--------------------|--------------------|----------|
| C-001 | Fields read back from pr-submit's result | `status`, `pr_url`, `merge_guard` | `merge_guard`, `merge_guard_live` | `status`, `merge_guard`, `merge_guard_live` | Medium |
| C-002 | Words given for the held case | Model composes: owner checks the pull request, makes it ready for review in GitHub, merges by hand | One fixed sentence, quoted: "The pull request is still a draft that pr-submit holds; the owner marks it ready for review on its GitHub page, checks it and merges it by hand." | Model composes per value: may still be a draft, why in a few words from `status`, owner opens it in GitHub, marks it ready if a draft, merges by hand | Medium |
| C-003 | Which `merge_guard` values are covered | `held` only | `held`, or `merge_guard_live` showing a draft | `released`, `held`, `off`, `user_override`, `unavailable`, absent, and a disagreeing `merge_guard_live` | High |
| C-004 | How the rule is expressed | Read-back whitelist plus "no command it names is repeated, copied or rebuilt" | Read-back whitelist plus a fixed sentence (a lookup, not a prohibition) | Read-back limit plus words per value plus "write no command, flag or code snippet for a person" | Medium |
| C-005 | New Will Not bullet in the skill and the same bullet in the command | None (command file untouched) | None (command file untouched) | Yes, in both files (needed by `test_release_prep_command.py:88-92`) | High |
| C-006 | Return contract coverage of a held draft | None | One short clause pointing at the Wave 3 sentence | Full paragraph | High |
| C-007 | Test plan | One new assertion (Wave 3 bullet has "no command" and `held`, and no `gh pr`) | One new assertion (read-back present, fixed sentence present, no `gh pr`) | Three cases (Return contract phrases; the bullet in each file separately plus the Outputs sentence; "nothing copyable"), plus the five neighbouring files, `make sync-dev`, `make verify-sync` | Medium |
| C-008 | Edge cases beyond `held` | Not covered | Not covered | Table: `off` (also a pull request that was already a draft), `user_override`, `unavailable`, absent value, disagreeing live state, merged or closed pull request | High |
| C-009 | Scope of what must not be relayed | The command it names (the clear command) | Any command that the script or pr-submit printed, or the model could build | Any command, flag or snippet (pr-submit also prints `--merge-guard off` and a hand-run review command) | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Is a mirrored Will Not bullet needed? | "No Will Not bullet is added, so `release-prep.md` is untouched and the bullet-equality test is not triggered." | "No Will Not bullet is added; `release-prep.md` is untouched." | Adds the bullet to both files; REQ-1448003 asks that the skill's Will Not Do and the command's Will Not carry the same boundary | High |
| X-002 | Does a fixed sentence beat model-composed words? | The model writes the sentence itself in plain words | "The model then has no gap to fill ... the held case is a lookup" | The model composes per value, with listed content | Medium |
| X-003 | Does every new test case fail on today's text? (internal to C) | n/a | n/a | Says all three cases fail today; the third ("nothing copyable") already passes (calibrator note; the skill and command contain none of the three strings and `test_release_prep_protocol.py:166` already bans `gh pr`) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|-----------------|
| U-001 | B | A fixed command-free sentence for the held case (lookup, no model composition) | High |
| U-002 | C | Five-value coverage including `off` meaning "already a draft", and a rule to follow `merge_guard_live` when it disagrees | High |
| U-003 | A | Smallest diff: one bullet in one file, no mirrored-bullet coupling | Medium |
| U-004 | C | Test design: assert short phrases, check each file separately so the mirror test cannot pass after both copies lose the bullet; explicit list of pinned tests the text must avoid | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The nested Skill-tool result of `/sc:pr-submit` that prep reads in Wave 3 carries `merge_guard` (and `status`, `merge_guard_live`) under those exact names, readable by the model | All three read back those fields; the fields are documented in pr-submit's output table (`SKILL.md:283-284`), but no variant verifies that a Skill-tool result block exposes them to the calling model | High (if the fields are absent the rule falls through to "none", which C handles and A and B do not) | UNSTATED, promoted |

Other assumptions (documented, not promoted): STATED in all three: the effect on model behaviour is untested and only a live re-run (about 18 US dollars, pending) can show it; the plain-words step "make it ready for review in GitHub" is not itself a command (each lists this as a risk); the Wave 3 stop sentence (`SKILL.md:75`), the Will Not bullet (`:118`) and the `PREP_PR_OPEN` row stay verbatim. CONTRADICTED: none.

## Debate topic taxonomy tags (AD-5)

| Level | Diff points |
|-------|-------------|
| L1 surface | S-003, C-002 |
| L2 structural | S-001, S-002, C-004, C-005, C-006, C-007, C-009, X-001, X-002, X-003 |
| L3 state mechanics | C-001, C-003, C-008, A-001 |

## Summary
- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 1 promoted (UNSTATED: 1, STATED: 4 documented, CONTRADICTED: 0)
- Debated diff points (denominator for convergence): 16 (S 3, C 9, X 3, A 1)
- Highest-severity items: S-001, C-003, C-005, C-006, C-008, X-001
- Acceptance-criteria coverage by variant: REQ-1448001 A partial (held only), B partial (held only), C yes; REQ-1448002 A Wave 3 only, B Wave 3 and Return contract, C Return contract only; REQ-1448003 A no, B no, C yes; REQ-1448004 A yes, B yes, C yes (one case is not failing-first)
