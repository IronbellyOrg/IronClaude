b08226fb8750ebcb7cd5ad15f20531e9d8264920
family: scratch-env
defect form: the scratch HOME and CLAUDE_CONFIG_DIR are set only for the starts of the real program, not for every command of the task
command: grep -n -e 'HOME' -e 'CLAUDE_CONFIG_DIR' .dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof-run.sh .dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
before:
t1-proof-run.sh:17: P=(timeout 90 env -u XDG_CONFIG_HOME ... "HOME=$S/home" "CLAUDE_CONFIG_DIR=$S/config")
t1-proof.md:13: - Every start of the real program ran behind this prefix (log) ...
t1-proof.md:56: - Only the starts of the real program got the scratch `HOME` and `CLAUDE_CONFIG_DIR` (the prefix above). ...
coupled sites: the whole record depends on the run's log, so a new run means every value in the record that names the scratch folder, a time or a file list is rewritten from the new log (record lines 5, 7, 11-13, 22-33, 50-55); the log file itself is replaced by the new run.
after:
after: t1-proof-run.sh:9:export HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config"
after: t1-proof-run.sh:18:P=(timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR "HOME=$S/home" "CLAUDE_CONFIG_DIR=$S/config")
after: t1-proof.md:7:The run was started on the coordinator's answer of 12:55Z, 2026-12-26: "Go: export HOME and CLAUDE_CONFIG_DIR right after the scratch folder is made so they hold for every command, chang
after: t1-proof.md:13:- Every start of the real program ran behind this prefix (log), which is left out below: `timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUD
after: t1-proof.md:14:- Right after it makes those folders the script exports `HOME` as the `home` folder and `CLAUDE_CONFIG_DIR` as the `config` folder of the scratch folder (script line 9; read from the sc
after: t1-proof.md:55:- By hand, after the script, at 2026-12-26T12:59:41Z (not in the log), with `HOME=/tmp/sc-proof.vFG1kf96/home` and `CLAUDE_CONFIG_DIR=/tmp/sc-proof.vFG1kf96/config` set on the command: 
after: t1-proof.md:61:This section is the executor's account and is not taken from the log of this run. Two earlier runs of the proof on the same day were replaced. The run before this one (scratch folder `/
