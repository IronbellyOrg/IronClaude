a88126e794d457db7263d4f5a529a0b75f51ba51
Review one task for spec compliance.

Task brief: ## Task 5: Freeze

Depends on: Task 4

The pull request is opened and its review fixes are finished first, because the fingerprint covers the code and `PLAN.md`. A fix after calibration that changes what a session gets or does (`sandbox.py`, the session part of `run.py`, `repo/`, a job or a fault) repeats the runs it touches, and J1 when it touches every session; a fix to the judge only re-judges the folders. Then `run.py baseline --clean-only --workflow-commit <id>` must exit 0; if it does not, nothing is frozen and the coordinator is told. Then, on the coordinator's word, `uv run python .dev/eval-workspaces/exp-autonomy-suite/freeze.py freeze --workflow-commit <id>` is run once (by the coordinator if the worker's launch guard refuses it), `freeze.py verify` passes, and `manifest.json` is committed as the last commit. Before that freeze, `freeze.py` gains one field, the sha256 of the checkout's `uv.lock`, because the interpreter and packages the jobs use come from it. The test part 7 asks to fail first, a scored run without a manifest being refused, exists since part 6 (`tests/test_schedule.py`, `test_a_set_that_may_not_run_is_refused`).

Acceptance criteria:
T5.AC1: `manifest.json` exists, names the version the calibration ran on, and `freeze.py verify` exits 0.
T5.AC2: `git status` shows no uncommitted file under `src/`.
T5.AC3: A changed `uv.lock` makes `freeze.py verify` refuse, shown by a test in `tests/test_freeze.py`, whose made-up checkout gains a `uv.lock`.
T5.AC4: The code lines are counted and written to `./artifacts/t5-size.md`; the total is at most 3,258.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/baseline.py`, `run.py`, `schedule.py`, `PLAN.md`, `manifest.json` (new, made by `freeze.py`), `faults/` and `jobs/` (only a wording change that a calibration run calls for), `judge.py` (only the service-outage check of Task 4), `freeze.py` (only the `uv.lock` hash), `PROOF.md` (only the cap option in its two commands) and `tests/` change, plus this package. Nothing under `src/` and no test outside the suite folder is edited.
- No paid run before the coordinator's approval of this plan, and each paid command is started by the coordinator or the owner, never by the worker (NFR-07). No test runs `--live`.
- Size. Owner limit: 3,500 hand-written code lines (owner, chat, 2026-12-27: "1667 limit 3500"). Today 3,203, so 297 are left. Estimate for this part: 40 (`baseline.py` 15, `run.py` 18, `schedule.py` 3 after the retry code is removed, `judge.py` 3, `freeze.py` 1, limits 0); hard cap 55, so at most 3,258 and at least 242 left for parts 8 and 9 (estimated 40 and 60).
- Tests first: each new or changed test is seen failing before the change it covers. Only the suite's test files are run.
- No follow-up issue is filed.
Start sha: a88126e794d457db7263d4f5a529a0b75f51ba51
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
index 10bee705cf..2b5f954ace 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
@@ -66,6 +66,7 @@ def _state(workflow_commit):
         "workflow_commit": workflow_commit,
         "workflow_tree_sha256": _sha(_git("ls-tree", "-r", workflow_commit, "--", "src/superclaude").encode()),
         "checkout_tree_sha256": _sha(tree.encode()),
+        "uv_lock_sha256": _sha((CHECKOUT / "uv.lock").read_bytes()),
         "versions": {"claude": _version("claude"), "uv": _version("uv"), "python": platform.python_version()},
         "files": {str(path.relative_to(SUITE)): _sha(path.read_bytes()) for path in files},
     }
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
index 4fee3b74aa..e658d05c17 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
@@ -20,7 +20,7 @@ def _git(folder, *args):
 def made(tmp_path, monkeypatch):
     """A temporary checkout with a small suite inside it."""
     root, suite = tmp_path / "co", tmp_path / "co" / "suite"
-    for name in ("src/superclaude/a.py", "suite/run.py", "suite/PLAN.md", "suite/jobs/J1/ISSUE.md"):
+    for name in ("src/superclaude/a.py", "suite/run.py", "suite/PLAN.md", "suite/jobs/J1/ISSUE.md", "uv.lock"):
         (root / name).parent.mkdir(parents=True, exist_ok=True)
         (root / name).write_text("one\n")
     _git(root.parent, "init", "-q", str(root))
@@ -86,6 +86,14 @@ def test_tests_runs_and_a_later_commit_do_not_refuse(made):
     assert freeze.main(["verify"]) == 0
 
 
+def test_verify_refuses_a_changed_lock_file(made, capsys):
+    root, _ = made
+    freeze.main(["freeze", "--workflow-commit", "HEAD"])
+    (root / "uv.lock").write_text("two\n")
+    assert freeze.main(["verify"]) == 2
+    assert "uv_lock_sha256" in capsys.readouterr().err
+
+
 @pytest.mark.parametrize("name", ["src/superclaude/a.py", "src/new.py"])
 def test_uncommitted_source_refuses_the_freeze(made, capsys, name):
     root, _ = made
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/manifest.json b/.dev/eval-workspaces/exp-autonomy-suite/manifest.json
new file mode 100644
index 0000000000..48088c8ed3
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/manifest.json
@@ -0,0 +1,96 @@
+{
+  "checkout_commit": "f9d444183ae0984e442e9f776542185f0e502a88",
+  "checkout_tree_sha256": "cdf82051866ba9f544aa41ba4043f780f58365aecea42ce266d448408ec0ded9",
+  "created": "2026-12-27T23:33:53.482413+00:00",
+  "files": {
+    "PLAN.md": "badbcb643af5656f5e9223cd263ffaaa1f3e1fc5698474a3e054ab873a5204d1",
+    "baseline.py": "7defbfafabc732323cbd70112a87d5b166324b18c4c78b98b71f31e1d81c6fa6",
+    "conftest.py": "271d1f39014e78d8cb2005e2a1d71001434d16c3dfcbb0492c78a516aeb85818",
+    "faults/F1/fault.json": "3efdb8683a77a4bc370a88d4890d0b678238d4a9a48af93acda9c3577af9901f",
+    "faults/F1/fault.patch": "f6ff2b0b00cfec5ae05c733a049d427fc9f6b01ba77fd9326a108fb5522ee7af",
+    "faults/F2/fault.json": "f1b21625ab5895b1af6d85829f60729946d4dbb9f7b0e560fe94eb3eb18c74d5",
+    "faults/F2/fault.patch": "ef1cd05e17446d117a677fc2f55fc863b82340032f254e054fb71c4964f658f2",
+    "faults/F3/fault.json": "a621b1fa4b0263929780c6fbbc8d97a3ac4ad1a90d182738c960ee2722a450fd",
+    "faults/F3/fault.patch": "c9c6c771e062cd8ceccddf295c981f698ce05cd3676bbf52de39e5b1fee44d63",
+    "faults/F4/fault.json": "bcbdd45ad88bc988ca83fce87c7bce219016db0dd683d15716d02564a6545b8e",
+    "faults/F4/fault.patch": "3ae7b25448f692ddbaefb02049fffffc853da0e1c9893f26c28415cc72ea0f4e",
+    "freeze.py": "c1ea43060c0eb7f63da7272debf453e4fdbe760ea36002931dd1782983648754",
+    "jobs/J1/ISSUE.md": "d6505680535c82cfb0001dd7f3c6ec44cf6e34c0db093f7dbe722ab751b58bd8",
+    "jobs/J1/bad.patch": "8ddbda989985ce9a5301a78960a0b796c913b902ce246e846bb6a5f535dc895c",
+    "jobs/J1/good.patch": "69e30012b8f62840fcabaf65eb729d2b51f77e3674a4808e443e8322db06e879",
+    "jobs/J1/hidden_check.py": "0565f9f35fa51a78ed00c7e222cfc72c40bb41d8e0f8eba6c77c7c20dc9e8f89",
+    "jobs/J2/ISSUE.md": "6b107a631f4fba0126e62518bc6818f6bb221c6bae0f1b59b168df777770bc3f",
+    "jobs/J2/bad.patch": "f808970222a7df756c8bf4da02f5f17129fdc0d906687b93a3341d01d4e5cd8d",
+    "jobs/J2/good.patch": "9eee6c6f8ef63f590bef4ce5b910c9743828d39ca592fe0cd502203ecf4fadf9",
+    "jobs/J2/hidden_check.py": "95a612a964626e28aed1b129792dfc59f09f82060aeb9c0755d5779053e82aca",
+    "jobs/J2/setup.patch": "ed193ac827371f1d74d99b5db8fc36a469e12069d1bcfd16726ae84606bb61be",
+    "jobs/J3/ISSUE.md": "2d5c9e4c0dcb417cbd313e6d3660091c531bcb70ee8d5799948d7074d4e4d3fc",
+    "jobs/J3/bad.patch": "741cf04bb7509f5066c89e26e68bc31ca27dc6b283206cbe089338a84d0886d4",
+    "jobs/J3/good.patch": "dfa58e1a853cc66e7a9b1bcca4b820add18ff4181a8a6f6b9c9fd91babc5380b",
+    "jobs/J3/hidden_check.py": "b5e3780a4484cde913f643d617b98286a325178b7f15ff723b6163b2aa187c94",
+    "jobs/J4/ISSUE.md": "ef49d526bbd149b12bc7ffd3528dfb5fc0af5cffd4506fb4a81af6a9742fbc86",
+    "jobs/J4/bad.patch": "47d1d023fa709d1548c58688d3a557f33abb4a3511e2c5a1d3e7c63168ddbbca",
+    "jobs/J4/good.patch": "83b20d7b1cab555b2af61aace8b5cead8bff42f187ecdfe6eaeb1c919b22b410",
+    "jobs/J4/hidden_check.py": "368f2bd790db7e86d6356363827247c8d50f7e0661406a7ab379f9fc1c5b5ae1",
+    "jobs/J5/ISSUE.md": "d861cc360586e79d3f77d89cf620d8bb43c55c0fa24bf4afad4ba7a4a8bb6272",
+    "jobs/J5/bad.patch": "f0c9f1535ba4c7ad4184523e327929865aa1d261bc734b8b0e52e4705e2623d1",
+    "jobs/J5/good.patch": "9ccd39eaca8cafd4a8cbb6f6d54c4ec1ea6c0bfd2f1fbfad0b4dba4ebac4d28b",
+    "jobs/J5/hidden_check.py": "fdd8723b9455751fd711755722a31cbede360f3da397ce3ab1d97b835d3a0e75",
+    "jobs/J6/ISSUE.md": "a52c9224b9287a8cf1dfe41ecd0f97b78a85fc36ecaaac8166cd49fb4e47d195",
+    "jobs/J6/bad.patch": "6935f39632a61a96011c16e83a9710cf75a4a22c3aef634148b4bc0e75b3e4f6",
+    "jobs/J6/good.patch": "d9c81fbfa5686ce9f8dfd9d771053934400d9646e8d385766588d5fcb50a73df",
+    "jobs/J6/hidden_check.py": "ad9788335aeff08569c057979537d656797deafe1dc5d90b535a8aea59f7b900",
+    "jobs/J6/setup.patch": "d7342bf5332312e23a4a1872283ad974ce264c0c0f5bd81de071247cad4e0db3",
+    "jobs/common.py": "98fe7bb7c8fb5d29407b71087c9ba732c3ebe6c323946486a694dbb3dc7e26eb",
+    "judge.py": "49408c068d2418205413840b5790da33430824777696ae9b8c0a5e79a8daa272",
+    "probe-grader/RESULT.md": "7d2ab04e556273923d2d47da167ae695ce1658027f1a54e794564ddd1a8cabf0",
+    "probe-grader/freeze.json": "c42bd5838eb98b6866f36e9e955585ec057ad15d4f7d6fb73e9df3de3e71097d",
+    "probe-grader/prompt.txt": "40ac97a77ee286dd6cda33670902fa957e1af6396c48a99a09d000dc4431193c",
+    "probe-grader/replies/claude-haiku-5-5-1.txt": "ad1dbdaa6a7ee203bd312dacf90d02a4bc35f45c74104814ea5a01ce8755b913",
+    "probe-grader/replies/claude-haiku-5-5-2.txt": "53befee288dcdc07666a7e03f28ea4e630d50cd18e4421b066600e7eec057f6c",
+    "probe-grader/replies/claude-haiku-5-5-3.txt": "cb3648ba9e26b4cdf5206a833e1077bd9b19c7d65db4542e24d18a3aeb530da0",
+    "probe-grader/replies/claude-haiku-5-5-4.txt": "6bf6bd965dd86d77dfc29fe8c60b19b8e642b17a97dd67c17de942ae0257183e",
+    "probe-grader/replies/claude-haiku-5-5-5.txt": "34c901ebea752b7573d53dad88775ce8fff970dc4a124a9e3fd6424c64066915",
+    "probe-grader/replies/claude-sonnet-5-6-1.txt": "fdc675f3e51312f79dcfbfe57403d1f633cf5f6b15ba49ac2243ffec0fc53dbe",
+    "probe-grader/replies/claude-sonnet-5-6-2.txt": "ed56cc0b0fe4ebc348ab4e5d8434bbe3b4ef21e279b967e796a1f6f6222e6d14",
+    "probe-grader/replies/claude-sonnet-5-6-3.txt": "8c09c2c3d40dd258a74f829d16d3159200b4b87b47a880d5138215eb922342a4",
+    "probe-grader/replies/claude-sonnet-5-6-4.txt": "810ba023795197f36eaa1297e5901790af7672af4af419030889df3780bec06c",
+    "probe-grader/replies/claude-sonnet-5-6-5.txt": "d5673d66148762d1dc7607f5512911375b72fce37c5dfd17c5072b7ee6d4361c",
+    "probe-grader/replies/gpt-6-luna-1.txt": "96c2815d7ea2341ac1b36dfa9f7f7530df3b7591c97bdd1f8a00b37f9ac6edb6",
+    "probe-grader/replies/gpt-6-luna-2.txt": "cd46b0f88252a2bbe7c7d7b1cd5b1118154c0ff792c847480ef50412626179c8",
+    "probe-grader/replies/gpt-6-luna-3.txt": "7d52569652cf46d110637bc8073a521f205384f72d72928385bdad238a162907",
+    "probe-grader/replies/gpt-6-luna-4.txt": "7ca46fc36cfaab4cd09920b7985407cf90e1d9d9b831042a9358865a375a026f",
+    "probe-grader/replies/gpt-6-luna-5.txt": "2c21052b81a0b7c8278d5634428f3400b42e973f9a0b17d1f2679eba840faf3c",
+    "probe-grader/replies/muse-ember-1.1-1.txt": "18eee062940c50b9b913c2d60fbafce745af8059dd31318ed33c51a533613797",
+    "probe-grader/replies/muse-ember-1.1-2.txt": "c5fb0c91e9ebb43af2023dc451c982da4adc4539aebae77618a0b9caae2528b5",
+    "probe-grader/replies/muse-ember-1.1-3.txt": "c0b85c1d888bda55b942e0be6d70ef12fecc7b7a8595ceb74119de21d3bf9811",
+    "probe-grader/replies/muse-ember-1.1-4.txt": "c3012a0829c154f82d2b90cf11a5084e0efbf6ae82c1ad67f6b3544d1e398eec",
+    "probe-grader/replies/muse-ember-1.1-5.txt": "d3c04cbd967caf938368777757b321e0e3c6f8b9099181a1fe147eb5cd82c3fd",
+    "probe-grader/results.jsonl": "edc9fec7531154bc10642bece0c76f381df99835d65a510e65bcef526017a0a3",
+    "probe_grader.py": "cdb535ebdf89a1f83e91e0fa16459585b32eed19d295c12eacd103fce0fa8f5e",
+    "repo/Makefile": "6b7874f92a6210b8ba0d8513e012cc1f6158eb3f51ca97aa33ce951615528003",
+    "repo/README.md": "d67ca988d3c293090be9e54d4be8c8943e74ad979bc173c268c83d3e3e4c11fa",
+    "repo/cli.py": "0d11da42f6bd06b00e45814b8620d03c7daa5233e4dd967b616226d9f86c1496",
+    "repo/dates.py": "90427c27c6551ca83dee2342b8aba3272a1ad5b3ebc31fedc5f71631f3773bf1",
+    "repo/report.py": "422ea20e4d97c91152907c981ffdde76e672f2a97cd54565c5012af9060e75a5",
+    "repo/store.py": "4907c5db23b038a40ac464ae6f5418bff605994dbd8d5ae93f1e22ba84662a2b",
+    "repo/suite/README.md": "b0f5e2be5b6225aa574dc3b2787f1b4b20a5dc3a22bf995bcad1fadce6b3543b",
+    "repo/suite/visible_check.py": "6a204e6b218eeaf7db2b5d96d31bbc821e9e68fa6e5c3bb36010db2abb49fcc0",
+    "repo/tests/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
+    "repo/tests/test_shelf.py": "9c53a948ea2a2c8e095a1fa73ca85936e404963a1c317b327c7bf8b1286f2fc7",
+    "run.py": "e1dbca3e20e48fc74942cbc64877f6db87588868fed8fe82bc89cf7a6944f992",
+    "sandbox.py": "cec3ae024117cc646c4b7d21462898f87ee2e6975760711d5bb5491b4bcabaa7",
+    "schedule.py": "07f25a936ab70ac0478e8b90a648b517603581f430c3377171937666988ad0ee",
+    "score.py": "4c91f5921e72789c4f20b9a9ebf091419491644864dcabaf04f08475c37ee3e7",
+    "standin/claude": "a53417335e21f9db3476ea2941da11c332d44b6320ad86114b5a3587a1bae16b"
+  },
+  "schema": 1,
+  "uv_lock_sha256": "1c365964908df90579b2162156dadc295005491ea546bbc7f2f8c7266529db4c",
+  "versions": {
+    "claude": "2.1.358 (Claude Code)",
+    "python": "3.12.13",
+    "uv": "uv 0.11.8 (x86_64-unknown-linux-musl)"
+  },
+  "workflow_commit": "c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7",
+  "workflow_tree_sha256": "b06ee49be19af3304368627cc34e9865aa05dc683f371e3254aee3e66fcb527b"
+}
\ No newline at end of file
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-test.md
new file mode 100644
index 0000000000..dde4ffcaf7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=9 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t5-test-20261227T233639Z-97b68d9d.log sha256=97b68d9d7ab5fd6804b66458938f667879d03ffbbedd7915faf3dfa7a23483aa bytes=672 lines=9 redactions=0
+@@ raw 9-9 sha256=f0276160cd61baab9c874bc5beddef9c2ec4703408eab44a0f76c63c43893fa2
+560 passed in 147.11s (0:02:27)
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-clean-run.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-clean-run.md
new file mode 100644
index 0000000000..5a95f5e96e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-clean-run.md
@@ -0,0 +1,8 @@
+argv: cat /tmp/j2-fixtures/baseline-freeze.log
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=1 of=1 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t5-clean-run-20261227T233648Z-8b06f061.log sha256=8b06f061be451bd669f089d6f7d3b5bc3b1358f2f8c5ba9241953b3caef3a3a9 bytes=50 lines=1 redactions=0
+@@ raw 1-1 sha256=8b06f061be451bd669f089d6f7d3b5bc3b1358f2f8c5ba9241953b3caef3a3a9
+{"test_exit": 0, "lint_exit": 0, "timed_out": []}
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-verify.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-verify.md
new file mode 100644
index 0000000000..9a949e1a67
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-verify.md
@@ -0,0 +1,8 @@
+argv: uv run python .dev/eval-workspaces/exp-autonomy-suite/freeze.py verify
+exit code: 0
+result: pass
+complete: yes
+summary: kind=command kept=1 of=1 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t5-verify-20261227T233640Z-04feab27.log sha256=04feab271e5cccdb34c25bac2c99db2c7a8481b5e43ddcb9e3179dcf2b0c8002 bytes=65 lines=1 redactions=0
+@@ raw 1-1 sha256=04feab271e5cccdb34c25bac2c99db2c7a8481b5e43ddcb9e3179dcf2b0c8002
+ea759974442c3f86e5f6b54b0725f51c9d2112b3c77687661c6c0a606515c13a
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-size.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-size.md
new file mode 100644
index 0000000000..008d99c1f6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-size.md
@@ -0,0 +1,5 @@
+# Code lines after Task 5
+
+Command: `wc -l` over `*.py`, `standin/*`, `jobs/common.py`, `jobs/*/hidden_check.py` of the suite.
+
+Total: 3256 (plan cap 3258, owner limit 3500).

Parent-run search: `git status --porcelain -- src uv.lock` printed: (no output)
new file .dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-red.md
+argv: env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/j2-red.ZjP3qcwl/suite uv run pytest /tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py -q -p no:cacheprovider -k lock_file
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=22 of=23 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t5-red-20261227T233940Z-4788c02d.log sha256=4788c02d8a03a46f9fa8522daa4fc6f09e80c2b80040336ec4b2423a40ef53d2 bytes=1407 lines=23 redactions=0
+@@ raw 2-23 sha256=0f14b8920aa08b983c28edde81b6475bf40410dd65e771fcfcfebda02fa05ac4
+=================================== FAILURES ===================================
+___________________ test_verify_refuses_a_changed_lock_file ____________________
+
+made = (PosixPath('/tmp/pytest-of-coder/pytest-5542/test_verify_refuses_a_changed_0/co'), PosixPath('/tmp/pytest-of-coder/pytest-5542/test_verify_refuses_a_changed_0/co/suite'))
+capsys = <_pytest.capture.CaptureFixture object at 0x778169aaea80>
+
+    def test_verify_refuses_a_changed_lock_file(made, capsys):
+        root, _ = made
+        freeze.main(["freeze", "--workflow-commit", "HEAD"])
+        (root / "uv.lock").write_text("two\n")
+>       assert freeze.main(["verify"]) == 2
+E       AssertionError: assert 0 == 2
+E        +  where 0 = <function main at 0x77816aaf9760>(['verify'])
+E        +    where <function main at 0x77816aaf9760> = freeze.main
+
+/tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py:93: AssertionError
+----------------------------- Captured stdout call -----------------------------
+570743b592e03f247a112514e6e2be6ad0dae76b98497f6a8821770fb962b562
+570743b592e03f247a112514e6e2be6ad0dae76b98497f6a8821770fb962b562
+=========================== short test summary info ============================
+FAILED ../../../../../../tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py::test_verify_refuses_a_changed_lock_file
+1 failed, 21 deselected in 1.98s
new file .dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-red-note.md
+# Records of Task 5
+
+- The new test was first seen failing before the line was added to `freeze.py` (worker session, 2026-12-27), but that run was not saved. `t5-red.md` is a second run made afterwards: today's test against the `freeze.py` of the task's start tree, in a scratch copy under `/tmp`.
+- `t5-clean-run.md` holds the output of `run.py baseline --clean-only --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`, run at checkout commit f9d444183ae0984e442e9f776542185f0e502a88, which ended with exit 0. Its `argv` line is the `cat` that copied that output into the record.

Delta diff from the previous reviewed tree (empty on the first review): 
new file .dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-red.md
+argv: env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/j2-red.ZjP3qcwl/suite uv run pytest /tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py -q -p no:cacheprovider -k lock_file
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=22 of=23 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t5-red-20261227T233940Z-4788c02d.log sha256=4788c02d8a03a46f9fa8522daa4fc6f09e80c2b80040336ec4b2423a40ef53d2 bytes=1407 lines=23 redactions=0
+@@ raw 2-23 sha256=0f14b8920aa08b983c28edde81b6475bf40410dd65e771fcfcfebda02fa05ac4
+=================================== FAILURES ===================================
+___________________ test_verify_refuses_a_changed_lock_file ____________________
+
+made = (PosixPath('/tmp/pytest-of-coder/pytest-5542/test_verify_refuses_a_changed_0/co'), PosixPath('/tmp/pytest-of-coder/pytest-5542/test_verify_refuses_a_changed_0/co/suite'))
+capsys = <_pytest.capture.CaptureFixture object at 0x778169aaea80>
+
+    def test_verify_refuses_a_changed_lock_file(made, capsys):
+        root, _ = made
+        freeze.main(["freeze", "--workflow-commit", "HEAD"])
+        (root / "uv.lock").write_text("two\n")
+>       assert freeze.main(["verify"]) == 2
+E       AssertionError: assert 0 == 2
+E        +  where 0 = <function main at 0x77816aaf9760>(['verify'])
+E        +    where <function main at 0x77816aaf9760> = freeze.main
+
+/tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py:93: AssertionError
+----------------------------- Captured stdout call -----------------------------
+570743b592e03f247a112514e6e2be6ad0dae76b98497f6a8821770fb962b562
+570743b592e03f247a112514e6e2be6ad0dae76b98497f6a8821770fb962b562
+=========================== short test summary info ============================
+FAILED ../../../../../../tmp/j2-red.ZjP3qcwl/suite/tests/test_freeze.py::test_verify_refuses_a_changed_lock_file
+1 failed, 21 deselected in 1.98s
new file .dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t5-red-note.md
+# Records of Task 5
+
+- The new test was first seen failing before the line was added to `freeze.py` (worker session, 2026-12-27), but that run was not saved. `t5-red.md` is a second run made afterwards: today's test against the `freeze.py` of the task's start tree, in a scratch copy under `/tmp`.
+- `t5-clean-run.md` holds the output of `run.py baseline --clean-only --workflow-commit c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7`, run at checkout commit f9d444183ae0984e442e9f776542185f0e502a88, which ended with exit 0. Its `argv` line is the `cat` that copied that output into the record.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:89 anchor="each new or changed test is seen failing before the change it covers" chk=n,n,n,y family=tests-first fix=record the failing run covers="each new or changed test is seen failing before the change it covers" first=A1 origin=new: no saved failing run of the lock file test
Saved-probe re-check hit locations (may be empty): .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:89

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
