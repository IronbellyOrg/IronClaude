30d3cae4d27d45b2842d49127387a12039f8760c
family: artifact-fixture-size
defect form: a sentence of the timing note that states the size of the fixture logs wrongly
command: grep -n -e "records each" -e "record and each" .dev/tasks/to-do/TASK-WF-planInput2-20261225-073144/artifacts/t3-sweep-duration.md
before:
  31:The fixture logs are two records each, so this measures the listing and opening of 630 files, not
coupled sites: none (the sentence stands alone; the test it describes is tests/sweep/test_api_retry.py:608-618 and is not edited)
after: 31:Each session log holds one record and each helper log two, so this measures the listing and opening of 630 files, not
