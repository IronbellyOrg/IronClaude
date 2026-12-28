argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1442 diff --no-renames --patch-with-stat f9ae9e196adfee6b0f452b7f5476837ecc2798c3 c39e237966ee99179c57266e845ecb93c1105398 -- ':(literal)scripts/dev_submodule_probe.py' ':(literal)scripts/worktree_cleanup.py' ':(literal)scripts/worktree_cleanup_PROVENANCE.md' ':(literal)tests/unit/test_dev_submodule_probe.py' ':(literal)tests/worktree_cleanup/conftest.py' ':(literal)tests/worktree_cleanup/test_archive.py' ':(literal)tests/worktree_cleanup/test_removal.py' ':(literal)tests/worktree_cleanup/test_rules.py' ':(literal)tests/worktree_cleanup/test_runner.py' ':(literal)tests/worktree_cleanup/test_shadow_rule.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=81 of=1567 truncated=yes
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-3-20261227T214950Z-7b77827e.log sha256=7b77827e1906cd3e7592b8d887179938f438dfba1c3feeab28ce1c0209614c74 bytes=69812 lines=1567 redactions=0
@@ raw 1-13 sha256=54d7cae684909734b5e3f60a691a1a48c62bbe52cef33efaa3d1f4a9d7b2f684
 scripts/dev_submodule_probe.py             |  50 +++
 scripts/worktree_cleanup.py                | 587 +++++++++++++++++++++++++++--
 scripts/worktree_cleanup_PROVENANCE.md     |   2 +-
 tests/unit/test_dev_submodule_probe.py     |   2 +-
 tests/worktree_cleanup/conftest.py         |  43 +++
 tests/worktree_cleanup/test_archive.py     | 128 +++++++
 tests/worktree_cleanup/test_removal.py     |  94 +++++
 tests/worktree_cleanup/test_rules.py       | 111 ++++++
 tests/worktree_cleanup/test_runner.py      |  22 ++
 tests/worktree_cleanup/test_shadow_rule.py |  35 ++
 10 files changed, 1032 insertions(+), 42 deletions(-)

diff --git a/scripts/dev_submodule_probe.py b/scripts/dev_submodule_probe.py
@@ raw 17-17 sha256=35deb7229813998afb622a6f8061820272e8e73701cca1cdfb7300b91474530c
@@ -412,6 +412,50 @@ def deinit_reaches_other_worktrees(lab: Lab) -> None:
@@ raw 68-68 sha256=e972be50d563e82abd2d6f84bb43443e68b194f00b8769c8c15fd11e4f24a351
@@ -464,6 +508,12 @@ CASES = (
@@ raw 81-81 sha256=388d31f269e0ad4b4114f7107352d232e9bd7a0cc0c0f28265fccdfce85fd31c
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
@@ raw 85-85 sha256=6afaeb71a1f2a42a29d1454efe6d22005d9c73203deaac8fe2057c96797a7d93
@@ -43,6 +43,7 @@ from __future__ import annotations
@@ raw 93-93 sha256=98a8398edf2435c8653d94fbeab5391519e5acfd78a1597d309054e657a3019c
@@ -402,6 +403,11 @@ _WORKTREE_READ_TAILS: frozenset[tuple[str, tuple[str, ...]]] = frozenset(
@@ raw 105-105 sha256=19e45f917f9087ccab9140b8ff395052fdeb80c4f03fe691b03214d73c9d104d
@@ -451,6 +457,27 @@ _SHADOW_LOG_HEAD = (
@@ raw 133-133 sha256=df1bfeeb6efcccff3130a4bf9b65429ee548fe1164a761dc562fe8a49f6a69ae
@@ -484,6 +511,12 @@ class Runner:
@@ raw 146-146 sha256=20192280d8c28d2f648e58f5ed525b11f2e0fd4d55cb088ca6d638bae38be703
@@ -507,6 +540,16 @@ class Runner:
@@ raw 163-163 sha256=b0b81d459a87337fa48d42aec18363f002b3a6ebb93633beeba3d4cbd63ea323
@@ -581,6 +624,9 @@ class Runner:
@@ raw 173-173 sha256=5e76d69b629ab6feb1613d08ba3ee7786ffbd4d66e4ea6a28004a19382551350
@@ -609,11 +655,23 @@ class Runner:
@@ raw 198-198 sha256=dd7d7f07cfe7ef71db373e6f167f4db40666d6abc08a0a0f8abe36e14e5f2a0b
@@ -621,7 +679,7 @@ class Runner:
@@ raw 207-207 sha256=127f7bcb05c8f0a7270fc824d09990b3f9812da974181010aa37d8cde54e3419
@@ -652,6 +710,37 @@ class Runner:
@@ raw 245-245 sha256=76e7a6d3c41422978dd7dea2a19d91f3630b9b605ba4ee4acca9371ea654461b
@@ -717,6 +806,8 @@ class Runner:
@@ raw 254-254 sha256=6bd043e2e31a6e818b39ff57c2c24b98af7abbee6f319e06018fa63de454ca67
@@ -993,6 +1084,8 @@ class Runner:
@@ raw 263-263 sha256=c4a1a6a6fa0703595d8ef7621fdbfb0ef2131c4e0e38441bdf1fe89bfbbcf472
@@ -1628,6 +1721,205 @@ def accept_generated_claude_state(
@@ raw 469-469 sha256=d1d8eb9a800236782bf5954f78a84d8894c976cf9eedd3026ee21c17a61eb57a
@@ -1650,6 +1942,7 @@ class WorktreeFacts:
@@ raw 477-477 sha256=b90573bd80a8a5af17d2f004214aa23e67342b50d455c7a78d179f1699ce3a0d
@@ -1777,6 +2070,7 @@ def gather_facts(
@@ raw 485-485 sha256=2c733a4f2b5e09e6db96ac43e30c77a24289c2fa0d83821eb7e8e4906972e770
@@ -2373,6 +2667,8 @@ LOCAL_UNREAD = "local commit count unread"
@@ raw 494-494 sha256=fae8143176a9a6beff290a3457b190d9a97f97a58229bbc9009e7341a58cfedc
@@ -2404,6 +2700,10 @@ def _has_dev_files(state: LocalState | None) -> bool:
@@ raw 505-505 sha256=0c13e739c67c477832c85245222c60ac162a8f2d0a15c55408a3febe368169a6
@@ -2527,6 +2827,8 @@ def _rule5(i: RuleInputs) -> str | None:
@@ raw 514-514 sha256=9123c7c7ebf38aefc0f371b7110560f7242582ac2c1e56263a7c99d67346800a
@@ -2540,11 +2842,15 @@ def _rule5(i: RuleInputs) -> str | None:
@@ raw 533-533 sha256=f2b5395d84d8a7efb3cf1e3e06adb5dc92fdac4cd4e75bb32882f3840b5ede1d
@@ -2560,7 +2866,9 @@ def _rule6(i: RuleInputs) -> tuple[str | None, str]:
@@ raw 544-544 sha256=c1b1248bbc4fc0316f14b804fce364e533f825c91947245a64c91eb7c741e0ca
@@ -2617,35 +2925,52 @@ def _development_branch(worktree: str) -> str | None:
@@ raw 607-607 sha256=9bebbe6415d4f213806fe2205e203d7cbb33499b91187df19e6d769174450cb4
@@ -2657,15 +2982,16 @@ def read_shadow_state(runner: Runner, worktree: str) -> str:
@@ raw 627-627 sha256=1cadb3916aa78f0b911209d6a70371bde58519ff8d248d2c6c381fb51ffddb63
@@ -3039,7 +3365,9 @@ def _raise(exc: OSError) -> None:
@@ raw 638-638 sha256=f759b08517d6b56d4fc25323d64570745a0d5f2c15e287b8d9a5d9f7ed821dd1
@@ -3059,7 +3387,7 @@ def expand_nested(worktree: str, rels: Sequence[str]) -> tuple[list[str], list[s
@@ raw 647-647 sha256=03ed75611ded4266ce3bb21a6fd5bf3735aab93353572abdf85f0e2b3c4d6429
@@ -3756,6 +4084,8 @@ TRACKED_PATCH_NAME = "tracked-changes.patch"
@@ raw 656-656 sha256=870ec9e4ed633abe98499f58473150e150bf1183cecda9cfde53e4189b40263a
@@ -3792,11 +4122,17 @@ class _Refuse(Exception):
@@ raw 676-676 sha256=93f43b5aeee242f0ef79684f3a22db4031d9f7456c34e690d3c69782f60619f0
@@ -3811,12 +4147,13 @@ def _read_tracked(
@@ raw 692-692 sha256=9a3bf5d70a84a0b6eb906076271532cd99697da0393f7371bd4eec77e10c620b
@@ -3867,7 +4204,9 @@ def _added_text(patch: bytes) -> bytes:
@@ raw 703-703 sha256=1f2f084408c63d710d95cc7c26e038f1d0dc1bcbf3396261884cf27261c0b12a
@@ -3879,6 +4218,7 @@ def _object_hit(runner: Runner, worktree: str, ids: Sequence[str]) -> str | None
@@ raw 711-711 sha256=b33ba0e1ac715458597dc48ff45bb8fa3a8ffa19e23d50bf7144ebd67424a724
@@ -4022,9 +4362,10 @@ def _scan_tracked(
@@ raw 724-724 sha256=468f83f9cfecf6b2b8b88d836af5ad4d986de82c66b303137d75894636b3d412
@@ -4155,6 +4496,56 @@ def _bundle_local_commits(
@@ raw 781-781 sha256=39478efe1335398b91c954b257d27f4653a8dc2576afe544699caf31b61ddf7d
@@ -4516,7 +4907,7 @@ def _manifest(
@@ raw 790-790 sha256=7771ab0b11de04511bebc1a581568f76609e754f0b257148eb98cb1fa02f6915
@@ -4545,6 +4936,8 @@ def _manifest(
@@ raw 799-799 sha256=3d6ec8d4b80ccf5af6a0c805455fa086e7795f8115fb2fe6670a482fe9a4758c
@@ -4596,6 +4989,8 @@ def archive_worktree(
@@ raw 808-808 sha256=3f3c06b441dfc8d2935dd29df39db083257c6a738f864848b2abe141ce1a31d7
@@ -4662,7 +5057,8 @@ def archive_worktree(
@@ raw 818-818 sha256=ce6e0a67ce364b9de2784580b652d4ea2572d2281a3dbe52ce35ace98394bb1e
@@ -4728,7 +5124,7 @@ def archive_worktree(
@@ raw 827-827 sha256=5406292df33471e4271dc832492f9ccf7e684bfe19ab39061b9655ca3a1c59e2
@@ -4803,6 +5199,16 @@ def archive_worktree(
@@ raw 844-844 sha256=7f1d1f14e6d63e2a62d20b86f48eda3b5db3ead61f03367a943880fdfb688837
@@ -4869,6 +5275,17 @@ def archive_worktree(
@@ raw 862-862 sha256=1642e18a7da0fdc58c310fd34c696f350118ffe861b49409aaf021fd50dad13d
@@ -4959,6 +5376,14 @@ def archive_worktree(
@@ raw 877-877 sha256=4a3e82647e9bad1387ec5b5eaf762b98a1fcf748906d6e2b944d8a6555f14791
@@ -4966,7 +5391,7 @@ def archive_worktree(
@@ raw 886-886 sha256=6d6d282ef1220a538089cb155ea2aa2280ee99f151587a97d10d2f07529e263c
@@ -5227,9 +5652,14 @@ def remove_worktree(
@@ raw 904-904 sha256=94df556f2ba4a2ffeeb5d5291b98513509b430cbebd2257ee19a2eb474bc539e
@@ -5251,7 +5681,7 @@ def remove_worktree(
@@ raw 913-913 sha256=ed11293d16daae907538f28460cd286fc5f82f45dfcefdba6dfcdd910645a4b2
@@ -5262,6 +5692,17 @@ def remove_worktree(
@@ raw 931-931 sha256=d8dd65e76f2fe2286ef59487d387a3f2d7b4393b5ecd48d75a3d97965f2708b4
@@ -5336,6 +5777,7 @@ def remove_worktree(
@@ raw 939-939 sha256=e77775c1bd7af680681b4ecc2e65c93dbcbf156589287618eaa28ed19a4396b5
@@ -5466,9 +5908,13 @@ def remove_worktree(
@@ raw 953-953 sha256=0cbe67676a96ca8f97a3caec69a71fb893bdce5bcb0e2f0216d08f5eb7351ff2
@@ -5499,8 +5945,10 @@ def remove_worktree(
@@ raw 966-966 sha256=e418669154f378f32beb7b6b88c7998f17a96d1689ccbb51029f146da3619635
@@ -5518,6 +5966,24 @@ def remove_worktree(
@@ raw 991-991 sha256=8a109571dc91635e2d172440ce3b8f859fd6ddffbc80b2e0e2f6ca4e188a3393
@@ -5549,6 +6015,43 @@ def remove_worktree(
@@ raw 1035-1035 sha256=95ebd5a1492d56c685fc4e381c0ba4af099bce775e1e73c3614a5a052336cac3
@@ -5927,9 +6430,11 @@ def assess(
@@ raw 1049-1049 sha256=9b4238047befc56c88b7416c728566222267dc8fbfc89dbd69bfe46a4a9db244
@@ -6257,6 +6762,8 @@ def _run_verb(
@@ raw 1058-1058 sha256=7644e743cc8079315b11d71d396b8fc270755e2f7ea333065222e7ab60cc5747
diff --git a/scripts/worktree_cleanup_PROVENANCE.md b/scripts/worktree_cleanup_PROVENANCE.md
@@ raw 1062-1062 sha256=083b1b5d286f59ac6feb6c89763143ee40cc24d1b069491e0d3360aa37bf668d
@@ -52,7 +52,7 @@ Jay's other cleanup pieces (the dependency reaper, "delete branch on merge" as a
@@ raw 1071-1071 sha256=af4d5aada018457e439c6c0cdc79732edf487416fcbdef8fc566f6bc68580460
diff --git a/tests/unit/test_dev_submodule_probe.py b/tests/unit/test_dev_submodule_probe.py
@@ raw 1075-1075 sha256=0831e997377b0de47bb696f9aa2f968d59e7bd37ae8b23576d99a8c4002f9fa8
@@ -20,7 +20,7 @@ def test_every_case_prints_a_result_and_the_tmpdir_is_gone(tmp_path):
@@ raw 1084-1084 sha256=be1b1c39ba3dc59e723e164d90da868f962f6c9e422bca2e481ec4f86c339c6b
diff --git a/tests/worktree_cleanup/conftest.py b/tests/worktree_cleanup/conftest.py
@@ raw 1088-1088 sha256=5f00ff93c782d103d5ed4c557123eb54f49c821a2a74254d58317705cbfc24a6
@@ -278,3 +278,46 @@ def make_fake_proc(root: Path, entries: dict) -> Path:
@@ raw 1135-1135 sha256=389ca69fb296683cb9f6f7d3d29f9f0da52e127b1b1ad57992d2a624036e5811
diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
@@ raw 1139-1139 sha256=96912aec67351a7fedf29be64b9c048946295d6690cf53844bb5c56b8a74d588
@@ -3166,3 +3166,131 @@ def test_a_secret_in_the_tracked_edits_stops_a_reason_save_before_the_clone_is_t
@@ raw 1271-1271 sha256=a8f5b04e3ad1801f20eb0ea93a8022f30861ecd0e0f32e9bef09b174e7ada22a
diff --git a/tests/worktree_cleanup/test_removal.py b/tests/worktree_cleanup/test_removal.py
@@ raw 1275-1275 sha256=16a299c82274e432f26aa122de8226f05bdf8ebdf40cce635cebf1b092c7f769
@@ -1080,3 +1080,97 @@ def test_a_path_changed_while_the_terminals_closed_is_a_change(wc, setup_orca):
@@ raw 1373-1373 sha256=70afdd96ab7136d297f3fc708580d18a8d0c0e29cc518b573d544572d982f81d
diff --git a/tests/worktree_cleanup/test_rules.py b/tests/worktree_cleanup/test_rules.py
@@ raw 1377-1377 sha256=9374269d903548d49a72b6128093c12d43b78b237f96a1c06e98d804448fd93d
@@ -1175,3 +1175,114 @@ def test_a_reason_makes_the_save_needed_even_with_no_dev_file(wc, good):
@@ raw 1492-1492 sha256=4375ab4ce45930e169f6fc4430c36179e2a0ab8879a4224ae4d3d10d1fb2589e
diff --git a/tests/worktree_cleanup/test_runner.py b/tests/worktree_cleanup/test_runner.py
@@ raw 1496-1496 sha256=7c41bd0192db32bd5617e95b98c8a710356357b86df93e46a911634f839f962f
@@ -1244,6 +1244,28 @@ def test_no_call_that_deletes_a_file_and_no_rm_command():
@@ raw 1525-1525 sha256=97f0bf1ed2d8ac12be8aa8dba68b0ca9fa9829d30b51e25dff899da376197c5b
diff --git a/tests/worktree_cleanup/test_shadow_rule.py b/tests/worktree_cleanup/test_shadow_rule.py
@@ raw 1529-1529 sha256=c3072aa8628f9fbdaee19c4ba7d4210e41f0629af10051c02624ff0da82cb72d
@@ -153,3 +153,38 @@ def test_a_results_folder_that_is_a_link_keeps_the_worktree(
@@ cut 1486 lines; see raw
