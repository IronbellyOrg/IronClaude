start=40ad2896db86826c77ee7cfcaf84bacac0bdcf0f tree=e104d92a7a8b95b843ee24932b5ee76e0b5bfd64
T6.AC1 unmet [F1.1,F1.2] src/superclaude/skills/sc-post-release-protocol/SKILL.md:154
T6.AC2 met src/superclaude/skills/sc-post-release-protocol/SKILL.md:115
T6.AC3 met .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log:85
T6.AC4 met .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t6-green.log:44
T6.AC5 met src/superclaude/cli/eval/suites/post_release_command_contract.yaml:64
F1.1 sev=blocking trigger=B2 ac=T6.AC1 at=src/superclaude/skills/sc-post-release-protocol/SKILL.md:150 anchor=src/superclaude/skills/sc-post-release-protocol/SKILL.md:154 chk=n,y,n,n family=diff-base-order fix=reword the Additive bullet so the delta runs from the diff base of the paragraph below instead of that baseline tag, and say an unusable baseline tag makes the run ground-up only when neither --since nor an anchor_check=OBJECT_OK anchor gives a base first=A1 origin=inherited: the unchanged Additive bullet still tells the run to diff from the baseline tag while the new diff base paragraph puts --since and a stored anchor first
F1.2 sev=blocking trigger=B2 ac=T6.AC1 at=src/superclaude/skills/sc-post-release-protocol/SKILL.md:118 anchor=src/superclaude/skills/sc-post-release-protocol/SKILL.md:154 chk=n,y,n,n family=diff-base-order fix=replace the parenthetical with (<prev_base> is the diff base of Wave 1; <this_ref> is this release's tag, or its anchor commit before the tag) first=A1 origin=new: the new parenthetical defines prev_base as the stored anchor else prev_tag, leaving out --since and the missing-anchor-object rule
F2.1 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:23 anchor=src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:13 chk=n,n,n,n family=wrong-direction-ref fix=change section below to section above first=A1 origin=new: Step 1 says the Diff base section is below but it is above
F3.1 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/SKILL.md:116 anchor=src/superclaude/skills/sc-post-release-protocol/SKILL.md:143 chk=n,n,n,n family=anchor-warn-worktree fix=drop the working-tree clause first=A1 origin=new: the anchor-route WARN names a working-tree comparison that no anchor-route step makes
F1.1 resolved
F1.2 resolved
