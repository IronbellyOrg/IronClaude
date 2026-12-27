ff1fc872a94a3779aeb7b4809ad3f1aa823596be

## family archive-size-claim
defect form: a statement about the size of the archive files that the dry run cannot support, since it knows only the sizes of the originals
command: grep -n -i -E "larger than|1,000 KB|only known after packing" .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-ask.md .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-dry-run.md
before:
  .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-ask.md:15:The sizes are the sizes of the originals; the size of the archives is only known after packing. An item is one folder directly inside the named folder. Before values: 68,234 tracked files in the repository, 64,615 of them under `.dev`, and `.dev` holds 1,303,509,182 bytes on disk.
  .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-ask.md:46:Risk: the real run removes up to 11,325 tracked files from the working tree and adds up to 18 archive files larger than 1,000 KB to one commit. The originals stay in git history, and an original is removed only after its packed copy was read back with the same sha256, but a person or tool that opens a packed path directly finds it gone and must use `superclaude dev-archive read` or `restore`. An item that changed after the dry run is left alone and reported.
  .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-dry-run.md:3:The sizes below are the sizes of the originals. The size of the archives is only known after packing.
coupled sites: the Risks line and the Risk line of the ask file; the first lines of the dry-run summary
after:
  .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-ask.md:15:The sizes are the sizes of the originals; the size of the archives is only known after packing. An item is one folder directly inside the named folder. Before values: 68,234 tracked files in the repository, 64,615 of them under `.dev`, and `.dev` holds 1,303,509,182 bytes on disk.
  .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-ask.md:46:Risk: the real run removes up to 11,325 tracked files from the working tree and adds up to 18 weekly archive files, plus their index files, to one commit; the size of each archive is only known after packing. The originals stay in git history, and an original is removed only after its packed copy was read back with the same sha256, but a person or tool that opens a packed path directly finds it gone and must use `superclaude dev-archive read` or `restore`. An item that changed after the dry run is left alone and reported.
  .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t5-dry-run.md:3:The sizes below are the sizes of the originals. The size of the archives is only known after packing.
