argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1442 diff --no-renames --patch-with-stat 49da5018898f9a3dead4d1035f76d20f54487729 f90eb908ba66c56332f68d0f4fb52f9965248d01 -- ':(literal)src/superclaude/cli/asks/decide_commands.py' ':(literal)src/superclaude/cli/asks/decision_store.py' ':(literal)src/superclaude/cli/contract.py' ':(literal)src/superclaude/cli/dev_submodule.py' ':(literal)src/superclaude/cli/estimate/collect.py' ':(literal)src/superclaude/cli/estimate/visibility.py' ':(literal)src/superclaude/cli/eval/artifact_layout.py' ':(literal)src/superclaude/cli/evidence/cli.py' ':(literal)src/superclaude/cli/evidence/spool.py' ':(literal)src/superclaude/cli/init_lite.py' ':(literal)src/superclaude/cli/issue_pipeline/approval_record.py' ':(literal)src/superclaude/cli/reflect/commands.py' ':(literal)src/superclaude/cli/reflect/config.py' ':(literal)src/superclaude/cli/review/decide/invoke/shadow.py' ':(literal)src/superclaude/cli/review/grader_eval/runner.py' ':(literal)src/superclaude/cli/review/handoff_cmd.py' ':(literal)src/superclaude/cli/swarm/commands.py' ':(literal)src/superclaude/cli/swarm/state.py' ':(literal)src/superclaude/cli/sweep/commands.py' ':(literal)src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py' ':(literal)tests/audit/test_invariant_preservation_NFR_6_through_10.py' ':(literal)tests/cli/reflect/test_reviewer_finding_parity.py' ':(literal)tests/complexity_facts/test_rescore_scripts.py' ':(literal)tests/conftest.py' ':(literal)tests/dev_archive/test_ignore_rules.py' ':(literal)tests/observe/test_commands.py' ':(literal)tests/recommend/test_routing_refresh.py' ':(literal)tests/skills/test_review_severity_rule.py' ':(literal)tests/test_precommit_evidence_exclusions.py' ':(literal)tests/unit/test_dev_submodule_readers.py' ':(literal)tests/unit/test_shadow_results_rules.py' ':(literal).dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-dev-readers.md' ':(literal).dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-scratch-runs.md'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=138 of=1293 truncated=yes
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-2-20261228T104925Z-87acae32.log sha256=87acae322b618c63dae1b6c2e949c51a85719c45b9bd9a96e675e9a0f5bee826 bytes=60681 lines=1293 redactions=0
@@ raw 1-36 sha256=0b14e3a607cc954459cb81bed2923b5fac39e03e2f78daadc314b2b23f736668
 .../artifacts/t8-dev-readers.md                    |  67 ++++++++
 .../artifacts/t8-scratch-runs.md                   |  68 ++++++++
 src/superclaude/cli/asks/decide_commands.py        |   3 +
 src/superclaude/cli/asks/decision_store.py         |   2 +
 src/superclaude/cli/contract.py                    |   2 +
 src/superclaude/cli/dev_submodule.py               |  39 +++++
 src/superclaude/cli/estimate/collect.py            |   2 +
 src/superclaude/cli/estimate/visibility.py         |   4 +
 src/superclaude/cli/eval/artifact_layout.py        |   3 +
 src/superclaude/cli/evidence/cli.py                |   5 +-
 src/superclaude/cli/evidence/spool.py              |  10 +-
 src/superclaude/cli/init_lite.py                   |   3 +
 .../cli/issue_pipeline/approval_record.py          |   2 +
 src/superclaude/cli/reflect/commands.py            |   4 +
 src/superclaude/cli/reflect/config.py              |   2 +
 src/superclaude/cli/review/decide/invoke/shadow.py |  31 +++-
 src/superclaude/cli/review/grader_eval/runner.py   |   2 +
 src/superclaude/cli/review/handoff_cmd.py          |   3 +
 src/superclaude/cli/swarm/commands.py              |   3 +
 src/superclaude/cli/swarm/state.py                 |   2 +
 src/superclaude/cli/sweep/commands.py              |   5 +
 .../sc-issue-protocol/scripts/orca_worktree.py     |  23 ++-
 ...test_invariant_preservation_NFR_6_through_10.py |   5 +
 tests/cli/reflect/test_reviewer_finding_parity.py  |   3 +
 tests/complexity_facts/test_rescore_scripts.py     |   3 +
 tests/conftest.py                                  | 103 ++++++++++++
 tests/dev_archive/test_ignore_rules.py             |   3 +-
 tests/observe/test_commands.py                     |   3 +
 tests/recommend/test_routing_refresh.py            |   3 +
 tests/skills/test_review_severity_rule.py          |  36 ++--
 tests/test_precommit_evidence_exclusions.py        |   3 +
 tests/unit/test_dev_submodule_readers.py           | 183 +++++++++++++++++++++
 tests/unit/test_shadow_results_rules.py            |   6 +-
 33 files changed, 607 insertions(+), 29 deletions(-)

diff --git a/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-dev-readers.md b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-dev-readers.md
@@ raw 41-41 sha256=ed2a0fad3fd71da4711b0eb9a059bc3882d20918b6cbe6dbfe2557c38891c003
@@ -0,0 +1,67 @@
@@ raw 109-109 sha256=8328e7a976f7345b6334c27150de896435f0046f8b56fad6933bf14e147aac4d
diff --git a/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-scratch-runs.md b/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t8-scratch-runs.md
@@ raw 114-114 sha256=9580b7afc36320e465f9f69ad3361dd4ff557d034ef9bb39bab76087d1ff936b
@@ -0,0 +1,68 @@
@@ raw 183-183 sha256=76941d4065cd4261119c694c7547e511772d9c7a21b75f11bf8cea7f0a8a4c1e
diff --git a/src/superclaude/cli/asks/decide_commands.py b/src/superclaude/cli/asks/decide_commands.py
@@ raw 187-187 sha256=af164b2bef0a4f4f2fc9ef9b8e982ba17a1dae665dd0c1978b10de12dc683438
@@ -26,6 +26,7 @@ from typing import Any
@@ raw 195-195 sha256=b83e523d8a4d20477aa812860e6bcc01d868c4dd10e78f8c98dbd1ddc77e698f
@@ -430,6 +431,7 @@ def build_command(ask_id: str, out_root: Path | None, depth: str | None) -> None
@@ raw 203-203 sha256=67fa3f384f519e58ee37d6d16b7926bce83d81fcd026c107c75681fff158b9b2
@@ -1224,6 +1226,7 @@ def _append_result(worktree: Path, login: str, line: dict) -> tuple[Path, bool]:
@@ raw 211-211 sha256=3a2fa6e38faa0c3fd9408ae0b4fc1adf0fc5291a0325e5b8f96ba41788889ad5
diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
@@ raw 215-215 sha256=fff81606a5713c8eea613f5b7f08077879e4e7bef1c673e2633a36ede94f406d
@@ -27,6 +27,7 @@ from datetime import datetime, timedelta, timezone
@@ raw 223-223 sha256=90ff1ce40be2775f11a354deeee7b47ac01ee76180a2dc27f4e1f21e2f236a0b
@@ -1089,6 +1090,7 @@ def _save_evidence(
@@ raw 231-231 sha256=01c2e271db217079f8371ff08b6e11159f6bdebde0b7e7e18ed1badfd2b190fd
diff --git a/src/superclaude/cli/contract.py b/src/superclaude/cli/contract.py
@@ raw 235-235 sha256=3eaf2b1d6d936bd3a54dca8e5eb37feb44bd9e8572967596904bb3f7f0f4a653
@@ -22,6 +22,7 @@ from pathlib import Path
@@ raw 243-243 sha256=9cb3b322cdb66cd78fac280cc1386fc5162ddfb9e1da7912cc45fc471f5639ee
@@ -248,6 +249,7 @@ def keep(
@@ raw 251-251 sha256=776ca7b1cd21677a8ba025cb230bd95167c7bf0ace7ce233995a95a262e4a778
diff --git a/src/superclaude/cli/dev_submodule.py b/src/superclaude/cli/dev_submodule.py
@@ raw 256-256 sha256=5c409d2c9105a3391a0e4a3fc95b697ab4d5f75276864861e99ba5a617aca609
@@ -0,0 +1,39 @@
@@ raw 296-296 sha256=3324b7f0f46b4e0e86699e5d322ebbef3e977523527eee46af2369167095c80f
diff --git a/src/superclaude/cli/estimate/collect.py b/src/superclaude/cli/estimate/collect.py
@@ raw 300-300 sha256=7280d4bc40fc9c81e22282080fcad26dca5392a3601616beef0c4f85b933b21c
@@ -28,6 +28,7 @@ import time
@@ raw 308-308 sha256=7cae90a1d0fc7a2dbb6512f28fb5cbe2a3944d0db0a0f67e2879ce2157667be8
@@ -360,6 +361,7 @@ def _collect_one(source_file, dest, name, origin, number, gh, clock, closed_cach
@@ raw 316-316 sha256=f4ef7a6e4f3eac6b8da90095421d6df395ec3eb468b22c20bee8a3ed394d12b9
diff --git a/src/superclaude/cli/estimate/visibility.py b/src/superclaude/cli/estimate/visibility.py
@@ raw 320-320 sha256=7e9421029acdbd979cac04a151a4e70db9d57ffc2d260dbcd69eba98bc226684
@@ -22,6 +22,8 @@ import shutil
@@ raw 329-329 sha256=f32352c2b47f6f3920ae61fe30204aefee31d5763581b84dfa905180c26efe2c
@@ -91,6 +93,7 @@ def check_write(visibility, path, root=ROOT):
@@ raw 337-337 sha256=704cc145ab36d6ab50bfe55476d7d80221cedfab17d47ebc6c2b53f667f6f919
@@ -108,6 +111,7 @@ def write_aggregate_counts(owner_repo, counts, root=ROOT):
@@ raw 345-345 sha256=c60e4e143b93220d263d2e4e2d97b1827efa8ce6678c28c68d9e29767c896322
diff --git a/src/superclaude/cli/eval/artifact_layout.py b/src/superclaude/cli/eval/artifact_layout.py
@@ raw 349-349 sha256=8812b8320c8cbeae747745deccf84572c269cf30a2e3b31e12e18ed40ede7ffb
@@ -52,6 +52,8 @@ from dataclasses import dataclass
@@ raw 358-358 sha256=5a8aeba64bb876253ab62757c41ea576de4987c5e37449254b0429b0e75e37c4
@@ -274,6 +276,7 @@ def allocate_per_eval_paths(
@@ raw 366-366 sha256=028dddff4c5d72085848fbe46b5b1963d0df9bf942e8df2ecd029ed087b4d449
diff --git a/src/superclaude/cli/evidence/cli.py b/src/superclaude/cli/evidence/cli.py
@@ raw 370-370 sha256=540ab5a780f04a55c3f446c6d70dd69ddb249657c7d23a687d8ec4c7cbca6a09
@@ -533,8 +533,11 @@ def _check_files(
@@ raw 383-383 sha256=90f39dff27b70a21050a35315dd9e765dbbc591c50d25cc318f2e379d1a47fcc
diff --git a/src/superclaude/cli/evidence/spool.py b/src/superclaude/cli/evidence/spool.py
@@ raw 387-387 sha256=86d7785860080a3ad543bd83dc3203d37810b9206e2a365917072ab05d020a73
@@ -31,6 +31,7 @@ from dataclasses import asdict, dataclass, replace
@@ raw 395-395 sha256=c0b01f14e99208bfab4a83714865ea7987729e5fe670faf09a0b385272545b12
@@ -148,6 +149,9 @@ class Capture:
@@ raw 405-405 sha256=1e74b8c640d430a3e47af35634603de9f5934e9d0291354bee1e4e619e009d37
@@ -277,8 +281,12 @@ class Capture:
@@ raw 419-419 sha256=0464694e8f761683ac46c6f704e6a9f621ec8acb51565e616784599d00c801bc
diff --git a/src/superclaude/cli/init_lite.py b/src/superclaude/cli/init_lite.py
@@ raw 423-423 sha256=1bf64df6f2cb89f7f2a20147682451de6b411629489b4b7a18334c85522d592d
@@ -19,6 +19,8 @@ from typing import List, NamedTuple
@@ raw 432-432 sha256=4e22c9cadd6fbf72f9f0406097b03ce35ed4291493dec232b4a2a481b8362ae9
@@ -227,6 +229,7 @@ def _atomic_write(target: Path, content: str) -> None:
@@ raw 440-440 sha256=40e267a03a8147f5e13ec12485baf9c4c772e0b29933f8a4e630d253a6cfb580
diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ raw 444-444 sha256=d16932b695b8d29dbed5036b568f2960128b164cbcd355bdbb677d233dc7236b
@@ -33,6 +33,7 @@ from datetime import datetime, timedelta, timezone
@@ raw 452-452 sha256=384ccb37c41322d167260da12b95e74747d378b3c47d6caf76f18d5049bff300
@@ -98,6 +99,7 @@ def init_dir(directory: str | Path) -> None:
@@ raw 460-460 sha256=7d8b77ef5f0d3e00b025d8f8ae3c0c806bccf3bc9d5eb9759565320344a27161
diff --git a/src/superclaude/cli/reflect/commands.py b/src/superclaude/cli/reflect/commands.py
@@ raw 464-464 sha256=af3f720d5867bf7ac5c8565c145dd577a029c5e1ea5afa4009f66ca264fc3eed
@@ -23,6 +23,8 @@ from pathlib import Path
@@ raw 473-473 sha256=cd82c3cf45c79860e146eb494ca5a1379a39fbe380f03c2fbeac7beae1a6f209
@@ -410,6 +412,7 @@ def run(
@@ raw 481-481 sha256=bf9ed9ae274908e953b9f1777ea825dc2e0c91126d3a0977ad09a1ee63c749d8
@@ -530,6 +533,7 @@ def _session_name(output_dir: Path) -> str:
@@ raw 489-489 sha256=251aeca856a30d22f716dfca09a5062475e1478d08a2dda9bc20d778023e3803
diff --git a/src/superclaude/cli/reflect/config.py b/src/superclaude/cli/reflect/config.py
@@ raw 493-493 sha256=423e97d3fec52002a7ffaa2c701a10893853b5d86a60fb9761bf3b83986fade9
@@ -22,6 +22,7 @@ import tempfile
@@ raw 501-501 sha256=73d30597c249407c2ada2ce045cf7e44cb7f2be6c1afb8c0372ba7a77998f530
@@ -276,6 +277,7 @@ def create_review_snapshot(config) -> tuple[Path | None, str | None]:
@@ raw 509-509 sha256=52c929aba3e72fc6c3d86ad593db1ece361852fe9979bdcaaa00e8ed05a9366d
diff --git a/src/superclaude/cli/review/decide/invoke/shadow.py b/src/superclaude/cli/review/decide/invoke/shadow.py
@@ raw 513-513 sha256=4a6172d58517eb0771ca9768ce697a847a8d64957b65439e31f44e518a1011e2
@@ -1,7 +1,7 @@
@@ raw 523-523 sha256=af8ea3232eb00d2b5e847e23d720a38c3b347e84228212088783e8a2cfa324fe
@@ -59,7 +59,8 @@ def _git(*args: str) -> str:
@@ raw 533-533 sha256=7739381518065ca52946ce2b5d82c99e1d65bc4dc67404a15974241620393432
@@ -91,21 +92,33 @@ def read(ref: str, since: str | None = None) -> tuple[list[dict], int]:
@@ raw 573-573 sha256=c6d987b3f831eff6dde66577a4c3414deb157c9867a9fc65d8299c2b40a17716
diff --git a/src/superclaude/cli/review/grader_eval/runner.py b/src/superclaude/cli/review/grader_eval/runner.py
@@ raw 577-577 sha256=2b91eb70218397759640bf7668aeb172104b1461090f599beb7271c212618e14
@@ -21,6 +21,7 @@ from collections.abc import Callable, Mapping, Sequence
@@ raw 585-585 sha256=a9ffcc392395a4e3757692fb99aedb0e272bf5f862c1124b94f2e1c9ea37f323
@@ -314,6 +315,7 @@ def terminal_row(
@@ raw 593-593 sha256=85feef6698c2ff34e8ff4eed34542dc42e6e7f7aa9a49fdbf217e819251e2cb0
diff --git a/src/superclaude/cli/review/handoff_cmd.py b/src/superclaude/cli/review/handoff_cmd.py
@@ raw 597-597 sha256=5ae677e474b64ffaaa34302fdcfa78c899e3fdd7f598d9e4a42a5dc8980fe36e
@@ -35,6 +35,7 @@ from typing import Any, NoReturn
@@ raw 605-605 sha256=0442d1c0ec64b65d4467a164b87600c01e90fdc5bc09f2e5443f268f0d41cac8
@@ -230,6 +231,7 @@ def _make_dirs(path: Path, created: list[Path]) -> None:
@@ raw 613-613 sha256=56e17e3104f362a99f7f6cb07da1b4f4077f609af25e2344fe8d9d80f72a4d81
@@ -439,6 +441,7 @@ def prepare(seam: HandoffSeam, log: str, output: str | None, run_root: str | Non
@@ raw 621-621 sha256=452c31654bbf9bbbbac0ba851ea2e9a62febee407e6636ecf22805529e04c654
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
@@ raw 625-625 sha256=f9a67d72ad43a9c8a8cc0109a5d7a0beb92afa72822651741ed6d1091fa0c962
@@ -45,6 +45,7 @@ from typing import TYPE_CHECKING, Any, Callable, Mapping, Optional
@@ raw 633-633 sha256=588ef652469670ec34696d7245b4648e60c46e0f6787e6794d4aa86f1ba89c1c
@@ -1528,6 +1529,7 @@ def _launch_detached_run(
@@ raw 641-641 sha256=5fae753a75794482689843ae2e1874163aeca5b33088f357d47b5ae3c56d260d
@@ -4530,6 +4532,7 @@ def kill_cmd(job_id: str, output_dir: Optional[Path]) -> None:
@@ raw 649-649 sha256=21af1c0cefd9ad11715b81d2cb3d55db8fb23ae560ef7fabf407dfdea66ca16a
diff --git a/src/superclaude/cli/swarm/state.py b/src/superclaude/cli/swarm/state.py
@@ raw 653-653 sha256=b7576e8021268275ad71eb7f6b41eddb3e9984a94c6a929bc906e355fb68262b
@@ -45,6 +45,7 @@ from datetime import datetime, timezone
@@ raw 661-661 sha256=e9312e62fed172aaa4c8e9e9f73eebda91dddef505b890b21765d726ffa53cc2
@@ -164,6 +165,7 @@ def write_state(
@@ raw 669-669 sha256=813196f18106a385aff094f97a9f7795548947a446c154a5baaf51aae92c2508
diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
@@ raw 673-673 sha256=71b30eafa68fe9cc9d2189856068f5a4a7066b0f13105c7f0e871e207deb848a
@@ -28,6 +28,8 @@ from pathlib import Path
@@ raw 682-682 sha256=a9ced21a5965359abffa785de8ab4e4a01b38732141b8cc4a1ef2d8306aebb4a
@@ -139,6 +141,9 @@ def _within(path: Path, folder: Path) -> bool:
@@ raw 692-692 sha256=6d5207182c20f9935fae178c6412031207e193db15d7b2d706da8b03f9a78dd7
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ raw 696-696 sha256=3bb27ca75aaf4ef835519e01dc152213868124374b80225206cb41d4b10f7a82
@@ -437,10 +437,16 @@ def lookup(
@@ raw 716-716 sha256=7337e9d041aa5814f870c614a86204875cb7fa18041647998d341b8354c07978
@@ -648,6 +654,17 @@ def finish(
@@ raw 734-734 sha256=dacb8a1a5da610bdc51a4edd49bad2e4da7d8b7695f242f5a31a62cc82af2d09
diff --git a/tests/audit/test_invariant_preservation_NFR_6_through_10.py b/tests/audit/test_invariant_preservation_NFR_6_through_10.py
@@ raw 738-738 sha256=d42d9c5620a92c8a283b11bd12158aff64684c3b0a3995b865aa500706f44fba
@@ -100,6 +100,7 @@ from tests.audit.test_nfr_conv_9_zero_trust import (
@@ raw 746-746 sha256=e0da0fe81da4a92ef70be42175c9af5a9cce9d36232d68e1bdeb363f9c75cbbe
@@ -162,6 +163,7 @@ class TestCompositeFixtureWiring:
@@ raw 754-754 sha256=59862097c91d91295bead3446bcea15ef973efed8df886d562ad31a186b199ec
@@ -291,6 +293,7 @@ class TestInvariant3_PersistentArtifact:
@@ raw 762-762 sha256=f63b855633bb347e4b0b3900711e8e9cd4f1490a5d9e9ee808247adb727bc1f6
@@ -303,6 +306,7 @@ class TestInvariant3_PersistentArtifact:
@@ raw 770-770 sha256=114194bcc5997436ea0b17c7948f6db6f2756f59b711aea2b25018c2b71b2959
@@ -406,6 +410,7 @@ class TestCompositeAggregateVerdict:
@@ raw 778-778 sha256=a1467014f00f876119765efb2c890d3333c22ae063b25e263bd8b5b40a0fb5f1
diff --git a/tests/cli/reflect/test_reviewer_finding_parity.py b/tests/cli/reflect/test_reviewer_finding_parity.py
@@ raw 782-782 sha256=2484cdcb5261ded31b88c7779d832eb0ea716ec74101018799254fcf85afd7d6
@@ -22,6 +22,8 @@ from pathlib import Path
@@ raw 791-791 sha256=f77e56e9173a3448133d4cf6f84db9686a1f9540f182a93f76258da28fa78fff
@@ -42,6 +44,7 @@ def _diff(case_dir: Path) -> str:
@@ raw 799-799 sha256=aa6e40ad37fc6108f54502eba1a6486ad1c309e8cc984e41c3b25c3feec8f90a
diff --git a/tests/complexity_facts/test_rescore_scripts.py b/tests/complexity_facts/test_rescore_scripts.py
@@ raw 803-803 sha256=dc0b06bda12467a4a01145bf5ab2a23108bb6d1e60fc89cb1b489bf1235d2ce3
@@ -18,8 +18,11 @@ from pathlib import Path
@@ raw 815-815 sha256=5ac5e47c2a51ba004a93e690b7e2a5278bfbe326f862b2c5575de54d85ca7bd8
diff --git a/tests/conftest.py b/tests/conftest.py
@@ raw 819-819 sha256=7ddd907e8502a3690e70daea1cf4579acec8dc867631844cf52caab53b03d9ff
@@ -22,6 +22,109 @@ collect_ignore = [
@@ raw 929-929 sha256=1b73b679c6a7088020151d2f85e02ceb0b43212a2db8ea72bd449f359eedb574
diff --git a/tests/dev_archive/test_ignore_rules.py b/tests/dev_archive/test_ignore_rules.py
@@ raw 933-933 sha256=6dec671d33e02f8cf6b23699c3ecf62ff1fe15372cfcf6d686c2788d8454a8ac
@@ -17,6 +17,7 @@ from pathlib import Path
@@ raw 941-941 sha256=5d03c2e2c9a634d6329e20af768e762d9d1e1cf0969180506efeda60b60d3074
@@ -58,8 +59,8 @@ def test_an_archive_is_not_ignored_and_any_other_zip_is(repo):
@@ raw 951-951 sha256=fa99c4d31f4894a212862e4e45e998aeb5cc85d705d5710a5cd018d01a008524
diff --git a/tests/observe/test_commands.py b/tests/observe/test_commands.py
@@ raw 955-955 sha256=585a7bab63090ba8c860bafb17af020e782bedf47394d2922f2abce1aab8f4b6
@@ -32,6 +32,7 @@ from superclaude.cli.observe.commands import (
@@ raw 963-963 sha256=73e0b763ada4492a10fc2426dda05e8449e84d50f35432913f312b7889f6b1b9
@@ -759,6 +760,8 @@ def test_the_guard_is_true_only_with_a_cited_owner_record_that_exists():
@@ raw 972-972 sha256=49ac399359e2509dbb17f971d9f7b32509ecdeb28cd1c7254c4114af806528da
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
@@ raw 976-976 sha256=994dd45ba112f6c4dfe2b1174571d848495070326d125ace6384d2fcbba5212a
@@ -21,6 +21,7 @@ from pathlib import Path
@@ raw 984-984 sha256=36e4e5ddadba270380f4380c1b7475acf70fa799f3c07417cff3b69e550df7f2
@@ -631,6 +632,7 @@ def test_retired_identities_have_no_shipped_command():
@@ raw 992-992 sha256=35caf05519821f33b0669ab4d7e8bc446a45d66873eac6ed64e21445b48c119e
@@ -682,6 +684,7 @@ def test_command_dispositions_trace_appendix_c_and_inventory():
@@ raw 1000-1000 sha256=ead740c1d932c73071260d8307cd2d81c527aacb05cbbb8276a61086df2ebb43
diff --git a/tests/skills/test_review_severity_rule.py b/tests/skills/test_review_severity_rule.py
@@ raw 1004-1004 sha256=323c9cfd386a8d07e839e3d9f95f5440a7b25288bd8bb1b2fe05b9338a63532b
@@ -21,6 +21,8 @@ from pathlib import Path
@@ raw 1013-1013 sha256=24c29bae923a610a4aa3674cb4652b33d6ad37194453d6ccb88abeea999dbed6
@@ -533,18 +535,25 @@ _RETIRED_TEMPLATE_HISTORY = {
@@ raw 1051-1051 sha256=6192bffacb324f224f88e6426fafd44cecbfcc7318de374be90e39450a196b2e
@@ -573,7 +582,10 @@ def test_retired_template_names_only_in_history():
@@ raw 1062-1062 sha256=11a97c7c9a1441fcc64da44370f7b0371bdfd66f0ca85c6e96f853e2a7af7c83
diff --git a/tests/test_precommit_evidence_exclusions.py b/tests/test_precommit_evidence_exclusions.py
@@ raw 1066-1066 sha256=22b8c7b44fd55f48bb82410da7d4ad80b7c27a5a92b4319d2dfc1c929813760b
@@ -8,6 +8,8 @@ from pathlib import Path
@@ raw 1075-1075 sha256=dddbb2d1236f80fcb685528cd4b814e6826e9433ced57c26c233f461f4787ee3
@@ -59,6 +61,7 @@ def excluded(hook, path):
@@ raw 1083-1083 sha256=7884a47786735eff6472a90c8756d60a2052823d630b7323aef2bdbc5789d48a
diff --git a/tests/unit/test_dev_submodule_readers.py b/tests/unit/test_dev_submodule_readers.py
@@ raw 1088-1088 sha256=81d96c0042c96c0b34e9844423cd760f17fe73e718530577173f54cce7f6e4ba
@@ -0,0 +1,183 @@
@@ raw 1272-1272 sha256=8be364ab3895b3f9da531a1d7099a9ee3e832bb3757e96d1b0aafebee7963594
diff --git a/tests/unit/test_shadow_results_rules.py b/tests/unit/test_shadow_results_rules.py
@@ raw 1276-1276 sha256=72e45cbf79545a6e1f9414534b254e9f0e6b0575682513b08a8ab7c253db2ccd
@@ -5,13 +5,15 @@ from __future__ import annotations
@@ cut 1155 lines; see raw
