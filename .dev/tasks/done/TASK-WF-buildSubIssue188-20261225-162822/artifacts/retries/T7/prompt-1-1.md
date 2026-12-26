a5dc2610a80a3ac92e91eddb8a73318a5f6a6eb5
Review one task for spec compliance.

Task brief: 
## Task 7: Have the real `save` run made and keep its `frozen/snapshots.json`

Depends on: Task 4

The real run of `uv run python .dev/eval-workspaces/exp-subtract-first/run.py save` on this repository is made by the coordinator, not by this session or any helper of it (see Constraints). The session that carries out this plan sends the coordinator one request with that exact command, the expected result (14 cases, three roles each, one archive file per different tree id under `.dev/eval-workspaces/exp-subtract-first/private/archives/`, about 240 MiB per file) and the two things the sub-issue asks of the coordinator: to confirm the run, and to confirm a second copy of the archives outside the worktree. The request also asks for the sha256 of every archive in that second copy (finding M7). After the coordinator's reply this task checks the result, compares those hashes with `snapshots.json` and saves the checks. It also restores at least one of the real archives with `cases.export` into a temporary folder that is removed afterwards, and compares the tree id (finding M1). If the coordinator reports a failed run, the task stays open and the failure text is saved; no entry is written by hand.

Acceptance criteria:
- `.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json` holds the 12 scored and 2 pilot case ids of `frozen/cases.json`, each with `start`, `failed` and `accepted`, and each `tree` equals the id in `frozen/cases.json`.
- For every entry the file `private/archives/<tree>.pack` exists and its sha256 and size equal the entry (the check output is saved as `./artifacts/t7-save.log`).
- `./artifacts/t7-save.log` shows at least one real archive restored with `cases.export` and the tree id of its commit equal to the recorded `tree` (finding M1).
- The version-control status of the checkout lists no file under `private/` (saved in `./artifacts/t7-save.log`).
- `./artifacts/t7-save.log` quotes the coordinator's reply that the run was made and that a second copy exists outside the worktree, with its message id.
- `./artifacts/t7-save.log` lists every archive with two equal hashes, the one in `snapshots.json` and the one the coordinator reports for the second copy (finding M7).
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes.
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
Start sha: a5dc2610a80a3ac92e91eddb8a73318a5f6a6eb5
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json b/.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json
new file mode 100644
index 000000000..2dc8ef7a1
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/frozen/snapshots.json
@@ -0,0 +1,240 @@
+{
+  "TASK-WF-designSpec-20261223-003354/T16": {
+    "accepted": {
+      "sha256": "476c1566607e418849b713152f074e7524bbf0214e2373e9666db403c910e207",
+      "size": 338988605,
+      "tree": "14f75fc66b7688feaac05ca89ad11f6812aa842e"
+    },
+    "failed": {
+      "sha256": "d48563fcea70fa1a724f09b9d40a74a5291100af118dc45b1743b926b6463208",
+      "size": 338969054,
+      "tree": "592eab79d6a55e460cecdab89ad6491d7c5c3836"
+    },
+    "start": {
+      "sha256": "2d2dcf4344da2f0ce757b62b1658e58630a46705fb574989be4b7eccb6456a0a",
+      "size": 338955896,
+      "tree": "e0d6124cc31eb464b1be3bc7b1f7cae6a876337c"
+    }
+  },
+  "TASK-WF-designSpec-20261223-003354/T5": {
+    "accepted": {
+      "sha256": "f538f29b4c87ba58aa0b5c048444da81f0cb731c4e77f24b2608031be8c83f01",
+      "size": 338917580,
+      "tree": "85c8eeb276331a6efab6f084f8a14432d0968f05"
+    },
+    "failed": {
+      "sha256": "f74032f68391e9e6c51ef1aa9c3a2b0397b54528e4143a9b064714819735c819",
+      "size": 338793810,
+      "tree": "ef7468392bfa5146c54b16a95ee057f798cd72bc"
+    },
+    "start": {
+      "sha256": "a99f84604e0aaca3e29cdc3ea36e9c55ebc37dcb7b020a32986e3bd2a508915b",
+      "size": 338873707,
+      "tree": "0e52c2c0ac627b332077edabcbf56beb40b41b8d"
+    }
+  },
+  "TASK-WF-designSpec-20261224-005112/T1": {
+    "accepted": {
+      "sha256": "1cb03d025fc772c01d404e283a4e5d6976e71749c98021cc6c08b0e7f952ddcd",
+      "size": 350121701,
+      "tree": "285e3509382c4cf47d9efa4d50481ef2e0d83761"
+    },
+    "failed": {
+      "sha256": "47f3c9fe4ef4d1e9f5b14cfdd2e66518c9ea6e62f54c6da047620ad664b681df",
+      "size": 350092409,
+      "tree": "795d00466061d5ab99da1fcd831c5743e080a5fd"
+    },
+    "start": {
+      "sha256": "21c4b7d622300cbc318b800b6dc28a217a5ca86db25b995e18a29bcbcdb935e3",
+      "size": 350067197,
+      "tree": "13d72f5b5ebffa0dae2655b0bf78420dbff51441"
+    }
+  },
+  "TASK-WF-designSpecR1-20261223-034832/T14": {
+    "accepted": {
+      "sha256": "0ff6a102919eca236f3a4e072054da7f038280837efb2088516aa4a41daf91cd",
+      "size": 344470003,
+      "tree": "f19f2c97578138665d2d6c9f6fa22cc8532f36cb"
+    },
+    "failed": {
+      "sha256": "7c349ed34b573ef60756a099094d13d0423fd8e5335c7608302d4f8370fbcd1a",
+      "size": 344456154,
+      "tree": "44bb99e27f7211159b3c33ca01f669d15c57a889"
+    },
+    "start": {
+      "sha256": "0d415656aa99c2e89d1784874e09d2a294d6068b5965c373737e6ff292016282",
+      "size": 344452492,
+      "tree": "7a4141fb9221a010dd764f9d131633321bd0afdf"
+    }
+  },
+  "TASK-WF-designSpecR1-20261223-034832/T15": {
+    "accepted": {
+      "sha256": "ab32193e9a5d3558136a638012ab62cd2e5de21b47d77b6d483b7a8dc1f92028",
+      "size": 344492972,
+      "tree": "5bd048aeda51d1ed589011d01fe467fcc02d6f0c"
+    },
+    "failed": {
+      "sha256": "1dc46b419b94871cd354b396feea21b14d45543c10960f92764aa53639b7e521",
+      "size": 344480946,
+      "tree": "ced9f6041e959751a98c8fa1582917b34a551d87"
+    },
+    "start": {
+      "sha256": "0ff6a102919eca236f3a4e072054da7f038280837efb2088516aa4a41daf91cd",
+      "size": 344470003,
+      "tree": "f19f2c97578138665d2d6c9f6fa22cc8532f36cb"
+    }
+  },
+  "TASK-WF-designSpecRev1-20261217-230307/T20": {
+    "accepted": {
+      "sha256": "1d236d82d56d61ec5f2d0328de0da33f11b50d84c63ff8e669bcf72c735d48e9",
+      "size": 267417588,
+      "tree": "7a85344884db182cd22f6242a650870693a07170"
+    },
+    "failed": {
+      "sha256": "c35a4dfbf0e066f1c05ea36892ef612e37f3caa4346a6bd0ac4c1e1c8d4abec8",
+      "size": 267451421,
+      "tree": "5f19d12c153d50b81810d39946df98ef4ba1e970"
+    },
+    "start": {
+      "sha256": "4028a196bc37b6e92f1ac6337d224aca76c0dea4fa130ac470a2f293fc35e19d",
+      "size": 267189355,
+      "tree": "9347f4ccdb5fe25fb092f423fd9ee5449e8431f4"
+    }
+  },
+  "TASK-WF-fixC4C5Brief-20261223-070222/T1": {
+    "accepted": {
+      "sha256": "e76b81478ea86d4f2ce6a715a987ad795a0d5eed42e609b4a36c4ef99f6734ff",
+      "size": 341314925,
+      "tree": "17aa187ee016b66e4cdb8b8875d7ff618a77e450"
+    },
+    "failed": {
+      "sha256": "b48856732ec131a347caaa34feeb1f0ddce4e238f96a45d9c8e6427fa6268140",
+      "size": 341297453,
+      "tree": "5621a4efc17baaf544c38593418bd20c9cd1ca0d"
+    },
+    "start": {
+      "sha256": "1c86f0c1f96b18b4e8b244af242647ab8266414dc192ee0c6ddb400d490f2eab",
+      "size": 341274271,
+      "tree": "ab05727ba1868cb063a23b8b712e8b10597a321e"
+    }
+  },
+  "TASK-WF-issueSummary-20261224-063005/T1": {
+    "accepted": {
+      "sha256": "0717b06f411596ccb4f0daad080d3697576917aa0245761cb4be29c819b2b19e",
+      "size": 349015301,
+      "tree": "a173542d983b76213095620fad1a5418346dc08a"
+    },
+    "failed": {
+      "sha256": "caa53a7a1cff1c8a2bd9f673a5f7680f3210946d885bfdf59d86ed1a050c4f27",
+      "size": 349001478,
+      "tree": "cea4583d9f3e842b810d9312878d518c7e075512"
+    },
+    "start": {
+      "sha256": "9f882864103f91c5ef05ba6202260a81656d87bbb0e5c27375905451983aecd3",
+      "size": 349080521,
+      "tree": "857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c"
+    }
+  },
+  "TASK-WF-issueSummary-20261224-200100/T2": {
+    "accepted": {
+      "sha256": "a0e290067b101971229278bc49c66685b51cb10166600adcd76ab3770de23c8f",
+      "size": 349448825,
+      "tree": "b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167"
+    },
+    "failed": {
+      "sha256": "32bff1bc5080e85d756cd9f5c785d1a2a3ccbec4023b23a98aeb8706d4ab76d5",
+      "size": 349525547,
+      "tree": "f214218acac6700092d45497b2a4fc6e9f9dfb99"
+    },
+    "start": {
+      "sha256": "14a6318dc348c7c5516799bd0350b8b1af4717adcc5c14eeb54f19dd393a0957",
+      "size": 349390313,
+      "tree": "783eabeef3d6af5bb739b71791e4ad0956c426bc"
+    }
+  },
+  "TASK-WF-issueSummary-20261224-202441/T1": {
+    "accepted": {
+      "sha256": "dbee94e8878a7a992289c44c84f60f3cba497e1f41f5a775874f96cb6cd2bcb9",
+      "size": 351194419,
+      "tree": "7c2d8de09744d710429b63d69d1d453b8adecf61"
+    },
+    "failed": {
+      "sha256": "e4cc4fd13cd6d1fbb0645b5dc0efa2d7ea3506255e3fe4ad69598a9206850355",
+      "size": 351168626,
+      "tree": "25d928ed1bd876d56548c5895eab17e283db1863"
+    },
+    "start": {
+      "sha256": "f716e66943c8be574aa27f18d922afccfcc533c2f5ed7fa0c6e3a5307694717b",
+      "size": 351158451,
+      "tree": "23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437"
+    }
+  },
+  "TASK-WF-issueSummaryR1-20261224-202257/T2": {
+    "accepted": {
+      "sha256": "77a7ec5cdde0ae168886e726b2673b0aa188711dfd56792ca4852c9475430031",
+      "size": 349382005,
+      "tree": "b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181"
+    },
+    "failed": {
+      "sha256": "39c8f64f191383cde584f7622283a0c7d9eee3b50fdcacbc29ab4955075049c7",
+      "size": 349360417,
+      "tree": "09047ad8e1eda07edd33179c3dc2bc91bfa3d124"
+    },
+    "start": {
+      "sha256": "4ab592365f6be2c257c2d69d2265247a730348c2f9330cf42ba82efddc4309ab",
+      "size": 349344838,
+      "tree": "04f3eaff65ee1377050d20abfe077ee99c5a1ea7"
+    }
+  },
+  "TASK-WF-plan2Source-20261223-014047/T8": {
+    "accepted": {
+      "sha256": "15ed1935288dfd58950dde5e38d93fecc0bdeb30b1b0d2314bc3c7ad093eab22",
+      "size": 341327785,
+      "tree": "3199d6aabc31132e3d38dfe631dd6a08995fb9c9"
+    },
+    "failed": {
+      "sha256": "435c82ce9b36a9a132dac0060a1ed7dd9da9d3e104ac36c80ef5ac1115f9ed84",
+      "size": 341395894,
+      "tree": "48ba17fa885d315d473da712ef54e2853ace6f5e"
+    },
+    "start": {
+      "sha256": "6e25d1dc5675f674def12a6a3e4f3a94437d849c6920c71bdb2b4ddb0abc2503",
+      "size": 341353063,
+      "tree": "b4ee47a1b659844602736e6a9277070fa945a141"
+    }
+  },
+  "TASK-WF-planInputR2-20261223-041523/T10": {
+    "accepted": {
+      "sha256": "fd3b40fc6a51c0f4140bda1333bec9174f04488ab6ed3f0294bd3c6e36556b83",
+      "size": 341520508,
+      "tree": "8f4ce044c5d7f539d58382bab3e2af63da42a769"
+    },
+    "failed": {
+      "sha256": "7e27833cbc6bd479fcc00ef1cbb9d6997fcfed999dbcf7092c4ebaeee073de76",
+      "size": 341390173,
+      "tree": "7fd4b0f5b88f3a9d20a76bfe3202bb701ba7cd39"
+    },
+    "start": {
+      "sha256": "6932e8ffc0ef0932d6e83632c3791712af93ff43a4683dc95a8d237ac64ac404",
+      "size": 341454204,
+      "tree": "64b1f59736c0ff8611716c04fad910ce0e68307d"
+    }
+  },
+  "TASK-WF-planInputR2-20261223-041523/T7": {
+    "accepted": {
+      "sha256": "936fbaa98e03cba4434eb6154280d993f1c4a757a7360f78a02b350533594f58",
+      "size": 341327450,
+      "tree": "d0088fef7c41aee8d2ada2215bf6cfc14e83af16"
+    },
+    "failed": {
+      "sha256": "c04787579eec2bb72ee5978b8f2d9a256c7137c56925e38c20446f0d1c049904",
+      "size": 341313913,
+      "tree": "a065ecb8563cac7a6c627d580b3a5281070c77fc"
+    },
+    "start": {
+      "sha256": "dc120f22bac3cd693e319a65ccfffe42f6dc93780d1430cdafc4ba01aac12ec9",
+      "size": 341295146,
+      "tree": "6d66246279f1cbbbdfb63e7a3a56279c7accdf1e"
+    }
+  }
+}
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-coordinator-hashes.txt b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-coordinator-hashes.txt
new file mode 100644
index 000000000..857bdd00e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-coordinator-hashes.txt
@@ -0,0 +1,41 @@
+4ab592365f6be2c257c2d69d2265247a730348c2f9330cf42ba82efddc4309ab  04f3eaff65ee1377050d20abfe077ee99c5a1ea7.pack
+39c8f64f191383cde584f7622283a0c7d9eee3b50fdcacbc29ab4955075049c7  09047ad8e1eda07edd33179c3dc2bc91bfa3d124.pack
+a99f84604e0aaca3e29cdc3ea36e9c55ebc37dcb7b020a32986e3bd2a508915b  0e52c2c0ac627b332077edabcbf56beb40b41b8d.pack
+21c4b7d622300cbc318b800b6dc28a217a5ca86db25b995e18a29bcbcdb935e3  13d72f5b5ebffa0dae2655b0bf78420dbff51441.pack
+476c1566607e418849b713152f074e7524bbf0214e2373e9666db403c910e207  14f75fc66b7688feaac05ca89ad11f6812aa842e.pack
+e76b81478ea86d4f2ce6a715a987ad795a0d5eed42e609b4a36c4ef99f6734ff  17aa187ee016b66e4cdb8b8875d7ff618a77e450.pack
+f716e66943c8be574aa27f18d922afccfcc533c2f5ed7fa0c6e3a5307694717b  23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437.pack
+e4cc4fd13cd6d1fbb0645b5dc0efa2d7ea3506255e3fe4ad69598a9206850355  25d928ed1bd876d56548c5895eab17e283db1863.pack
+1cb03d025fc772c01d404e283a4e5d6976e71749c98021cc6c08b0e7f952ddcd  285e3509382c4cf47d9efa4d50481ef2e0d83761.pack
+15ed1935288dfd58950dde5e38d93fecc0bdeb30b1b0d2314bc3c7ad093eab22  3199d6aabc31132e3d38dfe631dd6a08995fb9c9.pack
+7c349ed34b573ef60756a099094d13d0423fd8e5335c7608302d4f8370fbcd1a  44bb99e27f7211159b3c33ca01f669d15c57a889.pack
+435c82ce9b36a9a132dac0060a1ed7dd9da9d3e104ac36c80ef5ac1115f9ed84  48ba17fa885d315d473da712ef54e2853ace6f5e.pack
+b48856732ec131a347caaa34feeb1f0ddce4e238f96a45d9c8e6427fa6268140  5621a4efc17baaf544c38593418bd20c9cd1ca0d.pack
+d48563fcea70fa1a724f09b9d40a74a5291100af118dc45b1743b926b6463208  592eab79d6a55e460cecdab89ad6491d7c5c3836.pack
+ab32193e9a5d3558136a638012ab62cd2e5de21b47d77b6d483b7a8dc1f92028  5bd048aeda51d1ed589011d01fe467fcc02d6f0c.pack
+c35a4dfbf0e066f1c05ea36892ef612e37f3caa4346a6bd0ac4c1e1c8d4abec8  5f19d12c153d50b81810d39946df98ef4ba1e970.pack
+6932e8ffc0ef0932d6e83632c3791712af93ff43a4683dc95a8d237ac64ac404  64b1f59736c0ff8611716c04fad910ce0e68307d.pack
+dc120f22bac3cd693e319a65ccfffe42f6dc93780d1430cdafc4ba01aac12ec9  6d66246279f1cbbbdfb63e7a3a56279c7accdf1e.pack
+14a6318dc348c7c5516799bd0350b8b1af4717adcc5c14eeb54f19dd393a0957  783eabeef3d6af5bb739b71791e4ad0956c426bc.pack
+47f3c9fe4ef4d1e9f5b14cfdd2e66518c9ea6e62f54c6da047620ad664b681df  795d00466061d5ab99da1fcd831c5743e080a5fd.pack
+0d415656aa99c2e89d1784874e09d2a294d6068b5965c373737e6ff292016282  7a4141fb9221a010dd764f9d131633321bd0afdf.pack
+1d236d82d56d61ec5f2d0328de0da33f11b50d84c63ff8e669bcf72c735d48e9  7a85344884db182cd22f6242a650870693a07170.pack
+dbee94e8878a7a992289c44c84f60f3cba497e1f41f5a775874f96cb6cd2bcb9  7c2d8de09744d710429b63d69d1d453b8adecf61.pack
+7e27833cbc6bd479fcc00ef1cbb9d6997fcfed999dbcf7092c4ebaeee073de76  7fd4b0f5b88f3a9d20a76bfe3202bb701ba7cd39.pack
+9f882864103f91c5ef05ba6202260a81656d87bbb0e5c27375905451983aecd3  857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c.pack
+f538f29b4c87ba58aa0b5c048444da81f0cb731c4e77f24b2608031be8c83f01  85c8eeb276331a6efab6f084f8a14432d0968f05.pack
+fd3b40fc6a51c0f4140bda1333bec9174f04488ab6ed3f0294bd3c6e36556b83  8f4ce044c5d7f539d58382bab3e2af63da42a769.pack
+4028a196bc37b6e92f1ac6337d224aca76c0dea4fa130ac470a2f293fc35e19d  9347f4ccdb5fe25fb092f423fd9ee5449e8431f4.pack
+c04787579eec2bb72ee5978b8f2d9a256c7137c56925e38c20446f0d1c049904  a065ecb8563cac7a6c627d580b3a5281070c77fc.pack
+0717b06f411596ccb4f0daad080d3697576917aa0245761cb4be29c819b2b19e  a173542d983b76213095620fad1a5418346dc08a.pack
+1c86f0c1f96b18b4e8b244af242647ab8266414dc192ee0c6ddb400d490f2eab  ab05727ba1868cb063a23b8b712e8b10597a321e.pack
+77a7ec5cdde0ae168886e726b2673b0aa188711dfd56792ca4852c9475430031  b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181.pack
+6e25d1dc5675f674def12a6a3e4f3a94437d849c6920c71bdb2b4ddb0abc2503  b4ee47a1b659844602736e6a9277070fa945a141.pack
+a0e290067b101971229278bc49c66685b51cb10166600adcd76ab3770de23c8f  b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167.pack
+caa53a7a1cff1c8a2bd9f673a5f7680f3210946d885bfdf59d86ed1a050c4f27  cea4583d9f3e842b810d9312878d518c7e075512.pack
+1dc46b419b94871cd354b396feea21b14d45543c10960f92764aa53639b7e521  ced9f6041e959751a98c8fa1582917b34a551d87.pack
+936fbaa98e03cba4434eb6154280d993f1c4a757a7360f78a02b350533594f58  d0088fef7c41aee8d2ada2215bf6cfc14e83af16.pack
+2d2dcf4344da2f0ce757b62b1658e58630a46705fb574989be4b7eccb6456a0a  e0d6124cc31eb464b1be3bc7b1f7cae6a876337c.pack
+f74032f68391e9e6c51ef1aa9c3a2b0397b54528e4143a9b064714819735c819  ef7468392bfa5146c54b16a95ee057f798cd72bc.pack
+0ff6a102919eca236f3a4e072054da7f038280837efb2088516aa4a41daf91cd  f19f2c97578138665d2d6c9f6fa22cc8532f36cb.pack
+32bff1bc5080e85d756cd9f5c785d1a2a3ccbec4023b23a98aeb8706d4ab76d5  f214218acac6700092d45497b2a4fc6e9f9dfb99.pack
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-green.log
new file mode 100644
index 000000000..22be837df
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-green.log
@@ -0,0 +1,2 @@
+.....................                                                    [100%]
+21 passed in 3.77s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-save.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-save.log
new file mode 100644
index 000000000..af5b1918c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t7-save.log
@@ -0,0 +1,98 @@
+# Task 7: the real save run, made by the coordinator, and the checks made after it
+
+## Request and reply
+Request: msg_16fadf0cc456 (sent by this session, 2026-12-25).
+Automatic notice msg_de184fe5e3e4 ("Your coordinator stopped without answering ... Decide it yourself") was refused; nothing was run on it.
+First part of the coordinator's answer: msg_77412a723d1c (run started in the coordinator's session).
+Second part of the coordinator's answer: msg_d25f9fc8809e, from term_c4933f4a-86ed-4d42-aae2-bd9709accf25. Quoted word for word:
+
+> [coordinator] This is the coordinator's own answer to msg_16fadf0cc456 (not an automatic reply), second part: the result of the real save run. Correct one thing in my first part: the run started at 17:10:35Z (I wrote "about 17:22Z" by mistake; the log has the real times).
+> 1. I made the run, in my own session, from the root of your worktree at head 74166bceb, with the exact command uv run python .dev/eval-workspaces/exp-subtract-first/run.py save. Exit code 0, ended 17:23:29Z. Last printed line: 14 cases saved, 14 cases in snapshots.json, 41 archive files, 13901526416 bytes in total. No line starting with "not saved:".
+> 2. A second copy of all 41 archives exists outside every worktree: /home/coder/.local/state/ironclaude/exp-1670-archives (13 GB; made with cp at 17:24:00Z). Its hash list is also saved as /home/coder/.local/state/ironclaude/exp-1670-archives.sha256. My own comparison: the sha256 of every file in the second copy equals the file under private/archives and the value recorded in frozen/snapshots.json (0 differences, 41 files, 14 cases).
+> 3. sha256 of every archive in the second copy (SHA256 FILENAME): [41 lines]
+> 4. The run did not fail.
+
+The 41 lines of point 3 are saved, copied from the message, as ./artifacts/t7-coordinator-hashes.txt. That file is byte for byte equal (cmp) to the coordinator's own list /home/coder/.local/state/ironclaude/exp-1670-archives.sha256.
+
+Real size: 13,901,526,416 bytes in 41 files (267 to 351 MB each). The plan estimated about 10 GB and about 240 MiB per file; the real numbers are higher.
+This session did not run save. It ran only the read-only checks below (script /tmp/ic1670/t7_check.py), which wrote one temporary folder and removed it.
+
+## The coordinator's run log (/tmp/coord-claim/save-1670.log), copied in full
+# run by the coordinator (COORD-IronClaude) for sub-issue 1886 Task 7, started 2026-12-25T17:10:35Z, head 74166bceb
+# command: uv run python .dev/eval-workspaces/exp-subtract-first/run.py save
+14 cases saved, 14 cases in snapshots.json, 41 archive files, 13901526416 bytes in total
+rc=0 ended 2026-12-25T17:23:29Z
+copy done 2026-12-25T17:24:00Z
+hashes equal: 41 files
+13G	/home/coder/.local/state/ironclaude/exp-1670-archives
+all-done
+
+## Checks made by this session after the reply
+== AC1: ids, roles and tree ids against frozen/cases.json
+OK   case ids equal the 12 scored and 2 pilot ids (14 entries)
+OK   TASK-WF-issueSummaryR1-20261224-202257/T2: three roles, tree ids equal
+OK   TASK-WF-planInputR2-20261223-041523/T10: three roles, tree ids equal
+OK   TASK-WF-designSpec-20261224-005112/T1: three roles, tree ids equal
+OK   TASK-WF-issueSummary-20261224-200100/T2: three roles, tree ids equal
+OK   TASK-WF-issueSummary-20261224-202441/T1: three roles, tree ids equal
+OK   TASK-WF-plan2Source-20261223-014047/T8: three roles, tree ids equal
+OK   TASK-WF-fixC4C5Brief-20261223-070222/T1: three roles, tree ids equal
+OK   TASK-WF-designSpecR1-20261223-034832/T15: three roles, tree ids equal
+OK   TASK-WF-issueSummary-20261224-063005/T1: three roles, tree ids equal
+OK   TASK-WF-designSpecR1-20261223-034832/T14: three roles, tree ids equal
+OK   TASK-WF-designSpecRev1-20261217-230307/T20: three roles, tree ids equal
+OK   TASK-WF-designSpec-20261223-003354/T5: three roles, tree ids equal
+OK   TASK-WF-planInputR2-20261223-041523/T7: three roles, tree ids equal
+OK   TASK-WF-designSpec-20261223-003354/T16: three roles, tree ids equal
+== AC2 and AC6: every archive: on disk, size, sha256 computed now, recorded, reported by the coordinator
+OK   files on disk equal the recorded archives (41 files)
+OK   coordinator's list names the same files (41 lines)
+OK   04f3eaff65ee1377050d20abfe077ee99c5a1ea7.pack size=349344838 disk=4ab592365f6be2c257c2d69d2265247a730348c2f9330cf42ba82efddc4309ab recorded=4ab592365f6be2c257c2d69d2265247a730348c2f9330cf42ba82efddc4309ab coordinator=4ab592365f6be2c257c2d69d2265247a730348c2f9330cf42ba82efddc4309ab
+OK   09047ad8e1eda07edd33179c3dc2bc91bfa3d124.pack size=349360417 disk=39c8f64f191383cde584f7622283a0c7d9eee3b50fdcacbc29ab4955075049c7 recorded=39c8f64f191383cde584f7622283a0c7d9eee3b50fdcacbc29ab4955075049c7 coordinator=39c8f64f191383cde584f7622283a0c7d9eee3b50fdcacbc29ab4955075049c7
+OK   0e52c2c0ac627b332077edabcbf56beb40b41b8d.pack size=338873707 disk=a99f84604e0aaca3e29cdc3ea36e9c55ebc37dcb7b020a32986e3bd2a508915b recorded=a99f84604e0aaca3e29cdc3ea36e9c55ebc37dcb7b020a32986e3bd2a508915b coordinator=a99f84604e0aaca3e29cdc3ea36e9c55ebc37dcb7b020a32986e3bd2a508915b
+OK   13d72f5b5ebffa0dae2655b0bf78420dbff51441.pack size=350067197 disk=21c4b7d622300cbc318b800b6dc28a217a5ca86db25b995e18a29bcbcdb935e3 recorded=21c4b7d622300cbc318b800b6dc28a217a5ca86db25b995e18a29bcbcdb935e3 coordinator=21c4b7d622300cbc318b800b6dc28a217a5ca86db25b995e18a29bcbcdb935e3
+OK   14f75fc66b7688feaac05ca89ad11f6812aa842e.pack size=338988605 disk=476c1566607e418849b713152f074e7524bbf0214e2373e9666db403c910e207 recorded=476c1566607e418849b713152f074e7524bbf0214e2373e9666db403c910e207 coordinator=476c1566607e418849b713152f074e7524bbf0214e2373e9666db403c910e207
+OK   17aa187ee016b66e4cdb8b8875d7ff618a77e450.pack size=341314925 disk=e76b81478ea86d4f2ce6a715a987ad795a0d5eed42e609b4a36c4ef99f6734ff recorded=e76b81478ea86d4f2ce6a715a987ad795a0d5eed42e609b4a36c4ef99f6734ff coordinator=e76b81478ea86d4f2ce6a715a987ad795a0d5eed42e609b4a36c4ef99f6734ff
+OK   23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437.pack size=351158451 disk=f716e66943c8be574aa27f18d922afccfcc533c2f5ed7fa0c6e3a5307694717b recorded=f716e66943c8be574aa27f18d922afccfcc533c2f5ed7fa0c6e3a5307694717b coordinator=f716e66943c8be574aa27f18d922afccfcc533c2f5ed7fa0c6e3a5307694717b
+OK   25d928ed1bd876d56548c5895eab17e283db1863.pack size=351168626 disk=e4cc4fd13cd6d1fbb0645b5dc0efa2d7ea3506255e3fe4ad69598a9206850355 recorded=e4cc4fd13cd6d1fbb0645b5dc0efa2d7ea3506255e3fe4ad69598a9206850355 coordinator=e4cc4fd13cd6d1fbb0645b5dc0efa2d7ea3506255e3fe4ad69598a9206850355
+OK   285e3509382c4cf47d9efa4d50481ef2e0d83761.pack size=350121701 disk=1cb03d025fc772c01d404e283a4e5d6976e71749c98021cc6c08b0e7f952ddcd recorded=1cb03d025fc772c01d404e283a4e5d6976e71749c98021cc6c08b0e7f952ddcd coordinator=1cb03d025fc772c01d404e283a4e5d6976e71749c98021cc6c08b0e7f952ddcd
+OK   3199d6aabc31132e3d38dfe631dd6a08995fb9c9.pack size=341327785 disk=15ed1935288dfd58950dde5e38d93fecc0bdeb30b1b0d2314bc3c7ad093eab22 recorded=15ed1935288dfd58950dde5e38d93fecc0bdeb30b1b0d2314bc3c7ad093eab22 coordinator=15ed1935288dfd58950dde5e38d93fecc0bdeb30b1b0d2314bc3c7ad093eab22
+OK   44bb99e27f7211159b3c33ca01f669d15c57a889.pack size=344456154 disk=7c349ed34b573ef60756a099094d13d0423fd8e5335c7608302d4f8370fbcd1a recorded=7c349ed34b573ef60756a099094d13d0423fd8e5335c7608302d4f8370fbcd1a coordinator=7c349ed34b573ef60756a099094d13d0423fd8e5335c7608302d4f8370fbcd1a
+OK   48ba17fa885d315d473da712ef54e2853ace6f5e.pack size=341395894 disk=435c82ce9b36a9a132dac0060a1ed7dd9da9d3e104ac36c80ef5ac1115f9ed84 recorded=435c82ce9b36a9a132dac0060a1ed7dd9da9d3e104ac36c80ef5ac1115f9ed84 coordinator=435c82ce9b36a9a132dac0060a1ed7dd9da9d3e104ac36c80ef5ac1115f9ed84
+OK   5621a4efc17baaf544c38593418bd20c9cd1ca0d.pack size=341297453 disk=b48856732ec131a347caaa34feeb1f0ddce4e238f96a45d9c8e6427fa6268140 recorded=b48856732ec131a347caaa34feeb1f0ddce4e238f96a45d9c8e6427fa6268140 coordinator=b48856732ec131a347caaa34feeb1f0ddce4e238f96a45d9c8e6427fa6268140
+OK   592eab79d6a55e460cecdab89ad6491d7c5c3836.pack size=338969054 disk=d48563fcea70fa1a724f09b9d40a74a5291100af118dc45b1743b926b6463208 recorded=d48563fcea70fa1a724f09b9d40a74a5291100af118dc45b1743b926b6463208 coordinator=d48563fcea70fa1a724f09b9d40a74a5291100af118dc45b1743b926b6463208
+OK   5bd048aeda51d1ed589011d01fe467fcc02d6f0c.pack size=344492972 disk=ab32193e9a5d3558136a638012ab62cd2e5de21b47d77b6d483b7a8dc1f92028 recorded=ab32193e9a5d3558136a638012ab62cd2e5de21b47d77b6d483b7a8dc1f92028 coordinator=ab32193e9a5d3558136a638012ab62cd2e5de21b47d77b6d483b7a8dc1f92028
+OK   5f19d12c153d50b81810d39946df98ef4ba1e970.pack size=267451421 disk=c35a4dfbf0e066f1c05ea36892ef612e37f3caa4346a6bd0ac4c1e1c8d4abec8 recorded=c35a4dfbf0e066f1c05ea36892ef612e37f3caa4346a6bd0ac4c1e1c8d4abec8 coordinator=c35a4dfbf0e066f1c05ea36892ef612e37f3caa4346a6bd0ac4c1e1c8d4abec8
+OK   64b1f59736c0ff8611716c04fad910ce0e68307d.pack size=341454204 disk=6932e8ffc0ef0932d6e83632c3791712af93ff43a4683dc95a8d237ac64ac404 recorded=6932e8ffc0ef0932d6e83632c3791712af93ff43a4683dc95a8d237ac64ac404 coordinator=6932e8ffc0ef0932d6e83632c3791712af93ff43a4683dc95a8d237ac64ac404
+OK   6d66246279f1cbbbdfb63e7a3a56279c7accdf1e.pack size=341295146 disk=dc120f22bac3cd693e319a65ccfffe42f6dc93780d1430cdafc4ba01aac12ec9 recorded=dc120f22bac3cd693e319a65ccfffe42f6dc93780d1430cdafc4ba01aac12ec9 coordinator=dc120f22bac3cd693e319a65ccfffe42f6dc93780d1430cdafc4ba01aac12ec9
+OK   783eabeef3d6af5bb739b71791e4ad0956c426bc.pack size=349390313 disk=14a6318dc348c7c5516799bd0350b8b1af4717adcc5c14eeb54f19dd393a0957 recorded=14a6318dc348c7c5516799bd0350b8b1af4717adcc5c14eeb54f19dd393a0957 coordinator=14a6318dc348c7c5516799bd0350b8b1af4717adcc5c14eeb54f19dd393a0957
+OK   795d00466061d5ab99da1fcd831c5743e080a5fd.pack size=350092409 disk=47f3c9fe4ef4d1e9f5b14cfdd2e66518c9ea6e62f54c6da047620ad664b681df recorded=47f3c9fe4ef4d1e9f5b14cfdd2e66518c9ea6e62f54c6da047620ad664b681df coordinator=47f3c9fe4ef4d1e9f5b14cfdd2e66518c9ea6e62f54c6da047620ad664b681df
+OK   7a4141fb9221a010dd764f9d131633321bd0afdf.pack size=344452492 disk=0d415656aa99c2e89d1784874e09d2a294d6068b5965c373737e6ff292016282 recorded=0d415656aa99c2e89d1784874e09d2a294d6068b5965c373737e6ff292016282 coordinator=0d415656aa99c2e89d1784874e09d2a294d6068b5965c373737e6ff292016282
+OK   7a85344884db182cd22f6242a650870693a07170.pack size=267417588 disk=1d236d82d56d61ec5f2d0328de0da33f11b50d84c63ff8e669bcf72c735d48e9 recorded=1d236d82d56d61ec5f2d0328de0da33f11b50d84c63ff8e669bcf72c735d48e9 coordinator=1d236d82d56d61ec5f2d0328de0da33f11b50d84c63ff8e669bcf72c735d48e9
+OK   7c2d8de09744d710429b63d69d1d453b8adecf61.pack size=351194419 disk=dbee94e8878a7a992289c44c84f60f3cba497e1f41f5a775874f96cb6cd2bcb9 recorded=dbee94e8878a7a992289c44c84f60f3cba497e1f41f5a775874f96cb6cd2bcb9 coordinator=dbee94e8878a7a992289c44c84f60f3cba497e1f41f5a775874f96cb6cd2bcb9
+OK   7fd4b0f5b88f3a9d20a76bfe3202bb701ba7cd39.pack size=341390173 disk=7e27833cbc6bd479fcc00ef1cbb9d6997fcfed999dbcf7092c4ebaeee073de76 recorded=7e27833cbc6bd479fcc00ef1cbb9d6997fcfed999dbcf7092c4ebaeee073de76 coordinator=7e27833cbc6bd479fcc00ef1cbb9d6997fcfed999dbcf7092c4ebaeee073de76
+OK   857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c.pack size=349080521 disk=9f882864103f91c5ef05ba6202260a81656d87bbb0e5c27375905451983aecd3 recorded=9f882864103f91c5ef05ba6202260a81656d87bbb0e5c27375905451983aecd3 coordinator=9f882864103f91c5ef05ba6202260a81656d87bbb0e5c27375905451983aecd3
+OK   85c8eeb276331a6efab6f084f8a14432d0968f05.pack size=338917580 disk=f538f29b4c87ba58aa0b5c048444da81f0cb731c4e77f24b2608031be8c83f01 recorded=f538f29b4c87ba58aa0b5c048444da81f0cb731c4e77f24b2608031be8c83f01 coordinator=f538f29b4c87ba58aa0b5c048444da81f0cb731c4e77f24b2608031be8c83f01
+OK   8f4ce044c5d7f539d58382bab3e2af63da42a769.pack size=341520508 disk=fd3b40fc6a51c0f4140bda1333bec9174f04488ab6ed3f0294bd3c6e36556b83 recorded=fd3b40fc6a51c0f4140bda1333bec9174f04488ab6ed3f0294bd3c6e36556b83 coordinator=fd3b40fc6a51c0f4140bda1333bec9174f04488ab6ed3f0294bd3c6e36556b83
+OK   9347f4ccdb5fe25fb092f423fd9ee5449e8431f4.pack size=267189355 disk=4028a196bc37b6e92f1ac6337d224aca76c0dea4fa130ac470a2f293fc35e19d recorded=4028a196bc37b6e92f1ac6337d224aca76c0dea4fa130ac470a2f293fc35e19d coordinator=4028a196bc37b6e92f1ac6337d224aca76c0dea4fa130ac470a2f293fc35e19d
+OK   a065ecb8563cac7a6c627d580b3a5281070c77fc.pack size=341313913 disk=c04787579eec2bb72ee5978b8f2d9a256c7137c56925e38c20446f0d1c049904 recorded=c04787579eec2bb72ee5978b8f2d9a256c7137c56925e38c20446f0d1c049904 coordinator=c04787579eec2bb72ee5978b8f2d9a256c7137c56925e38c20446f0d1c049904
+OK   a173542d983b76213095620fad1a5418346dc08a.pack size=349015301 disk=0717b06f411596ccb4f0daad080d3697576917aa0245761cb4be29c819b2b19e recorded=0717b06f411596ccb4f0daad080d3697576917aa0245761cb4be29c819b2b19e coordinator=0717b06f411596ccb4f0daad080d3697576917aa0245761cb4be29c819b2b19e
+OK   ab05727ba1868cb063a23b8b712e8b10597a321e.pack size=341274271 disk=1c86f0c1f96b18b4e8b244af242647ab8266414dc192ee0c6ddb400d490f2eab recorded=1c86f0c1f96b18b4e8b244af242647ab8266414dc192ee0c6ddb400d490f2eab coordinator=1c86f0c1f96b18b4e8b244af242647ab8266414dc192ee0c6ddb400d490f2eab
+OK   b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181.pack size=349382005 disk=77a7ec5cdde0ae168886e726b2673b0aa188711dfd56792ca4852c9475430031 recorded=77a7ec5cdde0ae168886e726b2673b0aa188711dfd56792ca4852c9475430031 coordinator=77a7ec5cdde0ae168886e726b2673b0aa188711dfd56792ca4852c9475430031
+OK   b4ee47a1b659844602736e6a9277070fa945a141.pack size=341353063 disk=6e25d1dc5675f674def12a6a3e4f3a94437d849c6920c71bdb2b4ddb0abc2503 recorded=6e25d1dc5675f674def12a6a3e4f3a94437d849c6920c71bdb2b4ddb0abc2503 coordinator=6e25d1dc5675f674def12a6a3e4f3a94437d849c6920c71bdb2b4ddb0abc2503
+OK   b9ce9bad66ed9a7fbc3ab03432b90ba5fa7b4167.pack size=349448825 disk=a0e290067b101971229278bc49c66685b51cb10166600adcd76ab3770de23c8f recorded=a0e290067b101971229278bc49c66685b51cb10166600adcd76ab3770de23c8f coordinator=a0e290067b101971229278bc49c66685b51cb10166600adcd76ab3770de23c8f
+OK   cea4583d9f3e842b810d9312878d518c7e075512.pack size=349001478 disk=caa53a7a1cff1c8a2bd9f673a5f7680f3210946d885bfdf59d86ed1a050c4f27 recorded=caa53a7a1cff1c8a2bd9f673a5f7680f3210946d885bfdf59d86ed1a050c4f27 coordinator=caa53a7a1cff1c8a2bd9f673a5f7680f3210946d885bfdf59d86ed1a050c4f27
+OK   ced9f6041e959751a98c8fa1582917b34a551d87.pack size=344480946 disk=1dc46b419b94871cd354b396feea21b14d45543c10960f92764aa53639b7e521 recorded=1dc46b419b94871cd354b396feea21b14d45543c10960f92764aa53639b7e521 coordinator=1dc46b419b94871cd354b396feea21b14d45543c10960f92764aa53639b7e521
+OK   d0088fef7c41aee8d2ada2215bf6cfc14e83af16.pack size=341327450 disk=936fbaa98e03cba4434eb6154280d993f1c4a757a7360f78a02b350533594f58 recorded=936fbaa98e03cba4434eb6154280d993f1c4a757a7360f78a02b350533594f58 coordinator=936fbaa98e03cba4434eb6154280d993f1c4a757a7360f78a02b350533594f58
+OK   e0d6124cc31eb464b1be3bc7b1f7cae6a876337c.pack size=338955896 disk=2d2dcf4344da2f0ce757b62b1658e58630a46705fb574989be4b7eccb6456a0a recorded=2d2dcf4344da2f0ce757b62b1658e58630a46705fb574989be4b7eccb6456a0a coordinator=2d2dcf4344da2f0ce757b62b1658e58630a46705fb574989be4b7eccb6456a0a
+OK   ef7468392bfa5146c54b16a95ee057f798cd72bc.pack size=338793810 disk=f74032f68391e9e6c51ef1aa9c3a2b0397b54528e4143a9b064714819735c819 recorded=f74032f68391e9e6c51ef1aa9c3a2b0397b54528e4143a9b064714819735c819 coordinator=f74032f68391e9e6c51ef1aa9c3a2b0397b54528e4143a9b064714819735c819
+OK   f19f2c97578138665d2d6c9f6fa22cc8532f36cb.pack size=344470003 disk=0ff6a102919eca236f3a4e072054da7f038280837efb2088516aa4a41daf91cd recorded=0ff6a102919eca236f3a4e072054da7f038280837efb2088516aa4a41daf91cd coordinator=0ff6a102919eca236f3a4e072054da7f038280837efb2088516aa4a41daf91cd
+OK   f214218acac6700092d45497b2a4fc6e9f9dfb99.pack size=349525547 disk=32bff1bc5080e85d756cd9f5c785d1a2a3ccbec4023b23a98aeb8706d4ab76d5 recorded=32bff1bc5080e85d756cd9f5c785d1a2a3ccbec4023b23a98aeb8706d4ab76d5 coordinator=32bff1bc5080e85d756cd9f5c785d1a2a3ccbec4023b23a98aeb8706d4ab76d5
+total bytes on disk: 13901526416
+== AC3: restore one real archive with cases.export
+OK   TASK-WF-issueSummaryR1-20261224-202257/T2 accepted: tree of the restored commit equals the recorded tree got=b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181 recorded=b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181
+OK   the restored repository has exactly one commit (commits=1, files checked out=59888)
+temporary folder removed: True
+== AC4: version-control status lists no file under private/
+OK   no status line under private/ (0 lines of 202)
+RESULT: all checks passed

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
