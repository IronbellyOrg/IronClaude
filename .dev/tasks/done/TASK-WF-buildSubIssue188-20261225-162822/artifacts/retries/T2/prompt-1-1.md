a9fc289720bd28229458ea4d76f46a5bfde7551a
Review one task for spec compliance.

Task brief: 
## Task 2: Add the `prepare` command and write `frozen/cases.json`

Depends on: Task 1

Create `.dev/eval-workspaces/exp-subtract-first/run.py` with an `argparse` command line and the command `prepare`. It runs `census` on the repository root (found from the file's own location), then `eligible`, then `draw` with the seed `exp-subtract-first` (specification section 5.5). So that no case without protected snapshots is drawn (finding M2), it reads the starting list before the draw (option `--snapshot-list`, default `<root>/.dev/issues/1670/worker-spec/snapshot-list.tsv`) and leaves out every eligible case that has no row there with the same `package`, `task`, `start`, `failed` and `accepted` ids (list columns `start_tree`, `failed_tree`, `accepted_tree`; findings F1, M3); it names each one, with any id that differs, in its output and records it with the reason in `frozen/cases.json` under `left_out`. The count before the cap includes these cases. With `cases.json` it writes a copy of the list it read to `frozen/snapshot-list.tsv`, and it reads that copy when no `--snapshot-list` is given and the default file is absent (finding F2). When there is no list to read it stops with a clear error, a non-zero exit code and no file. It prints one line with the number of eligible cases before the cap and after the cap, and writes `.dev/eval-workspaces/exp-subtract-first/frozen/cases.json` with `write_json_atomic`. The file holds the keys of the design (section 5): `seed`, `eligible_before_cap`, `eligible_after_cap`, `scored`, `pilot`, `reserve`, `replaced` (an empty list here), plus `cases`: for every id in the draw order its `package`, `task`, and the three snapshot ids `start`, `failed`, `accepted`. When fewer than 14 cases remain it prints the real numbers, writes no file and exits with a non-zero code. Then run the command once in this checkout and keep the files it writes (finding F2).

Counted on 2026-12-25 from the saved census: 26 before the cap, 22 after. The command prints what it counts now; when the numbers differ, the real ones stand and the difference is reported in `./artifacts/t2-prepare.log`.

Acceptance criteria:
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py prepare` exits 0, prints both counts and writes `frozen/cases.json` with 12 scored ids, 2 pilot ids and the reserves; its output is saved as `./artifacts/t2-prepare.log`.
- A second run leaves `frozen/cases.json` byte for byte the same (the sha256 before and after is in `./artifacts/t2-prepare.log`).
- Every snapshot id in the file is 40 hexadecimal characters and no package has more than two ids in the draw order.
- A test runs `prepare` through its function on a throwaway repository with too few cases, all on its list file (finding M2), and shows the non-zero exit and that no file was written.
- Tests on a throwaway repository show that an eligible case missing from the list is named in the output, is not in the draw order and is in `left_out` with its reason, that a listed case with one differing id is treated the same way with that id named (findings F1, M3), and that an absent list file with no copy gives a clear error, a non-zero exit and no file (finding M2), while a run after the list is removed reads the copy and writes the same `cases.json` (finding F2).
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:1
Global constraints: 
- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
Start sha: a9fc289720bd28229458ea4d76f46a5bfde7551a
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/cases.py b/.dev/eval-workspaces/exp-subtract-first/cases.py
index 639c43057..c540975a9 100644
--- a/.dev/eval-workspaces/exp-subtract-first/cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/cases.py
@@ -11,6 +11,7 @@ from superclaude.cli.review.decide.eval.runner_env import seeded
 
 ROOT = Path(__file__).resolve().parents[3]
 CODE = (".py", ".sh", ".js", ".ts")
+ROLES = ("start", "failed", "accepted")
 LEDGERS = (".dev/tasks/done/*/progress.md", ".dev/tasks/to-do/*/progress.md",
            ".dev/implement/*/progress.md", ".dev/implement/*/ledger.md")
 ID = r"[0-9A-Za-z.-]+"
@@ -20,12 +21,10 @@ def git(repo: Path, *args: str, data: bytes | None = None) -> subprocess.Complet
     return subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True, check=False)
 
 
-def kind(repo: Path, sha: str | None) -> str:
-    """Object type of `sha` in `repo`: `tree`, another type, `missing`, or `none` when there is no id."""
-    if not sha:
-        return "none"
-    done = git(repo, "cat-file", "-t", sha)
-    return done.stdout.decode().strip() if done.returncode == 0 else "missing"
+def kinds(repo: Path, shas: list[str]) -> dict[str, str]:
+    """Object type of each id in `repo` (`tree`, another type, or `missing`), asked in one call."""
+    done = git(repo, "cat-file", "--batch-check", data="".join(f"{s}\n" for s in sorted(set(shas))).encode())
+    return {line.split()[0]: line.split()[1] for line in done.stdout.decode().splitlines()}
 
 
 def census(root: Path) -> list[dict]:
@@ -55,7 +54,6 @@ def census(root: Path) -> list[dict]:
             brief = retries / f"T{tid}_brief-3.md"
             rows.append(dict(
                 pkg=pkg.name, task=tid, start=start, failed=failed, accepted=accepted,
-                start_t=kind(root, start), failed_t=kind(root, failed), accepted_t=kind(root, accepted),
                 halts=[h.group(1) for x in own if " halt " in x and (h := re.search(r"reason=(\S+)", x))],
                 ruling=any("Ruling" in x and "no Ruling recorded" not in x and named.search(x) for x in lines),
                 complete=bool(done), files=files,
@@ -64,6 +62,9 @@ def census(root: Path) -> list[dict]:
                 review2=(retries / f"T{tid}" / "review-2.md").exists(),
                 ac_block=brief.exists() and "Acceptance criteria:" in brief.read_text(errors="replace"),
             ))
+    types = kinds(root, [r[role] for r in rows for role in ROLES if r[role]])
+    for r in rows:
+        r.update({f"{role}_t": types.get(r[role], "missing") if r[role] else "none" for role in ROLES})
     return rows
 
 
diff --git a/.dev/eval-workspaces/exp-subtract-first/frozen/cases.json b/.dev/eval-workspaces/exp-subtract-first/frozen/cases.json
new file mode 100644
index 000000000..21d37948b
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/frozen/cases.json
@@ -0,0 +1,191 @@
+{
+  "cases": {
+    "TASK-WF-designSpec-20261223-003354/T16": {
+      "accepted": "14f75fc66b7688feaac05ca89ad11f6812aa842e",
+      "failed": "592eab79d6a55e460cecdab89ad6491d7c5c3836",
+      "package": "TASK-WF-designSpec-20261223-003354",
+      "start": "e0d6124cc31eb464b1be3bc7b1f7cae6a876337c",
+      "task": "16"
+    },
+    "TASK-WF-designSpec-20261223-003354/T5": {
+      "accepted": "85c8eeb276331a6efab6f084f8a14432d0968f05",
+      "failed": "ef7468392bfa5146c54b16a95ee057f798cd72bc",
+      "package": "TASK-WF-designSpec-20261223-003354",
+      "start": "0e52c2c0ac627b332077edabcbf56beb40b41b8d",
+      "task": "5"
+    },
+    "TASK-WF-designSpec-20261224-005112/T1": {
+      "accepted": "285e3509382c4cf47d9efa4d50481ef2e0d83761",
+      "failed": "795d00466061d5ab99da1fcd831c5743e080a5fd",
+      "package": "TASK-WF-designSpec-20261224-005112",
+      "start": "13d72f5b5ebffa0dae2655b0bf78420dbff51441",
+      "task": "1"
+    },
+    "TASK-WF-designSpecR1-20261223-001711/T7": {
+      "accepted": "87287f7e89a158d94cb5398935b14f0505e65dc1",
+      "failed": "ad29ef593c7f7744f3603227fcb2080e59c2916c",
+      "package": "TASK-WF-designSpecR1-20261223-001711",
+      "start": "7757629ccbce02f24c2c4e613551591bb5d5cde0",
+      "task": "7"
+    },
+    "TASK-WF-designSpecR1-20261223-034832/T14": {
+      "accepted": "f19f2c97578138665d2d6c9f6fa22cc8532f36cb",
+      "failed": "44bb99e27f7211159b3c33ca01f669d15c57a889",
+      "package": "TASK-WF-designSpecR1-20261223-034832",
+      "start": "7a4141fb9221a010dd764f9d131633321bd0afdf",
+      "task": "14"
+    },
+    "TASK-WF-designSpecR1-20261223-034832/T15": {
+      "accepted": "5bd048aeda51d1ed589011d01fe467fcc02d6f0c",
+      "failed": "ced9f6041e959751a98c8fa1582917b34a551d87",
+      "package": "TASK-WF-designSpecR1-20261223-034832",
+      "start": "f19f2c97578138665d2d6c9f6fa22cc8532f36cb",
+      "task": "15"
+    },
+    "TASK-WF-designSpecRev1-20261217-230307/T10": {
+      "accepted": "7cffc8a6a145ffce5e44cbf4f642caa9a1c33ff3",
+      "failed": "66c6172f6029e4a17d985f6e10528f22d2b20d2e",
+      "package": "TASK-WF-designSpecRev1-20261217-230307",
+      "start": "42fe9674f1eed6ae9ad5afff7b61a14032f9f193",
+      "task": "10"
+    },
+    "TASK-WF-designSpecRev1-20261217-230307/T20": {
+      "accepted": "7a85344884db182cd22f6242a650870693a07170",
+      "failed": "5f19d12c153d50b81810d39946df98ef4ba1e970",
+      "package": "TASK-WF-designSpecRev1-20261217-230307",
+      "start": "9347f4ccdb5fe25fb092f423fd9ee5449e8431f4",
+      "task": "20"
+    },
+    "TASK-WF-fixC4C5Brief-20261223-070222/T1": {
+      "accepted": "17aa187ee016b66e4cdb8b8875d7ff618a77e450",
+      "failed": "5621a4efc17baaf544c38593418bd20c9cd1ca0d",
+      "package": "TASK-WF-fixC4C5Brief-20261223-070222",
+      "start": "ab05727ba1868cb063a23b8b712e8b10597a321e",
+      "task": "1"
+    },
+    "TASK-WF-issueSummary-20261224-032925/T1": {
+      "accepted": "af50105af1536ca8a84ccfc47e7cc313ddf8e843",
+      "failed": "40cb2de18331a235b4abb2ff2581b8564c21ce4b",
+      "package": "TASK-WF-issueSummary-20261224-032925",
+      "start": "da345207abe6805747b51d175402367053affda6",
+      "task": "1"
+    },
+    "TASK-WF-issueSummary-20261224-063005/T1": {
+      "accepted": "a173542d983b76213095620fad1a5418346dc08a",
+      "failed": "cea4583d9f3e842b810d9312878d518c7e075512",
+      "package": "TASK-WF-issueSummary-20261224-063005",
+      "start": "857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c",
+      "task": "1"
+    },
+    "TASK-WF-issueSummary-20261224-064840/T1": {
+      "accepted": "c09168d24525fd7498af5e6412f577e431029bbe",
+      "failed": "2faff6787926ec520c1c45f679f6871b4583aa52",
+      "package": "TASK-WF-issueSummary-20261224-064840",
+      "start": "2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb",
+      "task": "1"
+    },
+    "TASK-WF-issueSummary-20261224-200100/T2": {
+      "accepted": "b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167",
+      "failed": "f214218acac6700092d45497b2a4fc6e9f9dfb99",
+      "package": "TASK-WF-issueSummary-20261224-200100",
+      "start": "783eabeef3d6af5bb739b71791e4ad0956c426bc",
+      "task": "2"
+    },
+    "TASK-WF-issueSummary-20261224-202441/T1": {
+      "accepted": "7c2d8de09744d710429b63d69d1d453b8adecf61",
+      "failed": "25d928ed1bd876d56548c5895eab17e283db1863",
+      "package": "TASK-WF-issueSummary-20261224-202441",
+      "start": "23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437",
+      "task": "1"
+    },
+    "TASK-WF-issueSummary-20261224-202441/T2": {
+      "accepted": "bf9f04ca8a01769426ea37a89a466f5b6db4cebc",
+      "failed": "0138afdded8df96202474e1ca01af8ac2eb084d2",
+      "package": "TASK-WF-issueSummary-20261224-202441",
+      "start": "7c2d8de09744d710429b63d69d1d453b8adecf61",
+      "task": "2"
+    },
+    "TASK-WF-issueSummaryR1-20261224-202257/T2": {
+      "accepted": "b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181",
+      "failed": "09047ad8e1eda07edd33179c3dc2bc91bfa3d124",
+      "package": "TASK-WF-issueSummaryR1-20261224-202257",
+      "start": "04f3eaff65ee1377050d20abfe077ee99c5a1ea7",
+      "task": "2"
+    },
+    "TASK-WF-issueSummaryR1-20261224-202257/T4": {
+      "accepted": "a02e4a170682701ef62573418f08f6acd2dcb78a",
+      "failed": "43e6bb3c7d55a11a37a4ddc93fe528bbefe5b88f",
+      "package": "TASK-WF-issueSummaryR1-20261224-202257",
+      "start": "78f22fd1e98ca71ee5c4585185da3d2fb90eabde",
+      "task": "4"
+    },
+    "TASK-WF-plan2Source-20261223-014047/T8": {
+      "accepted": "3199d6aabc31132e3d38dfe631dd6a08995fb9c9",
+      "failed": "48ba17fa885d315d473da712ef54e2853ace6f5e",
+      "package": "TASK-WF-plan2Source-20261223-014047",
+      "start": "b4ee47a1b659844602736e6a9277070fa945a141",
+      "task": "8"
+    },
+    "TASK-WF-plan2Source-20261223-014047/T9": {
+      "accepted": "369b4d41eb0d4ba5e31db55d6a1b94b3711e5b71",
+      "failed": "9ac99138d3fe5118e1c07f23813a0d56cd67434f",
+      "package": "TASK-WF-plan2Source-20261223-014047",
+      "start": "3199d6aabc31132e3d38dfe631dd6a08995fb9c9",
+      "task": "9"
+    },
+    "TASK-WF-planInputR2-20261223-041523/T10": {
+      "accepted": "8f4ce044c5d7f539d58382bab3e2af63da42a769",
+      "failed": "7fd4b0f5b88f3a9d20a76bfe3202bb701ba7cd39",
+      "package": "TASK-WF-planInputR2-20261223-041523",
+      "start": "64b1f59736c0ff8611716c04fad910ce0e68307d",
+      "task": "10"
+    },
+    "TASK-WF-planInputR2-20261223-041523/T7": {
+      "accepted": "d0088fef7c41aee8d2ada2215bf6cfc14e83af16",
+      "failed": "a065ecb8563cac7a6c627d580b3a5281070c77fc",
+      "package": "TASK-WF-planInputR2-20261223-041523",
+      "start": "6d66246279f1cbbbdfb63e7a3a56279c7accdf1e",
+      "task": "7"
+    },
+    "TASK-WF-remediationSourc-20261222-215446/T3": {
+      "accepted": "3f0e57b2145bf60e03ed7c0b6c7dcc011622aec9",
+      "failed": "99f454778dc90a6a6847cfd23236cc535897ba1d",
+      "package": "TASK-WF-remediationSourc-20261222-215446",
+      "start": "f956b3ae21096ba1b3eaa67f6c741e3054bc4876",
+      "task": "3"
+    }
+  },
+  "eligible_after_cap": 22,
+  "eligible_before_cap": 26,
+  "left_out": [],
+  "pilot": [
+    "TASK-WF-planInputR2-20261223-041523/T7",
+    "TASK-WF-designSpec-20261223-003354/T16"
+  ],
+  "replaced": [],
+  "reserve": [
+    "TASK-WF-issueSummaryR1-20261224-202257/T4",
+    "TASK-WF-issueSummary-20261224-064840/T1",
+    "TASK-WF-designSpecRev1-20261217-230307/T10",
+    "TASK-WF-designSpecR1-20261223-001711/T7",
+    "TASK-WF-plan2Source-20261223-014047/T9",
+    "TASK-WF-issueSummary-20261224-202441/T2",
+    "TASK-WF-remediationSourc-20261222-215446/T3",
+    "TASK-WF-issueSummary-20261224-032925/T1"
+  ],
+  "scored": [
+    "TASK-WF-issueSummaryR1-20261224-202257/T2",
+    "TASK-WF-planInputR2-20261223-041523/T10",
+    "TASK-WF-designSpec-20261224-005112/T1",
+    "TASK-WF-issueSummary-20261224-200100/T2",
+    "TASK-WF-issueSummary-20261224-202441/T1",
+    "TASK-WF-plan2Source-20261223-014047/T8",
+    "TASK-WF-fixC4C5Brief-20261223-070222/T1",
+    "TASK-WF-designSpecR1-20261223-034832/T15",
+    "TASK-WF-issueSummary-20261224-063005/T1",
+    "TASK-WF-designSpecR1-20261223-034832/T14",
+    "TASK-WF-designSpecRev1-20261217-230307/T20",
+    "TASK-WF-designSpec-20261223-003354/T5"
+  ],
+  "seed": "exp-subtract-first"
+}
diff --git a/.dev/eval-workspaces/exp-subtract-first/frozen/snapshot-list.tsv b/.dev/eval-workspaces/exp-subtract-first/frozen/snapshot-list.tsv
new file mode 100644
index 000000000..91ab44fc5
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/frozen/snapshot-list.tsv
@@ -0,0 +1,43 @@
+package	task	start_tree	failed_tree	accepted_tree
+TASK-WF-designSpec-20261217-230952	22	65e40644763515adc311d68252d0882a097ae8f6	c9b3cd016fbb2b7650710c60f8ba06142a7356ed	73048f2b6c6c59f9875053a8f274b25ff6cf9b32
+TASK-WF-designSpec-20261217-230952	4	890a827ef3c4c6dcdcadfed324daebcb6da47e7a	a9a88876e23c8c9e6660e80db5b028bb398501a8	aae72cb1f73db4f175dfa83ab5382371dc79b45c
+TASK-WF-designSpec-20261222-030233	4	5779d0f4af7cb371fb651aec4023a70858587754	306c237c6190530680eee1dd70b996d356dff1ea	15ad7f51998548219b2977507a102dc5dcb57f8b
+TASK-WF-designSpec-20261222-222717	3	b6bffbe0f97cf82cfd7f33a8395037c286aa52b7	908efa6ed5d154e2972abc93284c7a3ff7fe6a53	cad049706c6301255c75aa0c78353fe98564c25d
+TASK-WF-designSpec-20261223-003354	16	e0d6124cc31eb464b1be3bc7b1f7cae6a876337c	592eab79d6a55e460cecdab89ad6491d7c5c3836	14f75fc66b7688feaac05ca89ad11f6812aa842e
+TASK-WF-designSpec-20261223-003354	28	eda2ee62c6c2fd15250ff62043271f03cd47c5c6	a69d845ac5cf547a942d34ed6da01ad5f25b90ba	be40ec34c01707f0b47d4877f923d44dce57ddd3
+TASK-WF-designSpec-20261223-003354	5	0e52c2c0ac627b332077edabcbf56beb40b41b8d	ef7468392bfa5146c54b16a95ee057f798cd72bc	85c8eeb276331a6efab6f084f8a14432d0968f05
+TASK-WF-designSpec-20261224-005112	1	13d72f5b5ebffa0dae2655b0bf78420dbff51441	795d00466061d5ab99da1fcd831c5743e080a5fd	285e3509382c4cf47d9efa4d50481ef2e0d83761
+TASK-WF-designSpecR1-20261212-013003	6	1fdc3be577fe8fe52345458350c340fc2c9e3a5b	967723bc6bd58b7eca9af34093b408ec1a2bfdce	01cb7ed9f0e8d190b4c8bcc597c65673806ed902
+TASK-WF-designSpecR1-20261223-001711	7	7757629ccbce02f24c2c4e613551591bb5d5cde0	ad29ef593c7f7744f3603227fcb2080e59c2916c	87287f7e89a158d94cb5398935b14f0505e65dc1
+TASK-WF-designSpecR1-20261223-034832	11	b12a8314f1111ea39bc166376a251b190f015042	dbccf0c1f149548fe03a3702caa74b1a369472c2	fc16f74a59811c5115e259f97e2b713d1c8fbacc
+TASK-WF-designSpecR1-20261223-034832	14	7a4141fb9221a010dd764f9d131633321bd0afdf	44bb99e27f7211159b3c33ca01f669d15c57a889	f19f2c97578138665d2d6c9f6fa22cc8532f36cb
+TASK-WF-designSpecR1-20261223-034832	15	f19f2c97578138665d2d6c9f6fa22cc8532f36cb	ced9f6041e959751a98c8fa1582917b34a551d87	5bd048aeda51d1ed589011d01fe467fcc02d6f0c
+TASK-WF-designSpecR1-20261223-034832	17	30a27e6a38728796d7a4d0d6f27dc869807c1657	d99cf29a99c0317ecfc44ee42cd5275748da55e4	a356eb03420884ba01d4a04615bf75fa001d185b
+TASK-WF-designSpecR1-20261223-034832	5	eccea89c6712372eb59cd470007133d84538ce93	340f9a1e24605659b6888101df645d512fa907a7	99ca3d99a0ecf68d143e221b7632426a09535aa1
+TASK-WF-designSpecRev1-20261217-230307	10	42fe9674f1eed6ae9ad5afff7b61a14032f9f193	66c6172f6029e4a17d985f6e10528f22d2b20d2e	7cffc8a6a145ffce5e44cbf4f642caa9a1c33ff3
+TASK-WF-designSpecRev1-20261217-230307	20	9347f4ccdb5fe25fb092f423fd9ee5449e8431f4	5f19d12c153d50b81810d39946df98ef4ba1e970	7a85344884db182cd22f6242a650870693a07170
+TASK-WF-fixC4C5Brief-20261223-070222	1	ab05727ba1868cb063a23b8b712e8b10597a321e	5621a4efc17baaf544c38593418bd20c9cd1ca0d	17aa187ee016b66e4cdb8b8875d7ff618a77e450
+TASK-WF-issue1438HashFre-20261222-201200	16	1694f1d7a799cd0b24918dc7cdaf758c07401b92	0f8ff7bee03d1a9cdb747da76bfa168900883bf5	01aeb8cf2bc2582dda03f8f9a5b39b828afa9673
+TASK-WF-issue1438HashFre-20261222-201200	17	01aeb8cf2bc2582dda03f8f9a5b39b828afa9673	891f0eee63148db92e6c0370eb376d7b2eba7b4f	none
+TASK-WF-issueSummary-20261224-032925	1	da345207abe6805747b51d175402367053affda6	40cb2de18331a235b4abb2ff2581b8564c21ce4b	af50105af1536ca8a84ccfc47e7cc313ddf8e843
+TASK-WF-issueSummary-20261224-063005	1	857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c	cea4583d9f3e842b810d9312878d518c7e075512	a173542d983b76213095620fad1a5418346dc08a
+TASK-WF-issueSummary-20261224-064144	5	f72ca707dfa1c9b5734125d27cb6158d2858d398	8f4acdafcce351cea5fe7882551e9e55a6bda0f7	2c11e9e996ee1c1fd951ff8d8a72f1b39964885d
+TASK-WF-issueSummary-20261224-064840	1	2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb	2faff6787926ec520c1c45f679f6871b4583aa52	c09168d24525fd7498af5e6412f577e431029bbe
+TASK-WF-issueSummary-20261224-064840	4	dad577c70f8575b867b924ec86638edd2443d657	eda0946cc9a40791d99e6fccad38cfe32c557e87	none
+TASK-WF-issueSummary-20261224-200100	2	783eabeef3d6af5bb739b71791e4ad0956c426bc	f214218acac6700092d45497b2a4fc6e9f9dfb99	b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167
+TASK-WF-issueSummary-20261224-202441	1	23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437	25d928ed1bd876d56548c5895eab17e283db1863	7c2d8de09744d710429b63d69d1d453b8adecf61
+TASK-WF-issueSummary-20261224-202441	2	7c2d8de09744d710429b63d69d1d453b8adecf61	0138afdded8df96202474e1ca01af8ac2eb084d2	bf9f04ca8a01769426ea37a89a466f5b6db4cebc
+TASK-WF-issueSummaryR1-20261224-202257	2	04f3eaff65ee1377050d20abfe077ee99c5a1ea7	09047ad8e1eda07edd33179c3dc2bc91bfa3d124	b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181
+TASK-WF-issueSummaryR1-20261224-202257	4	78f22fd1e98ca71ee5c4585185da3d2fb90eabde	43e6bb3c7d55a11a37a4ddc93fe528bbefe5b88f	a02e4a170682701ef62573418f08f6acd2dcb78a
+TASK-WF-plan2Source-20261223-014047	15	826ca04595f496dff2bb2feff631ef1e543db365	bccec25f03ab2ca3a2e43571c8ca2c1fb6d830da	331b72e45836afd6f6e78bd77420acf2319b4488
+TASK-WF-plan2Source-20261223-014047	16	331b72e45836afd6f6e78bd77420acf2319b4488	c23bd7ec3e1952441a805bc8523bd3c45bce6d6a	f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6
+TASK-WF-plan2Source-20261223-014047	17	f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6	e8d6b8f89c7dbe1213ac90a25cd69fa8063825fa	29f92c55f286eff01a3104eb27397bd7043530e3
+TASK-WF-plan2Source-20261223-014047	18	29f92c55f286eff01a3104eb27397bd7043530e3	aad03786073b29bf3bca7d6f28f6b782f4eaccdd	f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b
+TASK-WF-plan2Source-20261223-014047	6	e303ac1f48ac2dc09a99b2c080f7d718a111b442	510661aa011e5e0035b66842f49c81493d920a38	f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403
+TASK-WF-plan2Source-20261223-014047	7	f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403	d6481212ffda6570aa4d178b9e541b9e01bed49f	b4ee47a1b659844602736e6a9277070fa945a141
+TASK-WF-plan2Source-20261223-014047	8	b4ee47a1b659844602736e6a9277070fa945a141	48ba17fa885d315d473da712ef54e2853ace6f5e	3199d6aabc31132e3d38dfe631dd6a08995fb9c9
+TASK-WF-plan2Source-20261223-014047	9	3199d6aabc31132e3d38dfe631dd6a08995fb9c9	9ac99138d3fe5118e1c07f23813a0d56cd67434f	369b4d41eb0d4ba5e31db55d6a1b94b3711e5b71
+TASK-WF-planInputR2-20261223-041523	10	64b1f59736c0ff8611716c04fad910ce0e68307d	7fd4b0f5b88f3a9d20a76bfe3202bb701ba7cd39	8f4ce044c5d7f539d58382bab3e2af63da42a769
+TASK-WF-planInputR2-20261223-041523	7	6d66246279f1cbbbdfb63e7a3a56279c7accdf1e	a065ecb8563cac7a6c627d580b3a5281070c77fc	d0088fef7c41aee8d2ada2215bf6cfc14e83af16
+TASK-WF-planTheResearchI-20261217-062949	8	7b987ab9cdd1a272195756fbcf6630b2228bdaf3	09012aa5cab05b3e5c9d390d522b3daf81e0d8c6	c7b0a5ea5ad580e4c914f04fd3d3f59e6192e92c
+TASK-WF-remediationSourc-20261222-215446	3	f956b3ae21096ba1b3eaa67f6c741e3054bc4876	99f454778dc90a6a6847cfd23236cc535897ba1d	3f0e57b2145bf60e03ed7c0b6c7dcc011622aec9
diff --git a/.dev/eval-workspaces/exp-subtract-first/run.py b/.dev/eval-workspaces/exp-subtract-first/run.py
new file mode 100644
index 000000000..0da226ce3
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/run.py
@@ -0,0 +1,73 @@
+"""Commands of the "remove first" experiment (issue 1670). No command here calls a model."""
+
+from __future__ import annotations
+
+import argparse
+import csv
+import sys
+from pathlib import Path
+
+import cases
+
+from superclaude.cli.review.decide.eval.runner_env import (
+    atomic_write,
+    write_json_atomic,
+)
+
+ROLES = cases.ROLES
+HERE = Path(__file__).resolve().parent
+SEED = "exp-subtract-first"
+LIST = ".dev/issues/1670/worker-spec/snapshot-list.tsv"
+
+
+def prepare(root: Path = cases.ROOT, frozen: Path = HERE / "frozen", snapshot_list: Path | None = None) -> int:
+    """Count the eligible past cases, draw their order and write `frozen/cases.json`."""
+    copy = frozen / "snapshot-list.tsv"
+    source = snapshot_list or (root / LIST if (root / LIST).exists() else copy)
+    if not source.exists():
+        print(f"error: no snapshot list to read ({root / LIST}, or its copy {copy}); nothing written", file=sys.stderr)
+        return 2
+    text = source.read_text()
+    listed = {(r["package"], r["task"]): r for r in csv.DictReader(text.splitlines(), delimiter="\t")}
+    rows = cases.eligible(cases.census(root))
+    keep, left_out = [], []
+    for r in rows:
+        entry = listed.get((r["pkg"], r["task"]))
+        if entry and all(entry[f"{role}_tree"] == r[role] for role in ROLES):
+            keep.append(r)
+            continue
+        reason = "not on the snapshot list" if not entry else "differs from the snapshot list: " + ", ".join(
+            f"{role} is {r[role]}, the list has {entry[f'{role}_tree']}"
+            for role in ROLES if entry[f"{role}_tree"] != r[role])
+        left_out.append({"case": f"{r['pkg']}/T{r['task']}", "reason": reason})
+        print(f"left out: {left_out[-1]['case']}: {reason}")
+    try:
+        drawn = cases.draw(keep, SEED)
+    except ValueError as err:
+        print(f"eligible cases: {len(rows)} before the cap, {len(left_out)} left out; {err}; nothing written")
+        return 1
+    by_id = {f"{r['pkg']}/T{r['task']}": r for r in keep}
+    print(f"eligible cases: {len(rows)} before the cap, {len(drawn['order'])} after the cap")
+    write_json_atomic(frozen / "cases.json", {
+        "seed": SEED, "eligible_before_cap": len(rows), "eligible_after_cap": len(drawn["order"]),
+        "scored": drawn["scored"], "pilot": drawn["pilot"], "reserve": drawn["reserve"], "replaced": [],
+        "left_out": left_out,
+        "cases": {i: {"package": by_id[i]["pkg"], "task": by_id[i]["task"], **{k: by_id[i][k] for k in ROLES}}
+                  for i in drawn["order"]},
+    })
+    if source != copy:
+        atomic_write(copy, text)
+    return 0
+
+
+def main(argv: list[str] | None = None) -> int:
+    parser = argparse.ArgumentParser(description=__doc__)
+    commands = parser.add_subparsers(dest="command", required=True)
+    one = commands.add_parser("prepare", help="count the eligible cases, draw the order, write frozen/cases.json")
+    one.add_argument("--snapshot-list", type=Path, help=f"list of protected snapshot ids (default: {LIST})")
+    args = parser.parse_args(argv)
+    return prepare(snapshot_list=args.snapshot_list)
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
index 14d0735b9..84a95582c 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -1,16 +1,19 @@
 """Tests of cases.py and run.py. Every repository used here is a throwaway one under tmp_path."""
 
+import hashlib
+import json
 import subprocess
 
 import cases
 import pytest
+import run
 
 DONE = "T{t}: complete verdict=compliant ac=T{t}.AC1 evidence=a.py:1 extras=lint:skip,typecheck:skip,test:pass files={f}"
 OPEN = "T{t}: retry n=3 step=open checkpoint={c} tier=x"
 
 
-def git(repo, *args):
-    done = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)
+def git(repo, *args, data=None):
+    done = subprocess.run(["git", "-C", str(repo), *args], input=data, check=True, capture_output=True, text=True)
     return done.stdout.strip()
 
 
@@ -101,3 +104,63 @@ def test_draw_needs_fourteen_cases():
     rows = [row(f"p{i}", "1") for i in range(12)] + [row("p0", str(t)) for t in range(2, 6)]
     with pytest.raises(ValueError, match="13"):
         cases.draw(rows, "seed-a")
+
+
+LIST = ".dev/issues/1670/worker-spec/snapshot-list.tsv"
+
+
+def past(repo, count):
+    """`count` packages with one eligible case each; returns their rows of the snapshot list."""
+    blob = git(repo, "hash-object", "-w", "--stdin", data="x\n")
+    made = "".join(f"100644 blob {blob}\tf{i}\n\n" for i in range(3 * count))
+    ids = git(repo, "mktree", "--batch", data=made).split()  # 3 * count different trees in one call
+    rows = []
+    for i in range(count):
+        s, c, a = ids[3 * i:3 * i + 3]
+        write(repo / f".dev/tasks/done/PKG-{i:02}/progress.md", "\n".join([
+            f"T1: start sha={s}", OPEN.format(t=1, c=c), DONE.format(t=1, f="src/a.py,tests/test_a.py"),
+            f"T2: start sha={a}"]) + "\n")
+        rows.append([f"PKG-{i:02}", "1", s, c, a])
+    return rows
+
+
+def listing(path, rows):
+    head = ["package", "task", "start_tree", "failed_tree", "accepted_tree"]
+    return write(path, "".join("\t".join(r) + "\n" for r in [head, *rows]))
+
+
+def test_prepare_stops_with_too_few_cases(repo, tmp_path, capsys):
+    listing(repo / LIST, past(repo, 13))
+    assert run.prepare(repo, tmp_path / "frozen") != 0
+    assert "13" in capsys.readouterr().out
+    assert not (tmp_path / "frozen").exists()
+
+
+def test_prepare_leaves_out_cases_that_differ_from_the_list(repo, tmp_path, capsys):
+    rows = past(repo, 16)
+    real = rows[1][3]
+    rows[1][3] = "f" * 40
+    listing(repo / LIST, rows[1:])
+    out = tmp_path / "frozen"
+    assert run.prepare(repo, out) == 0
+    said = capsys.readouterr().out
+    data = json.loads((out / "cases.json").read_text())
+    assert [x["case"] for x in data["left_out"]] == ["PKG-00/T1", "PKG-01/T1"]
+    assert "not on the snapshot list" in data["left_out"][0]["reason"]
+    assert real in data["left_out"][1]["reason"] and "failed" in data["left_out"][1]["reason"]
+    assert "PKG-00/T1" in said and "PKG-01/T1" in said and real in said
+    order = data["scored"] + data["pilot"] + data["reserve"]
+    assert len(order) == 14 and not {"PKG-00/T1", "PKG-01/T1"} & set(order)
+    assert (data["eligible_before_cap"], data["eligible_after_cap"], data["replaced"]) == (16, 14, [])
+    assert data["cases"]["PKG-02/T1"] == dict(zip(("package", "task", "start", "failed", "accepted"), rows[2]))
+    before = hashlib.sha256((out / "cases.json").read_bytes()).hexdigest()
+    (repo / LIST).unlink()  # the copy written beside cases.json is read instead
+    assert run.prepare(repo, out) == 0
+    assert hashlib.sha256((out / "cases.json").read_bytes()).hexdigest() == before
+
+
+def test_prepare_needs_a_snapshot_list(repo, tmp_path, capsys):
+    past(repo, 16)
+    assert run.prepare(repo, tmp_path / "frozen") != 0
+    assert "snapshot list" in capsys.readouterr().err
+    assert not (tmp_path / "frozen").exists()
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-green.log
new file mode 100644
index 000000000..74eb05e5f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-green.log
@@ -0,0 +1,2 @@
+........                                                                 [100%]
+8 passed in 2.45s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-prepare.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-prepare.log
new file mode 100644
index 000000000..074a0e0a7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-prepare.log
@@ -0,0 +1,13 @@
+== run 1: uv run python .dev/eval-workspaces/exp-subtract-first/run.py prepare
+eligible cases: 26 before the cap, 22 after the cap
+exit=0
+56439f7919fb6d7a048ae76dff666fd75b1547b1bfc6613b2f60503123f95b79  .dev/eval-workspaces/exp-subtract-first/frozen/cases.json
+== run 2
+eligible cases: 26 before the cap, 22 after the cap
+exit=0
+56439f7919fb6d7a048ae76dff666fd75b1547b1bfc6613b2f60503123f95b79  .dev/eval-workspaces/exp-subtract-first/frozen/cases.json
+== checks on frozen/cases.json
+scored 12 pilot 2 reserve 8 left_out 0 cases 22
+snapshot ids: 66, all 40 hex: true
+most ids of one package in the draw order: 2
+counted now: 26 before the cap, 22 after; the plan counted 26 and 22 on 2026-12-25: no difference
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-red.log
new file mode 100644
index 000000000..786de512f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t2-red.log
@@ -0,0 +1,16 @@
+
+==================================== ERRORS ====================================
+_ ERROR collecting .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py _
+ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py'.
+Hint: make sure your test modules/packages have valid Python names.
+Traceback:
+/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/importlib/__init__.py:126: in import_module
+    return _bootstrap._gcd_import(name[level:], package, level)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:9: in <module>
+    import run
+E   ModuleNotFoundError: No module named 'run'
+=========================== short test summary info ============================
+ERROR .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
+1 error in 2.34s

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
