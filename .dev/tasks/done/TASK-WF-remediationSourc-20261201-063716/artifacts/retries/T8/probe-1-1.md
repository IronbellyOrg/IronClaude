25aab1b49ae8c9fe861a1cb44489e894a973995c
family: gate-escalation (F1.1): the whole-suite gate failed in this workspace for environment reasons (no ruff in the venv, the global git ignore of this workspace); an unpinned ruff was installed.
command: grep -n -F -e "uv pip install ruff" -e "stops the task" -- t8-gates.log
before: t8-gates.log:12:After uv pip install ruff (venv only) and with a clean git environment (GIT_CONFIG_GLOBAL=/dev/null, empty XDG_CONFIG_HOME), the same three tests on the changed tree:
coupled sites: t8-gates.log section 1 and 1a, and the "Checks run" paragraph of t8-pr-body.md (the numbers of the whole-suite run).

family: pr-closing-keyword (F1.2)
defect form: the PR body closes issue 970 with a keyword although the plugin parity item stays open.
command: grep -n -F -e "Fixes #970" -- t8-pr-body.md
before: t8-pr-body.md:1:Fixes #970
coupled sites: none (one closing keyword in the body).

family: evidence-overclaim (F1.3)
defect form: the body says all ten sites were compared in t4-equivalence.log, but the script has no case for line 595.
command: grep -n -F -e "78 comparisons" -e "595" -- t8-pr-body.md t4-equivalence.sh
before: t8-pr-body.md:11 holds "78 comparisons"; t4-equivalence.sh has no 595 case.
coupled sites: the comparison count in t8-pr-body.md line 11 and the "same" lines of t4-equivalence.log.
