persona: qa
model_class: haiku
model: claude-gw-tier2
reviewer_model_self_report: OpenAI GPT model; exact runtime model ID unavailable
confidence: 0.94

# Reviewer 2 card (qa), pre-execution, issue 771 follow-up plan

Verdict: FAIL (four Blocking, two Medium)

QA-1. Blocking (Missing), Task 3 (plan line 62). Task 3's required hook-suite pass lacks two migration steps. Changing the guard without its plugin mirror fails the equality assertion (tests/hooks/test_launch_level_guard.py:4753-4756). Requiring a branch also invalidates an existing worker integration test that invokes branchless `pending` for full-submit and expects a one-word bound record (tests/hooks/test_launch_level_guard_worker.py:369-395). Fix: migrate that worker test (keep the full-level case, assert the two-line full-submit binding); reconcile the source-only scope rule with the plugin-mirror update.

QA-2. Blocking (Decision), Task 3 acceptance (plan line 59). "Every push ... by LL-PUSH-BRANCH" cannot hold if PUSHBR is added only inside the canonical-push check: a non-canonical push still gets LL-PUSH-FORM and protected destinations keep their earlier protected-class denial (launch-level-guard.sh:739-745, :807-819). Fix: require every push to be denied, but LL-PUSH-BRANCH specifically for otherwise-permitted canonical pushes; add explicit protected and non-canonical branchless cases with their existing diagnostics. (Reviewer graded this MEDIUM in the evidence column; text says Blocking (Decision).)

QA-3. Blocking (Decision), Task 1 and the shared branch rule (plan lines 22, 34, 43-55). Task 1 refuses a branch with `..`, but the shared rule (characters, first character, length, reserved names) accepts `issue..9`; Tasks 2 and 3 reuse the incomplete rule. Fix: forbid the substring `..` in the shared rule and use `issue..9` as the concrete negative case in writer and readers.

QA-4. Blocking (Safety), Task 3 acceptance (plan line 55). Forced-staging acceptance covers literal --force and short forms but not accepted long-option abbreviations; the scratch run showed `--f` and `--forc` stage ignored files. Fix: classifier covers accepted prefixes of --force; acceptance adds abbreviated-option denial cases.

QA-5. Medium. The older-guard downgrade requirement (plan line 21) has no explicit acceptance test. Fix: add a compatibility case using the pre-change guard against the two-line full-submit record asserting worktree-level enforcement; keep bare worktree and full compatibility cases.

QA-6. Medium. The matrix omits two instruction-bearing source spans: source.md:7 (verify each known fact in the code before a task names it) and source.md:14 (owner's execution branch/worktree). Traceability omission, not a violation. Fix: add rows with verification evidence or an explicit execution precondition.

## Coverage audit

12 spec units audited (the 10 inferred plus the two omitted spans). Requirement-bearing spans absent from the matrix: source.md:7 and source.md:14. No additional contradiction found in Task 4's acceptance bullets. No commands or tests were run; the abbreviated-option finding relies on the supplied scratch verification.
