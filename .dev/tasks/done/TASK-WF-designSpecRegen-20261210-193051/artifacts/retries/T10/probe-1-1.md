6972cb8d7ab1ccfff24b6c8d655b8384fa627ba2
## family bug-body-fields
defect form: a filed bug body missing one of the fields Task 10 lists.
command: grep -n -i -e requirement /tmp/t1172.UfQSBbyD/drafts/bug-1.md /tmp/t1172.UfQSBbyD/drafts/bug-2.md
before:
/tmp/t1172.UfQSBbyD/drafts/bug-1.md:19:- Requirement affected: the sweep is read-only (it publishes one report and changes nothing else).
coupled sites: the two bug drafts and their filed issues #1278 and #1279
after:
/tmp/t1172.UfQSBbyD/drafts/bug-1.md:19:- Requirement affected: the sweep is read
/tmp/t1172.UfQSBbyD/drafts/bug-2.md:23:- Requirement affected: the session sweep
