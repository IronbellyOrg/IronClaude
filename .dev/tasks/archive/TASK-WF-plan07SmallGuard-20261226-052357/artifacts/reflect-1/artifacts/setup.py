"""Set up this review run: copy the helper scripts of the first plan review of part 07 and adapt them to this package.

Run from the checkout root: uv run --no-project python <this file>
"""
import re

OLD_NAME = "TASK-WF-plan07SmallGuard-20261226-042844"
NEW_NAME = "TASK-WF-plan07SmallGuard-20261226-052357"
SRC = f".dev/tasks/archive/{OLD_NAME}/artifacts/reflect-1/artifacts"
DST = f".dev/tasks/to-do/{NEW_NAME}/artifacts/reflect-1/artifacts"

# rows for the section the regenerated source adds (lines 101-165); the first 30 rows are unchanged
EXTRA = '''    (109, "A scaffold target is refused when", "is true."),
    (131, "The test `test_scaffold_refuses_a_link_into_the_claude_folder` has four cases", "has four cases"),
    (136, "Each case records every path under `.claude/`", "does not exist."),
    (137, "the failing-first run shows seven failing cases", "five passing ones."),
    (138, "The Goal, the Constraints and the changelog entry state the limit of the check", "is not checked."),
    (141, "Then delete `~/.codegraph/current`", "`fresh` false."),
    (141, "A second `cg.acquire(run)` succeeds", "holds the launcher path."),
    (141, "Last, set `fresh` false", "`bin/codegraph`."),
    (143, "set `other = row.victims(target)[-1]`", "before the plain install."),
    (143, "the list under the note holds exactly", "the count says 2"),
    (145, "the test asserts that `.dev/superclaude/context-audit.md` does not exist", "before and after"),
    (147, "When the receipt as read was not `complete`", "left as it is."),
    (149, "no test writes outside `tmp_path`", "none uses the network."),
    (153, "The by-hand command's `HOME` is that seeded home", "before and after"),
    (154, "`tests/cli/test_init_lite.py` and `tests/cli/test_install_keep.py` each gain", "names it."),
    (155, "the same command without `--scaffold`", "writes the report."),
    (159, "the \\"Skipped\\" block", "`:101-106`."),
    (161, "The plan states this reason", "reason."),
]
'''

NAMES = (
    "snapshot.py", "extract_card.py", "coverage.py", "wave0.sh", "panel_resolve.sh", "panel_cmd.sh",
    "build_briefs.py", "make_panel_cards.py", "debate_setup.sh", "save_round.sh", "wave5.sh", "check_verdict.py",
)
for name in NAMES:
    text = open(f"{SRC}/{name}", encoding="utf-8").read()
    text = text.replace(OLD_NAME, NEW_NAME)
    text = text.replace("reflect-pre-plan07SmallGuard-1", "reflect-pre-plan07SmallGuard-2")
    if name == "coverage.py":
        text = text.replace('    (98, "Here each installer", "missing warning."),\n]\n', '    (98, "Here each installer", "missing warning."),\n' + EXTRA, 1)
        assert "(161," in text
    if name == "debate_setup.sh":
        # the three debate scripts now come from the first review of part 07
        text = re.sub(r"A=\.dev/tasks/archive/\S+", f"A=.dev/tasks/archive/{OLD_NAME}/artifacts/reflect-1/adversarial/adversarial", text)
    if name == "build_briefs.py":
        text = text.replace("checked_at=2026-12-26T04:28:44Z", "checked_at=2026-12-26T05:24:00Z")
        text = text.replace(
            "Line numbers in the source were read at an older commit;",
            "This plan replaces a first plan that failed its review; the last section of the source (from the heading "
            "\\\"Findings of the first plan review\\\") lists what that review found and the repairs the new plan must carry, "
            "so check that each repair is in the plan and is itself correct against the code, and look for new defects as "
            "for any plan. The helper _leads_into_claude printed in the plan was never run. "
            "Line numbers in lines 1 to 99 of the source were read at an older commit;",
        )
        assert "Findings of the first plan review" in text
    open(f"{DST}/{name}", "w", encoding="utf-8").write(text)
    print("wrote", name, "old name left:", OLD_NAME in text and name != "debate_setup.sh")
