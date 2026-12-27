argv: git grep -n -E 'backup_if_differs|copy2' -- src/superclaude/cli
exit code: 0
result: pass
complete: yes
summary: kind=command kept=18 of=18 truncated=no
raw: .dev/evidence/TASK-WF-part11PlanSource-20261227-053922/t2-refs-20261227T054641Z-7203891b.log sha256=7203891b78aa702434ad719c5d93bb1073ad2140bebbf73db59e0df79d03676a bytes=1724 lines=18 redactions=0
@@ raw 1-18 sha256=7203891b78aa702434ad719c5d93bb1073ad2140bebbf73db59e0df79d03676a
src/superclaude/cli/eval/hook_adapter.py:32:``hooks.json`` copy uses ``shutil.copy2`` which overwrites with the same
src/superclaude/cli/eval/hook_adapter.py:194:       via :func:`shutil.copy2`).
src/superclaude/cli/eval/hook_adapter.py:243:    # ``shutil.copy2`` (a globally shared module attribute) cannot
src/superclaude/cli/eval/hook_adapter.py:261:    Wraps :func:`shutil.copy2` so the adapter's verbatim copy site is
src/superclaude/cli/eval/hook_adapter.py:264:    of the shared ``shutil.copy2`` global, which would also break
src/superclaude/cli/eval/hook_adapter.py:266:    ``shutil.copy2`` API).
src/superclaude/cli/eval/hook_adapter.py:269:    shutil.copy2(src, dest)
src/superclaude/cli/install_hooks.py:32:from .install_keep import _backup_target, backup_if_differs
src/superclaude/cli/install_hooks.py:294:        # copy2 writes through a link, so a link is tested before exists():
src/superclaude/cli/install_hooks.py:307:            saved = backup_if_differs(src, dest_file) if is_link else None
src/superclaude/cli/install_hooks.py:308:            shutil.copy2(src, dest_file)
src/superclaude/cli/install_hooks.py:570:    ``copy2`` writes the content first and sets the mode last, so the backup is
src/superclaude/cli/install_hooks.py:577:        shutil.copy2(source, backup)
src/superclaude/cli/install_hooks.py:636:            shutil.copy2(src, dest)
src/superclaude/cli/install_keep.py:44:def backup_if_differs(shipped: Path, target: Path) -> Path | None:
src/superclaude/cli/install_keep.py:57:        shutil.copy2(target, backup)
src/superclaude/cli/install_keep.py:81:            backup = backup_if_differs(shipped, target)
src/superclaude/cli/install_keep.py:89:        shutil.copy2(shipped, target)

Each remaining `copy2` use, and why it is not the step this task moved (hand-written below the captured output):

- eval/hook_adapter.py (lines 32, 194, 243, 261, 264, 266, 269): the evaluation tool's verbatim copy and comments about it; it keeps or saves no user file.
- install_hooks.py line 294: a comment.
- install_hooks.py line 308: the hook script installer, which overwrites and saves only the file behind a link; the plan leaves it alone.
- install_hooks.py line 570 (comment) and line 577: its own private settings backup writer, a file-writing helper left to issue 1773.
- install_hooks.py line 636: another hook installer copy with no keep-or-save step.
- install_keep.py line 57: `backup_if_differs` writing the saved copy.
- install_keep.py line 89: the moved step itself (`save_and_replace`).

`backup_if_differs` outside install_keep.py: only install_hooks.py (lines 32 and 307); none of the five installers.
