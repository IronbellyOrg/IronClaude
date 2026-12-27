# Dry run of the first packing run (Task 5), made 2026-12-27T01:15:06Z at HEAD 0b2343009742ed464bcb34d6b7c74232a6b81d5a

The sizes below are the sizes of the originals. The size of the archives is only known after packing.
Nothing was packed, removed or staged by these runs: each is a dry run that writes one list file to the ignored folder .dev/evidence/dev-archive/.

## Baseline before the first run (everything outside this package's folder)
command: git status --porcelain=v1 -- . ':(exclude).dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026' > .dev/evidence/dev-archive/t5-status-before.txt
before: sha256=9e630bfad21923807298ba2806f9bfb1f3ed79f43eca7adb6a26b36bc82046ae lines=41

## Before values
git ls-files | wc -l        : 68234
git ls-files .dev | wc -l   : 64615
du -sb .dev                 : 1303509182 bytes

## .dev/tasks/done, packing age 7 days
command: uv run superclaude dev-archive plan .dev/tasks/done --age-days 7 --list-out .dev/evidence/dev-archive/pack-tasks-done-7.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-tasks-done-7.out (268 lines)
week	items	files	bytes	parts
2026-W49	1	233	25367824	1
2026-W50	23	1251	12661018	1
2026-W51	66	4402	38383784	1
total to pack: 90 items, 5886 files, 76412626 bytes of originals, 3 parts
not old enough: 156 items
skipped: 8 items
  4	a file has a secret hit	494 files	33866281 bytes
  2	holds a symbolic link or another entry that is not a regular file or folder	1508 files	148254730 bytes
  2	on the keep list	118 files	1081350 bytes
list file: .dev/evidence/dev-archive/pack-tasks-done-7.list  sha256=c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b
ten largest skipped items (bytes, files, item, reason):
  141360587	99	.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321	holds a symbolic link or another entry that is not a regular file or folder
  9561743	304	.dev/tasks/done/TASK-WF-designSpecRev1-20261217-230307	a file has a secret hit
  8808317	91	.dev/tasks/done/TASK-WF-designSpec-20261211-130756	a file has a secret hit
  8177664	30	.dev/tasks/done/TASK-WF-issueSummary-20261212-015732	a file has a secret hit
  7318557	69	.dev/tasks/done/TASK-WF-designSpec-20261211-122459	a file has a secret hit
  6894143	1409	.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943	holds a symbolic link or another entry that is not a regular file or folder
  640441	60	.dev/tasks/done/TASK-WF-review-20261215-062601	on the keep list (tests/docs/test_post_release_docs.py:41)
  440909	58	.dev/tasks/done/TASK-WF-planTheFixForIss-20261123-185337	on the keep list (.pre-commit-config.yaml:15)
list file: .dev/evidence/dev-archive/pack-tasks-done-7.list sha256=c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b rows=90

## .dev/tasks/done, packing age 14 days
command: uv run superclaude dev-archive plan .dev/tasks/done --age-days 14 --list-out .dev/evidence/dev-archive/pack-tasks-done-14.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-tasks-done-14.out (267 lines)
week	items	files	bytes	parts
2026-W49	1	233	25367824	1
2026-W50	23	1251	12661018	1
total to pack: 24 items, 1484 files, 38028842 bytes of originals, 2 parts
not old enough: 224 items
skipped: 6 items
  3	a file has a secret hit	190 files	24304538 bytes
  2	holds a symbolic link or another entry that is not a regular file or folder	1508 files	148254730 bytes
  1	on the keep list	58 files	440909 bytes
list file: .dev/evidence/dev-archive/pack-tasks-done-14.list  sha256=6255837122fba7b797f98813ed3b0a657976b74ed007af4fedd9ab053487305d
ten largest skipped items (bytes, files, item, reason):
  141360587	99	.dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321	holds a symbolic link or another entry that is not a regular file or folder
  8808317	91	.dev/tasks/done/TASK-WF-designSpec-20261211-130756	a file has a secret hit
  8177664	30	.dev/tasks/done/TASK-WF-issueSummary-20261212-015732	a file has a secret hit
  7318557	69	.dev/tasks/done/TASK-WF-designSpec-20261211-122459	a file has a secret hit
  6894143	1409	.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943	holds a symbolic link or another entry that is not a regular file or folder
  440909	58	.dev/tasks/done/TASK-WF-planTheFixForIss-20261123-185337	on the keep list (.pre-commit-config.yaml:15)
list file: .dev/evidence/dev-archive/pack-tasks-done-14.list sha256=6255837122fba7b797f98813ed3b0a657976b74ed007af4fedd9ab053487305d rows=24

## .dev/tasks/done, packing age 30 days
command: uv run superclaude dev-archive plan .dev/tasks/done --age-days 30 --list-out .dev/evidence/dev-archive/pack-tasks-done-30.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-tasks-done-30.out (263 lines)
week	items	files	bytes	parts
total to pack: 0 items, 0 files, 0 bytes of originals, 0 parts
not old enough: 253 items
skipped: 1 items
  1	on the keep list	58 files	440909 bytes
list file: .dev/evidence/dev-archive/pack-tasks-done-30.list  sha256=9a1bcd4fc7d421350b3be554c10efd1b720b0760f6ae7bb0898b235db015d563
ten largest skipped items (bytes, files, item, reason):
  440909	58	.dev/tasks/done/TASK-WF-planTheFixForIss-20261123-185337	on the keep list (.pre-commit-config.yaml:15)
list file: .dev/evidence/dev-archive/pack-tasks-done-30.list sha256=9a1bcd4fc7d421350b3be554c10efd1b720b0760f6ae7bb0898b235db015d563 rows=0

## .dev/tasks/archive, packing age 7 days
command: uv run superclaude dev-archive plan .dev/tasks/archive --age-days 7 --list-out .dev/evidence/dev-archive/pack-tasks-archive-7.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-tasks-archive-7.out (791 lines)
week	items	files	bytes	parts
2026-W40	2	208	3570550	1
2026-W47	11	57	523234	1
2026-W48	41	325	3677418	1
2026-W49	139	983	9455548	1
2026-W50	55	376	4340263	1
2026-W51	133	1286	17234475	1
total to pack: 381 items, 3235 files, 38801488 bytes of originals, 6 parts
not old enough: 391 items
skipped: 1 items
  1	on the keep list	41 files	209915 bytes
list file: .dev/evidence/dev-archive/pack-tasks-archive-7.list  sha256=a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a
ten largest skipped items (bytes, files, item, reason):
  209915	41	.dev/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531	on the keep list (.pre-commit-config.yaml:22)
list file: .dev/evidence/dev-archive/pack-tasks-archive-7.list sha256=a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a rows=381

## .dev/tasks/archive, packing age 14 days
command: uv run superclaude dev-archive plan .dev/tasks/archive --age-days 14 --list-out .dev/evidence/dev-archive/pack-tasks-archive-14.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-tasks-archive-14.out (790 lines)
week	items	files	bytes	parts
2026-W40	2	208	3570550	1
2026-W47	11	57	523234	1
2026-W48	41	325	3677418	1
2026-W49	139	983	9455548	1
2026-W50	55	376	4340263	1
total to pack: 248 items, 1949 files, 21567013 bytes of originals, 5 parts
not old enough: 524 items
skipped: 1 items
  1	on the keep list	41 files	209915 bytes
list file: .dev/evidence/dev-archive/pack-tasks-archive-14.list  sha256=7b4179434a39bdb01edd599324bc1d6ecd910cfc2ca0f1292b1e549180299560
ten largest skipped items (bytes, files, item, reason):
  209915	41	.dev/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531	on the keep list (.pre-commit-config.yaml:22)
list file: .dev/evidence/dev-archive/pack-tasks-archive-14.list sha256=7b4179434a39bdb01edd599324bc1d6ecd910cfc2ca0f1292b1e549180299560 rows=248

## .dev/tasks/archive, packing age 30 days
command: uv run superclaude dev-archive plan .dev/tasks/archive --age-days 30 --list-out .dev/evidence/dev-archive/pack-tasks-archive-30.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-tasks-archive-30.out (788 lines)
week	items	files	bytes	parts
2026-W40	2	208	3570550	1
2026-W47	11	57	523234	1
2026-W48	29	185	2000923	1
total to pack: 42 items, 450 files, 6094707 bytes of originals, 3 parts
not old enough: 730 items
skipped: 1 items
  1	on the keep list	41 files	209915 bytes
list file: .dev/evidence/dev-archive/pack-tasks-archive-30.list  sha256=5a6d2b1ff5d3b4ed084892cf51ceebdda3af3422b5d6c9a76505e6a686501f78
ten largest skipped items (bytes, files, item, reason):
  209915	41	.dev/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531	on the keep list (.pre-commit-config.yaml:22)
list file: .dev/evidence/dev-archive/pack-tasks-archive-30.list sha256=5a6d2b1ff5d3b4ed084892cf51ceebdda3af3422b5d6c9a76505e6a686501f78 rows=42

## .dev/archive, packing age 7 days
command: uv run superclaude dev-archive plan .dev/archive --age-days 7 --list-out .dev/evidence/dev-archive/pack-dev-archive-7.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-dev-archive-7.out (21 lines)
week	items	files	bytes	parts
2026-W51	9	1883	36910440	1
total to pack: 9 items, 1883 files, 36910440 bytes of originals, 1 parts
not old enough: 0 items
skipped: 1 items
  1	a file has a secret hit	2835 files	75981577 bytes
list file: .dev/evidence/dev-archive/pack-dev-archive-7.list  sha256=c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d
ten largest skipped items (bytes, files, item, reason):
  75981577	2835	.dev/archive/worktree-reports-20261126	a file has a secret hit
list file: .dev/evidence/dev-archive/pack-dev-archive-7.list sha256=c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d rows=9

## .dev/archive, packing age 14 days
command: uv run superclaude dev-archive plan .dev/archive --age-days 14 --list-out .dev/evidence/dev-archive/pack-dev-archive-14.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-dev-archive-14.out (19 lines)
week	items	files	bytes	parts
total to pack: 0 items, 0 files, 0 bytes of originals, 0 parts
not old enough: 10 items
skipped: 0 items
list file: .dev/evidence/dev-archive/pack-dev-archive-14.list  sha256=77f82407cda7c8af5ab3c219e754adc3bfaaa0dfa8f78afa02a521559c3e1bb5
ten largest skipped items (bytes, files, item, reason):
list file: .dev/evidence/dev-archive/pack-dev-archive-14.list sha256=77f82407cda7c8af5ab3c219e754adc3bfaaa0dfa8f78afa02a521559c3e1bb5 rows=0

## .dev/archive, packing age 30 days
command: uv run superclaude dev-archive plan .dev/archive --age-days 30 --list-out .dev/evidence/dev-archive/pack-dev-archive-30.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-dev-archive-30.out (19 lines)
week	items	files	bytes	parts
total to pack: 0 items, 0 files, 0 bytes of originals, 0 parts
not old enough: 10 items
skipped: 0 items
list file: .dev/evidence/dev-archive/pack-dev-archive-30.list  sha256=4db704ef9dfe0583f719afa831a234278cbd7875649da3976c0783755b0210c5
ten largest skipped items (bytes, files, item, reason):
list file: .dev/evidence/dev-archive/pack-dev-archive-30.list sha256=4db704ef9dfe0583f719afa831a234278cbd7875649da3976c0783755b0210c5 rows=0

## .dev/reflect, packing age 7 days
command: uv run superclaude dev-archive plan .dev/reflect --age-days 7 --list-out .dev/evidence/dev-archive/pack-reflect-7.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-reflect-7.out (406 lines)
week	items	files	bytes	parts
2026-W22	3	12	92063	1
2026-W23	24	122	724340	1
2026-W24	10	34	182964	1
2026-W25	15	55	2749908	1
2026-W26	1	3	71733	1
2026-W27	16	45	948925	1
2026-W45	1	35	167603	1
2026-W51	5	15	84139	1
total to pack: 75 items, 321 files, 5021675 bytes of originals, 8 parts
not old enough: 78 items
skipped: 234 items
  234	on the keep list	5171 files	46162428 bytes
list file: .dev/evidence/dev-archive/pack-reflect-7.list  sha256=740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85
ten largest skipped items (bytes, files, item, reason):
  1003352	61	.dev/reflect/pre-designSpecRev1-20261217220005	on the keep list (scripts/reflect_verdict_replay.py:92)
  832784	48	.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206	on the keep list (scripts/reflect_verdict_replay.py:92)
  830903	37	.dev/reflect/pre-design-20261104164711	on the keep list (tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml:6)
  813671	59	.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625	on the keep list (scripts/reflect_verdict_replay.py:92)
  790161	47	.dev/reflect/pre-TASK-WF-designSpecRegen1-20261213-071027-20261213072218	on the keep list (scripts/reflect_verdict_replay.py:92)
  784737	35	.dev/reflect/pre-TASK-WF-design-20261126-180705-20261126181113	on the keep list (scripts/reflect_verdict_replay.py:92)
  734407	58	.dev/reflect/pre-designSpec-20261217205647	on the keep list (scripts/reflect_verdict_replay.py:92)
  703128	30	.dev/reflect/pre-TASK-WF-blockerStage4-20261116-030206-20261116174332	on the keep list (scripts/reflect_verdict_replay.py:92)
  688954	53	.dev/reflect/pre-TASK-WF-planSource-20261215-162652-20261215163331	on the keep list (scripts/reflect_verdict_replay.py:92)
  680683	34	.dev/reflect/pre-TASK-WF-orcaWorkerContra-20261103-012232-20261103055307	on the keep list (scripts/reflect_verdict_replay.py:92)
list file: .dev/evidence/dev-archive/pack-reflect-7.list sha256=740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85 rows=75

## .dev/reflect, packing age 14 days
command: uv run superclaude dev-archive plan .dev/reflect --age-days 14 --list-out .dev/evidence/dev-archive/pack-reflect-14.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-reflect-14.out (405 lines)
week	items	files	bytes	parts
2026-W22	3	12	92063	1
2026-W23	24	122	724340	1
2026-W24	10	34	182964	1
2026-W25	15	55	2749908	1
2026-W26	1	3	71733	1
2026-W27	16	45	948925	1
2026-W45	1	35	167603	1
total to pack: 70 items, 306 files, 4937536 bytes of originals, 7 parts
not old enough: 112 items
skipped: 205 items
  205	on the keep list	4387 files	36890637 bytes
list file: .dev/evidence/dev-archive/pack-reflect-14.list  sha256=c3a88bf7e12bbc14490b6b93d01f95cc943ed9ceb2ccaa630299a47f7ae5beb2
ten largest skipped items (bytes, files, item, reason):
  830903	37	.dev/reflect/pre-design-20261104164711	on the keep list (tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml:6)
  784737	35	.dev/reflect/pre-TASK-WF-design-20261126-180705-20261126181113	on the keep list (scripts/reflect_verdict_replay.py:92)
  703128	30	.dev/reflect/pre-TASK-WF-blockerStage4-20261116-030206-20261116174332	on the keep list (scripts/reflect_verdict_replay.py:92)
  680683	34	.dev/reflect/pre-TASK-WF-orcaWorkerContra-20261103-012232-20261103055307	on the keep list (scripts/reflect_verdict_replay.py:92)
  671313	42	.dev/reflect/pre-designSpecRev1-20261211172120	on the keep list (scripts/reflect_verdict_replay.py:92)
  668815	33	.dev/reflect/pre-TASK-WF-orcaWorkerContra-20261102-231950-20261102232329	on the keep list (scripts/reflect_verdict_replay.py:92)
  655402	31	.dev/reflect/pre-phase1RemovalSpe-20261029185357	on the keep list (scripts/reflect_verdict_replay.py:92)
  646655	51	.dev/reflect/pre-TASK-WF-design-20261126-162939-20261126164050	on the keep list (scripts/reflect_verdict_replay.py:92)
  641618	47	.dev/reflect/pre-TASK-WF-scIssueCommand-20261104-064713-20261104081732	on the keep list (scripts/reflect_verdict_replay.py:92)
  569623	33	.dev/reflect/pre-TASK-WF-brainstormFixBri-20261106-113538-20261106113956	on the keep list (scripts/reflect_verdict_replay.py:92)
list file: .dev/evidence/dev-archive/pack-reflect-14.list sha256=c3a88bf7e12bbc14490b6b93d01f95cc943ed9ceb2ccaa630299a47f7ae5beb2 rows=70

## .dev/reflect, packing age 30 days
command: uv run superclaude dev-archive plan .dev/reflect --age-days 30 --list-out .dev/evidence/dev-archive/pack-reflect-30.list
exit code: 0   full output: .dev/evidence/dev-archive/plan-reflect-30.out (405 lines)
week	items	files	bytes	parts
2026-W22	3	12	92063	1
2026-W23	24	122	724340	1
2026-W24	10	34	182964	1
2026-W25	15	55	2749908	1
2026-W26	1	3	71733	1
2026-W27	16	45	948925	1
2026-W45	1	35	167603	1
total to pack: 70 items, 306 files, 4937536 bytes of originals, 7 parts
not old enough: 174 items
skipped: 143 items
  143	on the keep list	2984 files	26487849 bytes
list file: .dev/evidence/dev-archive/pack-reflect-30.list  sha256=cc6a35781e91ce67723aa99744d59094bcc5d7ff0a5c49d3f230229d816ab272
ten largest skipped items (bytes, files, item, reason):
  830903	37	.dev/reflect/pre-design-20261104164711	on the keep list (tests/cli/reflect/fixtures/panel_lint_legacy/return-contract.yaml:6)
  784737	35	.dev/reflect/pre-TASK-WF-design-20261126-180705-20261126181113	on the keep list (scripts/reflect_verdict_replay.py:92)
  703128	30	.dev/reflect/pre-TASK-WF-blockerStage4-20261116-030206-20261116174332	on the keep list (scripts/reflect_verdict_replay.py:92)
  680683	34	.dev/reflect/pre-TASK-WF-orcaWorkerContra-20261103-012232-20261103055307	on the keep list (scripts/reflect_verdict_replay.py:92)
  668815	33	.dev/reflect/pre-TASK-WF-orcaWorkerContra-20261102-231950-20261102232329	on the keep list (scripts/reflect_verdict_replay.py:92)
  655402	31	.dev/reflect/pre-phase1RemovalSpe-20261029185357	on the keep list (scripts/reflect_verdict_replay.py:92)
  646655	51	.dev/reflect/pre-TASK-WF-design-20261126-162939-20261126164050	on the keep list (scripts/reflect_verdict_replay.py:92)
  641618	47	.dev/reflect/pre-TASK-WF-scIssueCommand-20261104-064713-20261104081732	on the keep list (scripts/reflect_verdict_replay.py:92)
  569623	33	.dev/reflect/pre-TASK-WF-brainstormFixBri-20261106-113538-20261106113956	on the keep list (scripts/reflect_verdict_replay.py:92)
  546843	28	.dev/reflect/pre-TASK-WF-implementStages0-20261111-202912-20261111203517	on the keep list (scripts/reflect_verdict_replay.py:92)
list file: .dev/evidence/dev-archive/pack-reflect-30.list sha256=cc6a35781e91ce67723aa99744d59094bcc5d7ff0a5c49d3f230229d816ab272 rows=70

## Baseline after the last run
after:  sha256=9e630bfad21923807298ba2806f9bfb1f3ed79f43eca7adb6a26b36bc82046ae lines=41
baseline check: pass (both values are the same before and after the runs)
argv: sha256sum .dev/evidence/dev-archive/pack-tasks-done-7.list .dev/evidence/dev-archive/pack-tasks-done-14.list .dev/evidence/dev-archive/pack-tasks-done-30.list .dev/evidence/dev-archive/pack-tasks-archive-7.list .dev/evidence/dev-archive/pack-tasks-archive-14.list .dev/evidence/dev-archive/pack-tasks-archive-30.list .dev/evidence/dev-archive/pack-dev-archive-7.list .dev/evidence/dev-archive/pack-dev-archive-14.list .dev/evidence/dev-archive/pack-dev-archive-30.list .dev/evidence/dev-archive/pack-reflect-7.list .dev/evidence/dev-archive/pack-reflect-14.list .dev/evidence/dev-archive/pack-reflect-30.list
exit code: 0
result: pass
complete: yes
summary: kind=command kept=12 of=12 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/t5-dry-run-20261227T012043Z-293533ce.log sha256=293533ce7b2e2b80b369ca28e3184fa563f43769c923af4af077bb00b93b0210 bytes=1391 lines=12 redactions=0
@@ raw 1-12 sha256=293533ce7b2e2b80b369ca28e3184fa563f43769c923af4af077bb00b93b0210
c161f9e690f04eeedf55b3b2203b137662bea56191bb41678480f07cbbefc22b  .dev/evidence/dev-archive/pack-tasks-done-7.list
6255837122fba7b797f98813ed3b0a657976b74ed007af4fedd9ab053487305d  .dev/evidence/dev-archive/pack-tasks-done-14.list
9a1bcd4fc7d421350b3be554c10efd1b720b0760f6ae7bb0898b235db015d563  .dev/evidence/dev-archive/pack-tasks-done-30.list
a63363c1fb029ccdfd7952f79089dde7833f0e9cb11c6a5478796d7e7274ad6a  .dev/evidence/dev-archive/pack-tasks-archive-7.list
7b4179434a39bdb01edd599324bc1d6ecd910cfc2ca0f1292b1e549180299560  .dev/evidence/dev-archive/pack-tasks-archive-14.list
5a6d2b1ff5d3b4ed084892cf51ceebdda3af3422b5d6c9a76505e6a686501f78  .dev/evidence/dev-archive/pack-tasks-archive-30.list
c6bdc8db5d7468e9c203ac076fdbfa63e80b3ed25c66809ae2c45b1f86cfd90d  .dev/evidence/dev-archive/pack-dev-archive-7.list
77f82407cda7c8af5ab3c219e754adc3bfaaa0dfa8f78afa02a521559c3e1bb5  .dev/evidence/dev-archive/pack-dev-archive-14.list
4db704ef9dfe0583f719afa831a234278cbd7875649da3976c0783755b0210c5  .dev/evidence/dev-archive/pack-dev-archive-30.list
740d4f466a2b6913b4532cb761e37d3ca1688631e8d5a08e8e28f919d66c2a85  .dev/evidence/dev-archive/pack-reflect-7.list
c3a88bf7e12bbc14490b6b93d01f95cc943ed9ceb2ccaa630299a47f7ae5beb2  .dev/evidence/dev-archive/pack-reflect-14.list
cc6a35781e91ce67723aa99744d59094bcc5d7ff0a5c49d3f230229d816ab272  .dev/evidence/dev-archive/pack-reflect-30.list
