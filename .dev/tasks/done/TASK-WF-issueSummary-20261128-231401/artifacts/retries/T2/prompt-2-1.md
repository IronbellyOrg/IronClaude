9779e58d3fd65c56cb20a6a12b77de5602c045d8
Review one task for spec compliance.

Task brief:  Extend the existing worker-contract tests

Depends on: Task 1

Extend RULE_PHRASES in tests/skills/test_worker_contract.py using the existing _check_rule, test_contract_states_rule and test_rule_check_fails_when_rule_removed. Cover the API-error subsection, conjunction of evidence, failover and protected-session vetoes, deadline, shared cap/incident accounting, no duplicate text, message wording, exhaustion and WC-6/read-only boundaries. Add narrowly scoped mutation checks for individual safety clauses when the existing group-removal test would miss them; do not add a fake runtime classifier whose passing output would be mistaken for production behavior.

Acceptance criteria:
T2.AC1: Positive checks read the actual contract and fail when required error-plus-idle evidence, automatic-failover exclusion, input vetoes, shared L2 cap, allowance persistence, incident identity/reset rule, no-repeat semantics, timeout reporting, same-brief boundary or read-only observer rule is removed. Individual safety-clause removal is checked, including the before-input record clause and the after-attempt receipt-or-unknown clause (M1), not only deletion of an entire heading/group. No new dependency is introduced.
T2.AC2: Existing _check_rule callers keep their behavior; all pre-existing rules remain tested and no assertion is weakened merely to pass the new text. Test additions are confined to the matching contract test file.
T2.AC3: Run uv run pytest tests/skills/test_worker_contract.py -q and retain observed output under ./artifacts/. Run focused existing proxy checks for server-failure switching, growing parks, small streamed events and streamed error pass-through if not already observed; the baseline run passed 11 such checks without proxy changes. Do not call these a live recovery test.
T2.AC4: Run the relevant observer/sweep tests to confirm the read-only boundary remains unchanged, lint the changed Python test file, and run make sync-dev and make verify-sync as the repository's component checks. Retain logs under ./artifacts/; generated .claude output is never staged. Static contract success is reported separately from the unverified live recovery acceptance. Final whole-plan independent review and package archiving belong to the executor.
Global constraints: 
- Delivery is contract text and tests only: src/superclaude/core/WORKER-CONTRACT.md and tests/skills/test_worker_contract.py. No runtime detector, proxy, observer, sweep classification, scheduler, approval or restart-budget change. Preserve other stories' contract changes, including WC-9 from PR 912.
- The Decided block in ./source.md controls this work. No new owner approval is inferred; this session selects the conservative answers authorized by the iteration story. Follow the existing L2 allowance instead of copying a proxy retry count or a WC-6 failed-start count. Stage .dev/tasks; never stage .dev/issues or generated .claude mirrors.
- Evidence found before planning: historical worker transcripts have synthetic assistant records with isApiErrorMessage true and terminal API Error text; retained #392 evidence has system/api_retry events followed by a backup OK answer and proxy switch logs. Proxy source defaults to three ordinary failures before a switch, with a 300-second first-byte wait and no body timeout after reply start. Silent production failover is normal and these transport counts are not coordinator allowances.
- Screen limit: this session's read-only screen showed an empty input line while busy. The three isolated PTY observations in .dev/issues/901/evidence failed before any request, on argument parsing or theme onboarding. No paired active-failover/error-halt screen or actual resumed-worker recovery was verified. Do not derive a screen-only detector or claim real recovery. If the coordinator cannot positively distinguish a halted turn from automatic retries/failover, the rule must send nothing, classify unknown and report the missing evidence. This limitation is part of the deliverable, not a placeholder.
- Preserve WC-6 settlement, frozen-plan and uncertain-launch protections. No API-error text, expired timer or repeated read authorizes a restart. Issues 774 and 793 retain their separate restart clarification and playbook work. Future playbook text must reference this one rule.


Start sha: 9779e58d3fd65c56cb20a6a12b77de5602c045d8
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 0032cf842..040772325 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -220,6 +220,107 @@ RULE_PHRASES = {
             "| S11 unknown |",
         ],
     ),
+    "liveness-api-error-cap": (
+        "| L2 nudge |",
+        ["1 per incident, 2 per lineage; a nudge with no turn start still counts"],
+    ),
+    "liveness-api-error-routing": (
+        "| S12 API-error halt |",
+        [
+            "Terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition",
+            "API-error evidence goes through S12 first, never the generic nudge or ask",
+            "**API-error continuation** (the same L2 allowance) or L5",
+            "except an API-error incident (S12 goes to L5, not a second typed message)",
+            "under **API-error continuation** below is not a replacement retry Task",
+        ],
+    ),
+    "api-error-evidence": (
+        None,
+        [
+            "L1 must establish a terminal API error in the latest completed worker turn AND every S3 idle-at-prompt condition",
+            "including W, transcript age, no `worker_done`, an empty prompt, no running tool and no pending ask",
+            "automatic retry/backoff and silent failover have ended",
+            "no busy/thinking/streaming/in-flight request or interrupt indicator",
+            "Refresh the evidence immediately before sending",
+            "If any condition, including failover completion, is stale or unknown, use S11, send nothing and report the missing evidence through L5",
+            "never fall back to the generic S3 nudge or L3 ask on API-error text",
+            "Empty input, an old error, a proxy failure count, a retry event or elapsed silence alone is never permission to type",
+        ],
+    ),
+    "api-error-vetoes": (
+        None,
+        [
+            "Never send this message to a busy, unknown or person/permission-prompt session",
+            "a worker with a pending ask",
+            "a sleeping worker",
+            "a person-started session",
+            "a settled/replaced attempt",
+            "a blocked/frozen plan",
+            "Preserve declared silence and future retry-after/cooldown windows",
+            "probe-only observation inside a declared window never authorizes input",
+            "Exited or unknown liveness while sleeping is not permission to poke or restart",
+        ],
+    ),
+    "api-error-timing": (
+        None,
+        [
+            "Inspect eligibility at the next existing sweep after the W/S3 conditions are met",
+            "normally 10-15 minutes from last semantic progress at the minimum W, longer for declared waits",
+            "Preserve the costly-probe limit and every existing deadline",
+            "A timer never proves failover completion",
+        ],
+    ),
+    "api-error-accounting": (
+        None,
+        [
+            "This message consumes the existing L2 nudge allowance",
+            "the L2 table is the sole numeric cap authority, shared with ordinary nudges rather than an extra retry budget",
+            "Identify the incident by its terminal error event and the current Task ID, Dispatch ID and lineage",
+            "Before input, durably record that identity, evidence times, send intent and the spent allowance in run notes",
+            "if recording fails, send nothing",
+            "Recheck eligibility immediately before the actual send and veto input if it changed",
+            "After the attempt, append the receipt or an explicit unknown outcome",
+            "Interruption, uncertain receipt or no proven turn start never refunds the allowance",
+            "retain it across sweeps and coordinator resumes",
+            "If accounting cannot be recovered, send nothing and report",
+            "A new incident requires substantive resumed work followed by a distinct terminal API-error halt",
+            "a timer, another sweep, repeated error text or an uncertain receipt cannot reset it",
+            "Proxy failure counts and the CLI's automatic retry count neither spend nor reset this coordinator allowance",
+        ],
+    ),
+    "api-error-progress": (
+        None,
+        [
+            "through the existing L2 typed-send path with `--wait-submit`, once for the incident and only while eligible",
+            "Input acceptance is not recovery: observe substantive semantic progress at subsequent sweeps without interrupting resumed work",
+            "On repeated error, no progress or exhausted allowance, use L5, never a second L3 text, retry loop or L4 restart based on the API error",
+            "Report no progress by the existing 15-minute deadline after last semantic progress, or at the next sweep if it already passed",
+            "sending or receiving a receipt does not reset that clock",
+            "Report identity, evidence, allowance, send outcome and progress or uncertainty",
+        ],
+    ),
+    "api-error-boundaries": (
+        None,
+        [
+            "single contract-owned errored-state response for the in-session coordinator; a playbook points here rather than copying its rule",
+            "The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb",
+            "Retry only the interrupted request within the same live brief",
+            "verify uncertain tool effects before repeating them and do not repeat completed work",
+            "This is not a new WC-6 retry Task, does not settle an attempt and grants no restart permission",
+            "WC-6, approval/uncertain-launch protections and restart budgets remain unchanged",
+            "These observations are not a screen-text classifier or proof of real worker recovery",
+            "Actual coordinator-to-worker recovery and its waiting-period timing remain unverified by static contract tests or the isolated presentation comparison",
+        ],
+    ),
+    "api-error-message": (
+        None,
+        [
+            "[coordinator API-error recovery <incident>] Your last turn ended on an API error. "
+            "Retry the interrupted request and continue your existing brief from the first unfinished step. "
+            "Verify any uncertain tool effect before repeating it; do not restart finished steps. "
+            "If all Command: lines are done, send worker_done per WC-5.",
+        ],
+    ),
     "liveness-acks": (
         None,
         [
@@ -753,6 +854,10 @@ def _contract() -> str:
 
 
 def _check_rule(text: str, rule: str) -> None:
+    if rule.startswith("api-error-"):
+        heading = "**API-error continuation.**"
+        assert text.count(heading) == 1, "API-error rule must have one owned subsection"
+        text = text.split(heading, 1)[1].split("**The resume note.**", 1)[0]
     ident, phrases = RULE_PHRASES[rule]
     for phrase in phrases:
         assert phrase in text, f"{rule}: missing phrase {phrase!r}"
@@ -1070,6 +1175,69 @@ def _patched_copy(tmp_path, monkeypatch, text: str) -> None:
     monkeypatch.setattr(_THIS, "CONTRACT_PATH", copy)
 
 
+def test_api_error_check_fails_when_authoritative_cap_removed(tmp_path, monkeypatch):
+    rule = "liveness-api-error-cap"
+    cap = RULE_PHRASES[rule][1][0]
+    text = _contract()
+    _check_rule(text, rule)
+    lines = [
+        line.replace(cap, "") if line.startswith("| L2 nudge |") else line
+        for line in text.splitlines()
+    ]
+    _patched_copy(tmp_path, monkeypatch, "\n".join(lines) + "\n" + cap)
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), rule)
+
+
+@pytest.mark.parametrize(
+    ("rule", "phrase"),
+    [
+        (rule, phrase)
+        for rule, (_, phrases) in RULE_PHRASES.items()
+        if rule.startswith("api-error-")
+        for phrase in phrases
+    ],
+)
+def test_api_error_check_fails_when_individual_clause_removed(
+    rule, phrase, tmp_path, monkeypatch
+):
+    text = _contract()
+    _check_rule(text, rule)
+    head, section = text.split("**API-error continuation.**", 1)
+    body, tail = section.split("**The resume note.**", 1)
+    assert body.count(phrase) == 1
+    # An intact copy elsewhere must not mask a missing clause in the owned rule.
+    broken = (
+        head
+        + "**API-error continuation.**"
+        + body.replace(phrase, "", 1)
+        + "**The resume note.**"
+        + tail
+        + "\n"
+        + phrase
+    )
+    _patched_copy(tmp_path, monkeypatch, broken)
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), rule)
+
+
+@pytest.mark.parametrize(
+    ("before", "after"),
+    [
+        ("Before input, durably record", "After input, durably record"),
+        ("After the attempt, append", "Before the attempt, append"),
+    ],
+)
+def test_api_error_accounting_check_rejects_reversed_order(
+    before, after, tmp_path, monkeypatch
+):
+    text = _contract()
+    _check_rule(text, "api-error-accounting")
+    _patched_copy(tmp_path, monkeypatch, text.replace(before, after))
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), "api-error-accounting")
+
+
 @pytest.mark.parametrize("rule", sorted(RULE_PHRASES))
 def test_rule_check_fails_when_rule_removed(rule, tmp_path, monkeypatch):
     text = _contract()

Codegraph context
index_state: fresh
checked_at: 2026-11-28T23:21:39Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-901
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-901
call codegraph only when index_state: fresh, never to widen scope
Q2b on native floor confirms _check_rule callers remain in the touched test file; no imported callers found outside it. AC-required logs: /home/coder/workspaces/worktrees/IronClaude/issue-901/.dev/tasks/to-do/TASK-WF-issueSummary-20261128-231401/artifacts/t2-contract-tests-fix.log, t2-lint-fix.log, t2-format-fix.log, t2-proxy-tests.log, t2-readonly-tests.log, t2-sync-dev.log, t2-verify-sync.log.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index cdd6e335b..040772325 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -220,6 +220,10 @@ RULE_PHRASES = {
             "| S11 unknown |",
         ],
     ),
+    "liveness-api-error-cap": (
+        "| L2 nudge |",
+        ["1 per incident, 2 per lineage; a nudge with no turn start still counts"],
+    ),
     "liveness-api-error-routing": (
         "| S12 API-error halt |",
         [
@@ -1171,6 +1175,20 @@ def _patched_copy(tmp_path, monkeypatch, text: str) -> None:
     monkeypatch.setattr(_THIS, "CONTRACT_PATH", copy)
 
 
+def test_api_error_check_fails_when_authoritative_cap_removed(tmp_path, monkeypatch):
+    rule = "liveness-api-error-cap"
+    cap = RULE_PHRASES[rule][1][0]
+    text = _contract()
+    _check_rule(text, rule)
+    lines = [
+        line.replace(cap, "") if line.startswith("| L2 nudge |") else line
+        for line in text.splitlines()
+    ]
+    _patched_copy(tmp_path, monkeypatch, "\n".join(lines) + "\n" + cap)
+    with pytest.raises(AssertionError):
+        _check_rule(_contract(), rule)
+
+
 @pytest.mark.parametrize(
     ("rule", "phrase"),
     [

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=tests/skills/test_worker_contract.py:272 anchor="Positive checks read the actual contract and fail when required error-plus-idle evidence, automatic-failover exclusion, input vetoes, shared L2 cap, allowance persistence, incident identity/reset rule, no-repeat semantics, timeout reporting, same-brief boundary or read-only observer rule is removed." chk=y,n,n,n family=unpinned-l2-cap fix=Pin the actual L2 table cap and its no-turn-start accounting clause in RULE_PHRASES and add a narrowly scoped mutation check that removes that cap while leaving the API-error authority-reference text intact. covers="shared L2 cap" first=A1 origin=new: The new accounting group pins only the statement that L2 is the numeric authority, not the cap in that authority. The actual L2 table at src/superclaude/core/WORKER-CONTRACT.md:156 owns "1 per incident, 2 per lineage; a nudge with no turn start still counts". Independent read-only probe loaded the live test module with runpy, replaced that exact unique span in the in-memory contract with "No cap", and called _check_rule for every RULE_PHRASES entry. Observed output: "NUMERIC_L2_CAP_REMOVED: all 75 existing positive rule checks still pass". The promised cap-removal regression protection is absent; unbounded coordinator nudges could therefore be introduced without failing these positive checks. No production or test source was modified by the probe.
Saved-probe re-check hit locations (may be empty): src/superclaude/core/WORKER-CONTRACT.md:156; tests/skills/test_worker_contract.py:225,227,273,1178,1201,1235,1238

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
