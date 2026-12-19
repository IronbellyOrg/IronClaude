e682ba64a2bc9fb1560bf7dae23aa68164de208e
family=incidental-claim
defect form: a remark about login or non-login shells that the live workspace contradicts
command: grep -n -i -E "login" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t3-commit.md
coupled sites: any other line of t3-commit.md that says which commands need a login shell
before:
18:The image build writes the pinned commit in three places. Each is read with a plain `coder ssh` command and none need
29:`/etc/aidev02/ironclaude-provenance` is the source: it holds `git_sha=` and `install_url=git+https://github.com/Ironb
after: probe re-run: 1 hit line (18, the reworded sentence)
