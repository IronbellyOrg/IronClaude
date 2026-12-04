c2b5674d84ab471798ba908a7416ea3cacad24b9
family status-extra-refusal-reason (from review r1-1, finding F1.1)
defect form: a refusal reason or write guard for Status that source.md section 3.3 and the failure matrix do not list
command: grep -n -F -e 'Pipeline was not set' -e withholds -e 'pipeline :=' src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
before:
  748:    Pipeline that could not be set also withholds the Status write. Nothing is
  797:            and (pipeline := report.rows.get("Pipeline"))
  800:            report.not_set(name, subject, "Pipeline was not set")
coupled sites: the Status branch of the loop in sync_project (the elif on report.rows Pipeline), the sync_project docstring sentence about withholding, and the temporary check script /tmp/t3_check/check_t3.py expectation of the same reason
after:
  (no hits)
