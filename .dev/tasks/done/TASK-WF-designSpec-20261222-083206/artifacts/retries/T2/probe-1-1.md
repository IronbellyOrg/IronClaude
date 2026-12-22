f60c09dd23fd81a3f49768d017c73d1c6f5bd448
family: line-count-evidence
defect form: a required evidence line for the finished task is not in ./artifacts/line-count.md
command: grep -n 'Task' .dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/line-count.md
before:
3:Task 1 done:  2 files changed, 66 insertions(+), 3 deletions(-)
coupled sites: ./artifacts/t2-fails-before.log and ./artifacts/t2-pass.log (the other evidence files of this task; both exist)
after:
3:Task 1 done:  2 files changed, 66 insertions(+), 3 deletions(-)
4:Task 2 done:  4 files changed, 106 insertions(+), 12 deletions(-)
