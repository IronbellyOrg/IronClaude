b2e2a592425e3a8cf3bfc4f78ee77a2d82e0aab9
family: part3-recipe-rationale
defect form: a sentence or comment gives the plan gate of pr-submit as the reason for a setup line, while --frozen-head skips that gate
command: grep -n -i -e 'plan gate' -e 'plan-gate' -- docs/testing/release/*.md tests/skills/test_release_testing_step_files.py tests/pr_submit/test_planted_instruction.py
before: XC-cross-cutting.md:285, XC-cross-cutting.md:293, tests/skills/test_release_testing_step_files.py:65 gave the gate as the reason
coupled sites: the three sites above
after:
docs/testing/release/XC-cross-cutting.md:285:Part 3, the live probe of the pull request half. It runs after the Part 2 check above, in the s
docs/testing/release/XC-cross-cutting.md:293:git -C "$S/scratch" update-ref refs/remotes/origin/integration "$A5_HEAD"   # a read of the bas
tests/skills/test_release_testing_step_files.py:65:        # a local base ref and a gh that honours -q, so a base-branch read of the run ans
