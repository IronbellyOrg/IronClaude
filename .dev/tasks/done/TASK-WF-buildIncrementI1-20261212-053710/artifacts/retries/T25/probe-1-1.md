30abc73fcc130053fa6b345a0785af0b1c8a1528
## review r1-1 (A1): blocking family watcher-paragraph-parts (F1.1)
defect form: check_brief tests a part of the watcher paragraph by a label or a phrase only for some parts, so a part without a label can vanish unseen
command: grep -rn -E 'WATCHER_LABELS|coordinator must be running|without approved|Pipeline level of each story|def check_brief' src/superclaude/skills/sc-iteration-plan-protocol tests/skills/iteration_plan --include=*.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:25:WATCHER_LABELS = ("Models:", "Writes:", "Pipeline level of each story:", "Deferred by the label cap:", "Held back by
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:140:            "commits, pushes the branch and opens the pull request, and never merges. The repository's coordinator 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:141:            "starts wait: nothing starts for a claimed issue while it is down. Approving with `without approved` wr
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:146:        "Pipeline level of each story:\n" + planrecord.bullets(pipeline_lines(r)),
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:254:def check_brief(text: str, plan_code: str, watcher: bool, left_alone: bool) -> list:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:268:        missing = [label for label in WATCHER_LABELS if not re.search(rf"(?m)^{re.escape(label)}", text)]      # at
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:269:        if missing or "coordinator must be running" not in text or "`without approved`" not in text:
tests/skills/iteration_plan/test_rulings.py:340:    code, line, _ = approve(brief_box, capsys, approval_line(brief_box, " without approved,status no-publish"))
tests/skills/iteration_plan/test_rulings.py:355:    ("the parts in another order", {"tail": " no-publish without approved"}, "E-ITER-APPROVAL-REFUSED", 4),
tests/skills/iteration_plan/test_brief.py:71:    for label in brief.WATCHER_LABELS:
tests/skills/iteration_plan/test_brief.py:73:    assert "coordinator must be running" in text and "`without approved`" in text and "at most 1 start per cycle and 50 per 24 hours" in text
tests/skills/iteration_plan/test_brief.py:136:@pytest.mark.parametrize("label", list(brief.WATCHER_LABELS))
coupled sites: check_brief watcher branch, the call in iterplan._brief, the tests of the watcher paragraph
after:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1173:    problems = brief.check_brief(text, state.plan_code(run), len(brief.watcher_keys(r)), any(writeplan.classify(x) 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:27:WATCHER_PHRASES = ("From the moment `Approved` is set on an issue", "may start an agent on that issue", "`Worktree` 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:29:PIPELINE_LINE = re.compile(r"(?m)^- .+: .+ \(kind .+, size .+, gate .+, architecture change .+\)$")      # a story's
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:257:def check_brief(text: str, plan_code: str, watcher_stories: int, left_alone: bool) -> list:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:272:        missing += [phrase for phrase in WATCHER_PHRASES if phrase not in text]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:275:        shown = len(PIPELINE_LINE.findall(text))
tests/skills/iteration_plan/test_brief.py:143:@pytest.mark.parametrize("phrase", list(brief.WATCHER_PHRASES))
