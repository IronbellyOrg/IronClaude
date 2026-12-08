6d09a46d5f8e2e49bbd08a92ecc780bd6f9474ad
family=ac-statement
defect form: an AC asks for a statement of a fact; the file states a narrower or different fact.
command: grep -n -i -e "outside this repository" -e "not edited" -e "not changed" .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md
before:
9:`/usr/local/bin/coordinator-ensure` was **not edited**. No Coder-owned or installed file was changed. (Scratch files used by this run lived under `/tmp` and are not part of any delivery.) Coder issue 516's current status and where the template's source lives were not checked.
coupled sites: the "Evidence read, nothing edited" paragraph (line 9) is the only place that states what was left unchanged.
after:
9:`/usr/local/bin/coordinator-ensure` was **not edited**. No file outside this repository was changed by this work: no Coder-owned file and no installed file. T
