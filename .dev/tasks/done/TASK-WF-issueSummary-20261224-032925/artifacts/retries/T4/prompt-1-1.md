9305b162686f1949cf2edd5289da00a530b640d6
Review one task for spec compliance.

Task brief: ## Task 4: Freeze the inputs and write the run steps

Depends on: Task 3

Run `uv run python -I .dev/issues/1731/research/jevrun.py send --dry-run --data <data folder>` (M1) for both steps and all five candidate forms against the real data folder, then `freeze`. Write `.dev/issues/1731/research/RUNBOOK.md` with the exact commands of Task 5 and Task 6, the two environment variable names, and what to do on a stop (report it; rerun only by a person's decision).

Covers: REQ-1731001

Acceptance criteria:

- `research/freeze.json` exists, was written before any request (the ledger is absent or empty), and lists the forms, scorer, runner and data inputs.
- `./artifacts/t4-sizes.log` holds the dry-run sizes: checks, requests and estimated tokens for each candidate form and step, with no issue text.
- Each sample estimate is under 5 million tokens per form.

AC ids: T4.AC1 = bullet 1; T4.AC2 = bullet 2; T4.AC3 = bullet 3

(Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/TASK-WF-issueSummary-20261224-032925.md)
Global constraints: ## Constraints

- Coordinator direction, 2026-12-24, which narrows ./source.md: "This issue changes no file of issue 1728. Its result is one file with the winning request form (questions, criteria, entry text, order, limit) and the measured figures. The issue 1728 worker, who is building jev_trial.py now, puts the form in and updates the test that pins the wording."
- Coordinator direction, 2026-12-24: the present form is the four-copy form measured by the study of issue 1104. Its saved results are the reference; it is never sent again.
- There are 57 pair runs but 43 different pairs. Tune on the 43 pairs (sets `s0` and `holdout`). Sets `s1k` and `s10k` are never read: they are larger than the real issue list and hold issues of another repository.
- Those 43 pairs are only 31 different checks (one new issue against one issue list: 14 in `s0`, 17 in `holdout`). Send each check once and score all its pairs from it.
- Allowed files: `.dev/issues/1731/research/`, `tests/skills/test_issue_jev_forms*.py`, and this package. The folder `.dev/issues/1104/research/` and the raw data folder of that study (named in ./source.md, "Relevant files and systems") are read-only.
- Paid calls are run only by the coordinator. A task that needs one asks the coordinator with the exact command and waits for the answer. The executor never sends a request to Jev.
- Limits: at most 5 million Jev input tokens per form in the sample step and 40 million in all. No made-up issues, nothing above the real issue list, no retry loop, stop on HTTP 402 or a rate limit.
- No large-model call of any kind, and no GLM model anywhere. Only the saved rulings are used.
- Issue text, raw replies and per-issue scores stay in `.dev/issues/1731/research/data/`, which ignores itself in git. Only counts and totals go into tracked files.
- The Jev address and key are read from the environment variables `JEV_API_URL` and `JEV_API_KEY`. Neither value is printed, logged or written anywhere.
- Results on these pairs are tuning results, never proof of accuracy on new filings.
- Coordinator direction, 2026-12-24, which replaces the winner rule the issue was filed with (reason given: "Jev costs a few cents a filing, the larger model that reads Jev's list is the real cost"): "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."
Start sha: 9305b162686f1949cf2edd5289da00a530b640d6
Diff against the start snapshot: 
diff --git a/.dev/issues/1731/research/RUNBOOK.md b/.dev/issues/1731/research/RUNBOOK.md
new file mode 100644
index 000000000..17fcd697c
--- /dev/null
+++ b/.dev/issues/1731/research/RUNBOOK.md
@@ -0,0 +1,63 @@
+# Run steps of the issue 1731 study
+
+## In plain words
+
+Background: these commands try five ways (letters B to F) of asking Jev about duplicate issues, and compare them with the present way (letter A), whose results are already saved.
+What each answer does: No answer needed. The coordinator runs the paid commands below; nobody else does.
+Risks: each `send` without `--dry-run` spends Jev tokens. A stopped send can pay again for the unsaved check when it is run again.
+
+## Before the first command
+
+- Run from the root of the checkout of issue 1731 (`/home/coder/workspaces/worktrees/IronClaude/issue-1731`).
+- Set the two environment variables `JEV_API_URL` and `JEV_API_KEY`. Never print or write their values.
+- The study's data folder, used by every command:
+  `DATA=/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/issues/1104/research/data`
+- The inputs are frozen in `freeze.json` next to this file. A `send` or `score` refuses when a frozen file has changed.
+
+Sizes below are dry-run estimates (request bytes divided by 3.5), not reported usage. A *check* is one new issue against one issue list; there are 31.
+
+## Task 5: one check first, then the sample step
+
+1. One check, all five forms (12 requests, about 214,000 tokens):
+
+   ```bash
+   uv run python -I .dev/issues/1731/research/jevrun.py send --step sample --forms BCDEF --first 1 --data "$DATA"
+   uv run python -I .dev/issues/1731/research/jevrun.py score --data "$DATA"
+   ```
+
+   This can change which forms are worth sampling, and whether one or two forms can fit on the full list inside 40 million tokens. In the output, `sample <letter>: ... tokens=` is the measured figure and `projected <letter>:` is the projection for the whole sample step and the full list. Leave out of step 2 any form whose projected sample passes 5,000,000.
+
+2. The other 30 checks (at most 396 requests, about 6.7 million tokens in all; the largest form, D, about 1.8 million):
+
+   ```bash
+   uv run python -I .dev/issues/1731/research/jevrun.py send --step sample --forms BCDEF --data "$DATA"
+   uv run python -I .dev/issues/1731/research/jevrun.py score --data "$DATA"
+   ```
+
+   `advance=[...]` names the one or two forms that go to the full list. An empty list with `winner=A` means the present form stays and nothing more is sent. Read `advance=` from this run: a `score` after a full-list send counts that send as spent and can print a shorter list.
+
+## Task 6: the full list
+
+Send only the letters that `advance=` named (at most two; per form about 9.5 to 15.2 million tokens, about 525 requests, D twice as many):
+
+```bash
+uv run python -I .dev/issues/1731/research/jevrun.py send --step full --forms <letters> --data "$DATA"
+uv run python -I .dev/issues/1731/research/jevrun.py score --data "$DATA"
+```
+
+This decides which form, if any, replaces the present one: `winner=` in the output.
+
+Add `--dry-run` to any `send` to see its size; a dry run sends nothing.
+
+## On a stop
+
+- A line starting `STOP:` ends the run. Report it as written. Do not run the command again unless a person decides to.
+- Exit code 2: nothing was sent. Exit code 1: the run stopped part way; the checks already saved are kept.
+- A rerun sends every check that is not saved, and sends an unsaved check again from its first request.
+- Limits: 5 million tokens per form in the sample step, 40 million in all. The runner refuses a send, or stops before a wave of 8 requests, that would pass one.
+- The runner also refuses a whole send when a new issue's text looks like it holds a secret. None of the 31 does today.
+- A fault in the runner: report it. Only the coordinator may order `freeze --again --data "$DATA"`, which keeps the old freeze file under a numbered name and the spent total; checks saved before it are sent again.
+
+## If form E wins
+
+Form E reads code fences with the `markdown-it-py` package. The trial script of issue 1728 uses the standard library only and cannot copy that rule, so say so in the result.
diff --git a/.dev/issues/1731/research/freeze.json b/.dev/issues/1731/research/freeze.json
new file mode 100644
index 000000000..7f7fd4c68
--- /dev/null
+++ b/.dev/issues/1731/research/freeze.json
@@ -0,0 +1,187 @@
+{
+ "number": 1,
+ "files": {
+  "comment_scan.py": "2ae110576eecdc2d299df90e9715e0fc143386562e1afbb9437aa037a922b492",
+  "data/cases/holdout/p1104-963/case.json": "a88e00425914ff77b0519a546b942cf59dc8bd7ecb99e1fd24ebe36f844aa2fb",
+  "data/cases/holdout/p1104-963/description.md": "9af25b6585426e6d6a45b364c16cc289ed3910e60dbdcd424fe96bef1aae5cea",
+  "data/cases/holdout/p1104-971/case.json": "03b39abe849a4f19b05228b10e1d68487b5b4ae1533cff2be3f7ab03e08e7ce3",
+  "data/cases/holdout/p1104-971/description.md": "9af25b6585426e6d6a45b364c16cc289ed3910e60dbdcd424fe96bef1aae5cea",
+  "data/cases/holdout/p1263-716/case.json": "e5e401d3d583918650812035f250699b6259cd75afb832593c3549c96e55bce3",
+  "data/cases/holdout/p1263-716/description.md": "fc097429bdbdf4ac4bf038b95c715be8831b2a83f4130060239735cb3eb6bbec",
+  "data/cases/holdout/p1468-1384/case.json": "cb6a003dcb0cd1054be2d449a5998a026f5ebe2eb44bf882adc51a50cd03e946",
+  "data/cases/holdout/p1468-1384/description.md": "d13435938f5474cc2c6471610fe44d2a41bdb510c2244cd085a6b3f92e17fff2",
+  "data/cases/holdout/p1468-1387/case.json": "f3ec79f4644043a492ec4fde747c91cb4bbbdbb77aa78f3b39c47bea6ae4b79f",
+  "data/cases/holdout/p1468-1387/description.md": "d13435938f5474cc2c6471610fe44d2a41bdb510c2244cd085a6b3f92e17fff2",
+  "data/cases/holdout/p1468-429/case.json": "5bdd82bf5e1bc2eef98b3d13a7ccb17124bdc0f6a257db31a7c3b0d6dc0286bc",
+  "data/cases/holdout/p1468-429/description.md": "d13435938f5474cc2c6471610fe44d2a41bdb510c2244cd085a6b3f92e17fff2",
+  "data/cases/holdout/p1469-1269/case.json": "b15568cbe9736a3bd81a04420e069e9c5a0472435b2d232304632a2f905664d1",
+  "data/cases/holdout/p1469-1269/description.md": "df7c5d72f47dea3071f3492e6379554e9f52aa039a78517efdbf7fab36f9bc4b",
+  "data/cases/holdout/p1470-1321/case.json": "9d588d0421d7359a77edfeb8e070a73e1b9c7734cdbea7f6bed1540dc6a23a73",
+  "data/cases/holdout/p1470-1321/description.md": "ecb153365c2e69acba15aafe8fabb0ef386b95ec75db3b5de7e529fee4e78093",
+  "data/cases/holdout/p1470-1387/case.json": "13243ac3b2bf0cc5223991d8ec5579948adf6e4497ee1137c0d0c413e694fe3e",
+  "data/cases/holdout/p1470-1387/description.md": "ecb153365c2e69acba15aafe8fabb0ef386b95ec75db3b5de7e529fee4e78093",
+  "data/cases/holdout/p1474-1387/case.json": "0fc50fcc8fd03ebb91cf3559f031d7cfa0840cf6531e147807462dabe5a08f09",
+  "data/cases/holdout/p1474-1387/description.md": "09a5ebbcdbee37980457a872855ebf8193ccef08a1f0d805b628c8f53f56494b",
+  "data/cases/holdout/p1476-1384/case.json": "60b8dff4791b21cfe165555c7b2020cd0469fee6cbe4a1e90dca5880d27fa4cf",
+  "data/cases/holdout/p1476-1384/description.md": "3c3e9dc03926496720fc5f778d7c7ff0def365371f055d3493fac08061b85430",
+  "data/cases/holdout/p1478-1384/case.json": "756ad5427447d8ca1041dff51ad567441c792894b248c5a90c5fc1c47afa5dd5",
+  "data/cases/holdout/p1478-1384/description.md": "ec65664c15a63a35b7862403860d859e2a0c0304d11562be0dceaf8e2e902968",
+  "data/cases/holdout/p1478-429/case.json": "29ba7a0098f37a31ec6ccbf73cf4f9f9edbf2cb19c81cc84375719a52ccaf2ac",
+  "data/cases/holdout/p1478-429/description.md": "ec65664c15a63a35b7862403860d859e2a0c0304d11562be0dceaf8e2e902968",
+  "data/cases/holdout/p1479-1384/case.json": "5e4c38afcb325081987e4cf584b447053c8e7a9e279a6b3e19c8bd8e2dc3e190",
+  "data/cases/holdout/p1479-1384/description.md": "d87ab2a4ad3bfd7129d9ab60c9803f0f70632f55435f14820973723099183407",
+  "data/cases/holdout/p1479-429/case.json": "b7eab4b849bac4ce8e75bc89aa8cd39f7afa4160133a73e42fb05bab1b6550c1",
+  "data/cases/holdout/p1479-429/description.md": "d87ab2a4ad3bfd7129d9ab60c9803f0f70632f55435f14820973723099183407",
+  "data/cases/holdout/p1560-773/case.json": "314f99115bf66ba4d8a306d3f238f01efcfe3ceb36178d1e42f2ea095f8dae77",
+  "data/cases/holdout/p1560-773/description.md": "cbda9078b1f2dc98259c5066a5ea8a00ef9beac9f2736a3b69dc50231d941493",
+  "data/cases/holdout/p1593-1347/case.json": "cc644313cad7986620f5ee5784b4a0e6165db3eaa0a284cceda90f06c4a06cf6",
+  "data/cases/holdout/p1593-1347/description.md": "af0b6c57afbc68d3e5276bb6256c6f5e661c37b993a03d86308e29b3f755fa9a",
+  "data/cases/holdout/p1593-771/case.json": "f5bca718a3962807a49d6e2519cc8a3d15733d81fcfcbf89c3cd27113cb3a08d",
+  "data/cases/holdout/p1593-771/description.md": "af0b6c57afbc68d3e5276bb6256c6f5e661c37b993a03d86308e29b3f755fa9a",
+  "data/cases/holdout/p1620-980/case.json": "e67e8f81c491a02033e934bed7b589b61459c59995e88e7977dae9b731acb232",
+  "data/cases/holdout/p1620-980/description.md": "258c4bdd258e5644816c3e10426f670ab382cee36ed8e40dadfcb6a68f4bcda1",
+  "data/cases/holdout/p1623-1140/case.json": "c32d8aca4a436e644dd5c888dac3362841346f78ea2f64b5cbc18716c0239a1a",
+  "data/cases/holdout/p1623-1140/description.md": "d884600bb110528bbd43518d94d63afd42148f7db4017ddba3ad97ed3b9c539c",
+  "data/cases/holdout/p1623-716/case.json": "7d29fb1c4cd11bbfcc6f819f7b4368f14e15a00ad26dc344dc44d47864aba634",
+  "data/cases/holdout/p1623-716/description.md": "d884600bb110528bbd43518d94d63afd42148f7db4017ddba3ad97ed3b9c539c",
+  "data/cases/holdout/p1623-793/case.json": "c333af96d5ffb8deb1c0a9914b4d6bb48a21148f4a0c63b9d248d6a599bf2b77",
+  "data/cases/holdout/p1623-793/description.md": "d884600bb110528bbd43518d94d63afd42148f7db4017ddba3ad97ed3b9c539c",
+  "data/cases/holdout/p1623-919/case.json": "f708383c664b5486250e6da69ffde98eff517f7c81025cfd4ba2976caec4c9a0",
+  "data/cases/holdout/p1623-919/description.md": "d884600bb110528bbd43518d94d63afd42148f7db4017ddba3ad97ed3b9c539c",
+  "data/cases/holdout/p1628-468/case.json": "1f4d736eb95662976931dbececcc683b67264c1c0db0760630f6e5b94a7641cb",
+  "data/cases/holdout/p1628-468/description.md": "a2cdd96382fb19032589e6028c78f250510e6401e2d34fd9921f2816404d3e0f",
+  "data/cases/holdout/p1628-989/case.json": "6ec5c7de1be3d28680e15282387c12554c46806092093ba560dff22de27c3791",
+  "data/cases/holdout/p1628-989/description.md": "a2cdd96382fb19032589e6028c78f250510e6401e2d34fd9921f2816404d3e0f",
+  "data/cases/holdout/p1633-721/case.json": "a14468e2e47cf9e5ea2e55abfdf4a11ba15607be9b32ef47649622db73ecb88c",
+  "data/cases/holdout/p1633-721/description.md": "5792cbff18882f622cfc22b13ec3a3454226962cc6ffac755905171989d37558",
+  "data/cases/holdout/p1633-923/case.json": "fc6ee28740589cda648e52cf81b3420275d91cecb916934a69b56ce637ac8e7d",
+  "data/cases/holdout/p1633-923/description.md": "5792cbff18882f622cfc22b13ec3a3454226962cc6ffac755905171989d37558",
+  "data/cases/holdout/p1634-721/case.json": "269c0418b9b5b1a47308aec8819bd02ca5409c92da211b8e07489170b9be0476",
+  "data/cases/holdout/p1634-721/description.md": "72608eaaf150eb1f69363ef8210be67eb335e4ae872fa9908dbfc6e1ac7bdc06",
+  "data/cases/holdout/p1675-1140/case.json": "b68969212c736742ddf8933ab25f530a9b9534c74ab857c60a12a02184018102",
+  "data/cases/holdout/p1675-1140/description.md": "00b6d8ea56512a6aff9b93f95148f9059508c4dd199e6163f512b516c5c2e551",
+  "data/cases/s0/p1030-771/case.json": "ec7a5b8a11b77ba0805a80feef1f9fd97e65f88473d56ebda2008cbe2ee60070",
+  "data/cases/s0/p1030-771/description.md": "42320866cbe3b124a96b59839e51bb236cad9651a0bc7a124590888fe04203e6",
+  "data/cases/s0/p444-339/case.json": "176487bc7376ed707b6dc4ce1a47d0184437d614a90346c97c9944c2a57ca489",
+  "data/cases/s0/p444-339/description.md": "bc3a3cfb63e5f354942a502085b349c167329488e7d0bbd354189cceeb675d21",
+  "data/cases/s0/p600-263/case.json": "da6a2c7e7e428e5fc8b7edb8654c8b86e3ad22506042c27783297fa6d6711694",
+  "data/cases/s0/p600-263/description.md": "7e4c73abab9a35caba345088f0eb81c1af11f92d9a2b12157c57df5749829ba6",
+  "data/cases/s0/p601-263/case.json": "f7f441a5d33abd8bee2a8c0ffb7dd36013d266eb68f6b25122e2d3e1ee21380b",
+  "data/cases/s0/p601-263/description.md": "9bce86c3c516864220be1013395a1c4a32befb60de913e480d981b7ecee1c1f3",
+  "data/cases/s0/p687-668/case.json": "7abd340b38faf6f19af163bf183e80b66a8b25769cca3c4a5fab8b65a180e6c1",
+  "data/cases/s0/p687-668/description.md": "2196cf7269f635b03314b4f865db02a3b6d40691d4104637573de0ecb3a34679",
+  "data/cases/s0/p723-702/case.json": "fd17b21e3ce1956fd24dce472299e5bcfdc8fd5e3b6f258a23f6c931648a9234",
+  "data/cases/s0/p723-702/description.md": "09a3e6f9fdff3f83d278b19785aab37e71d4f9d4975966b7e6adeb293acb2d9f",
+  "data/cases/s0/p771-716/case.json": "753ed896ef6b9ce7b552fe845fe7a84bbb84d2beb130a5e003221d641d6bf4da",
+  "data/cases/s0/p771-716/description.md": "81c8bea58e358b1ef1ef9d31f141277cf539d669782010591b9f3d9990842a03",
+  "data/cases/s0/p891-772/case.json": "5a21c5078663fce3a57786979be5d767483289a59d7eae7615c82fd8d841f8f2",
+  "data/cases/s0/p891-772/description.md": "c95acaaefd4b2f81e70c4da7952b874440b0a5a3f9bef2f3597937c7f473df0e",
+  "data/cases/s0/p918-816/case.json": "5dd27dacd087f791e6cd4de89b9fef1881f119e63165e64bc7021fcd907971fe",
+  "data/cases/s0/p918-816/description.md": "60a17da5273c81e210504edd372e41d1cc90a11d2a9dc5b589544e0783276ab1",
+  "data/cases/s0/p921-923/case.json": "754fc5fcb69f7443701eac43f5f239558df0f4f789c479f8b55ecc302968c152",
+  "data/cases/s0/p921-923/description.md": "4251fc7272f290d1265f7ad9bac11957343a53f96df428a67a452247b476f0b2",
+  "data/cases/s0/p923-520/case.json": "04a093f09125aefc786efa2d18b343990d14bc57cb94e4cba31822fe7bffc5ce",
+  "data/cases/s0/p923-520/description.md": "dd75690080817a45073c795c937f15b4c38403c3577cfb60e09f732cfd388313",
+  "data/cases/s0/p975-923/case.json": "4647cee747090c59a3d9b42312300585ab2694561819b9837b870119f018ddb6",
+  "data/cases/s0/p975-923/description.md": "720a2ba6ed969d199222d9cf0a2ab87d84c4708d7558fd8376d96e2528f1f29c",
+  "data/cases/s0/p991-975/case.json": "37b26148b083857c0a7b119110b085857b50b5b1610a9c77401cd0d6431b4ba0",
+  "data/cases/s0/p991-975/description.md": "98b61860b7085f06a032161fe774396bf3424ab82abe2aa38b6111b80bdd8023",
+  "data/cases/s0/p992-487/case.json": "fe9a987468038640903b4f98998f1e4dcc85529a5e9cadacc0fbd3d3a1d37bc0",
+  "data/cases/s0/p992-487/description.md": "e12a3b7b2772c6bd2889b3e52b49a13ae3795599867e30fb33d5edd33ab7cb9f",
+  "data/pools/s0.json": "2c8ca696e3169e7b906d33e00d640968c98f3f040ddb1193dd5ac19b5e572944",
+  "data/pools/today.json": "984bae15faa290a36f69b0a1c180508a76e45ec535104ca8a9261071cf855285",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1104-963.json": "5d5479569af09326fbe6ede90b8987a7dc9daff93bb279873ce76fc8ccc27754",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1104-971.json": "99ea27cc63c879c8705f56301ac83704dc17435db8cdfd18afb1a2ae565e8f6b",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1263-716.json": "184d5549a52eb8a19af62e0f5cdf8c41c901990e5ffd00cfc7127cd8162aba6d",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1468-1384.json": "f5f50c2bd51ad7ba4f2a935d51dca01185b6ed76834f9fe380379003d2d6883f",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1468-1387.json": "293ecdbde425b197efc7a82975872f4728e5fdf9b788fe41475f2c5e6b457ec2",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1468-429.json": "d5cc91bc445c7ea78c3aa1ca36bbff4bc0c21bbda759d8e22c3b78dc26cecba6",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1469-1269.json": "36614cc8443fcf810855691d1ced4cd948e580d388bdfdc7cd61d6449c254a63",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1470-1321.json": "40c973664597e395522605f1de254cabd2bccc4ffd01daf3f14bb2bbab7df7df",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1470-1387.json": "4a2b201fc3f7eb613314b24539a2452550d22afaaeffad6895ce6ea8f6b1736b",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1474-1387.json": "1146641cfd5edb78b1869a04fc411e13fcafa9e2a82b2cf8d6b746c8a2a2c508",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1476-1384.json": "23bbc8705290bdba8de547616b2e7b972ad2b31307b4dcef35a13d399f55193f",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1478-1384.json": "c68053bc226c1e403d8b8e172f097de41734ae6802e41ec9e9ff5c5698b3b529",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1478-429.json": "90e2044259c37a32d63c961acb9490850b9f0e6b9498b3dde8b9bdd40d551762",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1479-1384.json": "84c39483c6979b7646fbb1538bf6709d9f9d6e735a78d886eacdf416be5e7ded",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1479-429.json": "7d1704e1e0ff04c81347a7a27d2ca065e9dcf9ffc719aee65499524521c4f0e3",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1560-773.json": "70f626113a7acddedd5ebf2969147259603de42b5b5dc5b4e34da3048b2dbe2d",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1593-1347.json": "ce30e3b4911899659d9bb9c64b2c15bbf71ce01395b9ff94b482896b65c76536",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1593-771.json": "213e5023d99dbb701e6410166d97e50a81a25061542f720c88b66477c6da8514",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1620-980.json": "1171e1077a8c5eeb41ffc456682b0407f80eef08dd2b96c6cb938d1eed5b2746",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1623-1140.json": "286a44befa92beb1b8391267ad8b7616bd3d508bbbc218bb30b4f13c0b6cdea5",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1623-716.json": "186e638b6c7d91a7bec64636429a6280e969da5c8407d079113649d292023e76",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1623-793.json": "6870e0ab16c40be0cdd66385090e9ae4933e1b05a601deefef433142954c2e78",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1623-919.json": "e8ec13e8b9975f9d88a675f89031235bd99fd555867b2f0f661c9f2b2ac36643",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1628-468.json": "b69f0d946348ce966c3322d773ca8d1ba08fed82adf37c4934d66fb553cb47dc",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1628-989.json": "16ae4699a6c77dfa7eb8f3527975761ab22725c72994ca0fe0b026b408323807",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1633-721.json": "4a843f6459ff50b085d4b2fafba1339468b0cbf524703dd315704e6c781ea0ed",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1633-923.json": "323ca71e436fccb1265daf685e80bc7605fbf05abdca059348c21b4988f9ca78",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1634-721.json": "9d416518c346ce004daf8bbade5b149e7e4d9b48c72c5c5cb8b7b558eb3d031e",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/holdout/p1675-1140.json": "a1ca162af33723fb07f1c64f068b037e259ddbcba900ad015c134401a8e5f71f",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p1030-771.json": "208664b2f274b876428e16e1eaefb4f295836d30360bf146a4b2363e0f93d660",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p444-339.json": "1273320abcbde76702fe9860aa644a00bfa9b5ca515c4aecd6d0eefc63383826",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p600-263.json": "67f93df4ae0f067fb1ef9fbe0b9f67dad319ace40219c21daa9614eb4c10afd3",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p601-263.json": "544d0af802e0e36376bab48804e7080d99922c3f82504d267499efacb17977ab",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p687-668.json": "8e88fd49e4b68492cf28dff737979ad1876dd3047f043ee27b07c726288e84ab",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p723-702.json": "19a2590a91850caf51743ce5b4c26f1581b803a9c9f9f6f95e6b6da82ac14e1d",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p771-716.json": "a14f5a03fb52046269db187583fc85d0dfec256101d28d8d703e5919c877080f",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p891-772.json": "35e8dbd568a991a7c2b73716d818be19b03c89e945c517deb81fb31a8ebc472f",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p918-816.json": "9b56edad4f0c6587e6b4eb4830a16acd08e4472e569bf3595414e29e49ea79c8",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p921-923.json": "e2f51e1918a663a6848ba56348e51c07afc3244996fb22d985af70a126a7db6b",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p923-520.json": "61f267a9574ee96e3b2ea6af70be252f148f91a0e92f119a886351706d82e655",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p975-923.json": "fd62d7e307f0510aea6dab842b49306d95e01c9157127ed89d43e8c83d81906a",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p991-975.json": "826b05c7e3f0ee47ec276e6919efc2324fe6612088bccac0c19566acb52d4646",
+  "data/records/20261223T190601Z-1c0c58ea/baseline/s0/p992-487.json": "eb888d604f35734fc6187645ea1a050286cac0d62b1309efd558ea5655dc73e9",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1104-963.json": "920eec339e70d784fe2ac1d72be5d35ebdd8569c3bcd2863f45d162034a85a92",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1104-971.json": "14fc7ed944951f086fd7b55ffa97341836cfdd4550f367db3e09cacd90ad49dc",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1263-716.json": "f1e0c095f26020cb829a07459c07c8f6926f646d5ff9230224a8514514f00ad2",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1468-1384.json": "ee37a3714cf2fe3d0147edb78c05d00de9eab21f5f7223dcd830d40a9796d964",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1468-1387.json": "5d1bec0211acf8abe22672c88f793f20c6648ca633df8990e0bfd15d016999a4",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1468-429.json": "85b250d70123e698db90205ef29e476701ae522b15635cfe6897663a3fdca982",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1469-1269.json": "940607051200e114d3f790aae60386fe0ecd088fb9ffa87956f763adb318c5b9",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1470-1321.json": "07257653e0a297138a415f1105cac6e695fdbe9afb6704340d910be5338f274d",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1470-1387.json": "2c3bf2ac817cf1242d3fa2d34562b7bf74f58853f6da9254646ba0cfa989b6f0",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1474-1387.json": "beb41f2c369eb6a5d934ea81583027579dc970455c3dd32f902436531e157ca3",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1476-1384.json": "28f00bc57b0037c181512071cce6db5b8450d3b7927cff47f85e9de3ee8adfe9",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1478-1384.json": "b4b9e974424e7c2c929d682eaa5f71c2732c95608ef93cd2f3d1039bb515ec58",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1478-429.json": "42c5c1b13c78b5eafc4a63135a8c687faf2fb9b10745846d3fa6c3d0576f6fd5",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1479-1384.json": "284a031715fb437cb2e2dc7af290df5b400ae33df05bc81986b3d6f1c470fbcd",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1479-429.json": "9dc2b7b674cecd72e7acc15289b4e44de3a21d0bf2d8d259c6565db97da3cc06",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1560-773.json": "7e367b749d1e666f15165159a7b202310fd1d78c65de96d5ec76bd80f8a0bff2",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1593-1347.json": "3c99f98f0efba67cbcafe8bd5d382bf431bfabba3f03cdbf5cf6a93abc9b5157",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1593-771.json": "7118bffb658212fdb97edb7c593db90b39f4c74abd00016f48b5a0b09f93e427",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1620-980.json": "235e17277097d7bc21c84c2de7603bfb4c2694340593191c0f04ca175ccd9e7c",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1623-1140.json": "cb5003f3bafe61b6ec577035bee731dced0b0261542ab9b6148a2ee282ef32fa",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1623-716.json": "b9dae6be84c5e54c21efdf8c8162a3c16be043b49502136f37ade957a156c122",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1623-793.json": "fa29f4ce4d34d1115820914a38e9d01e8495a264ae9516ebb9871e9fbb1f06f8",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1623-919.json": "640fb72acd9706c4921826b239f2f4b7352b99893a80d71e2527ee495f8cb526",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1628-468.json": "649d008f1d11b1b6838ed9d02d285f53e077c223f572af99a84f8c0ff53aa818",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1628-989.json": "c4bfc1a0cfd7fce2413b6eef09325366f0315a4706809f8247611d411056b59c",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1633-721.json": "27db6639c4ee4da9b52ae2410ce4bffbc0769433d775a3ef69100485d82af3a5",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1633-923.json": "d4d0106a8bfc485c4d2db7c28f6007f641bc26bbdd3c2e8a55851c9247d30d3d",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1634-721.json": "92fc946335cca3b10e9f9449b01d2e4906a3b613360b0db210bc6ea7456f53a2",
+  "data/records/20261223T190601Z-1c0c58ea/jev/holdout/p1675-1140.json": "9fe5c2da8d2deaf76c999df3f20137c50a2359d58058c496c58bdaa918984395",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p1030-771.json": "bf17590a44ceb0944e39cc4f61431415292b3b305157fbab54068819dfe4feba",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p444-339.json": "baa3201472ee97ab3bdfd1ba55ef76f36219c54da5816ef1df9d21de64213bdb",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p600-263.json": "a9ef1cd147a5c2ec179f1e5b75d75405618a0d5dd50cf46038fbea155e64a1be",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p601-263.json": "de637a1b51dfa5238d8b03d4f0a14807386f82b20b04c6a093813769f92919d3",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p687-668.json": "e4f3be72e3f48e5fe43a7119ede5d6fa6325e33b2ee82cc134d134b5af379349",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p723-702.json": "d0265fed981fdc869fee45863d63fd0a60b5e194f74d7b0ae65f9eca2ff10237",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p771-716.json": "aa9d696efd00d8e185fa0b8446bf0c221af80a93896938fb86f3c47e841d8e9f",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p891-772.json": "afa6f90e771736bbf5c17a42c2eebb927daeb25317ac882195a84d784212ac40",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p918-816.json": "b675e2d3904386b251bad4ed3dcbd9420f63307cdc3339fbb1b1ee0e2ead56df",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p921-923.json": "13269328f94ce834bf8e57400b1be7c8cfdc799279d80bd912de35c8c06231c5",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p923-520.json": "0e3b03bd78711aad5e5affaab3fa01956fcf7dd2fd3c4d48a332356fd0634360",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p975-923.json": "529966e00cdc282c32e265fb693f972e04a40efd2d5b42a6f06310e55a180df1",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p991-975.json": "de1b8eae8502e5fc6c0d3022833f3e89ba2b35359c7bc4fd0a0000e2c5a2041a",
+  "data/records/20261223T190601Z-1c0c58ea/jev/s0/p992-487.json": "25c396639a6098edce893191fa901149fc356f95e9a58ac4ece2e628e96ad445",
+  "fetch_candidates.py": "d1ee8e75ad77ea0fbac0e2c522a755bb7bbb3aedeec8a6853135e72dccfabb3f",
+  "jevforms.py": "eade16ee5ce4983cbcfeb021eaecd6b77b2a88f35edeac69382755460d5e66ab",
+  "jevrun.py": "be04688e4df6e95835540999a3695ef698381755d8ba42836649e6225d99a4ed",
+  "jevscore.py": "eb964d56df92ba8f4aa083ce86e0df15e5af962c666a3e974351acb821b02edf",
+  "manifest.json": "9cc0d5c0ee592b9ecc61318a3d2d275829fd33825e1cce3370bedc8c8f42affb",
+  "markdown-it-py": "4.4.0",
+  "run.py": "43ece39f02a37f2f1270c89b26679aedacf584a58eeeb0c850561f1b19a8781c"
+ }
+}
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t4-sizes.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t4-sizes.log
new file mode 100644
index 000000000..0361948f1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t4-sizes.log
@@ -0,0 +1,27 @@
+$ jevrun.py send --step sample --forms BCDEF --dry-run
+form B: checks=31 requests=68 estimated_tokens=1351893
+form C: checks=31 requests=68 estimated_tokens=1135680
+form D: checks=31 requests=136 estimated_tokens=1814694
+form E: checks=31 requests=68 estimated_tokens=1395141
+form F: checks=31 requests=68 estimated_tokens=1226184
+step=sample forms=BCDEF checks=31 requests=408 estimated_tokens=6923592
+decision this can change: which one or two forms go to the full list
+exit=0
+$ jevrun.py send --step full --forms BCDEF --dry-run
+form B: checks=31 requests=525 estimated_tokens=11299062
+form C: checks=31 requests=525 estimated_tokens=9490261
+form D: checks=31 requests=1050 estimated_tokens=15160169
+form E: checks=31 requests=525 estimated_tokens=11644298
+form F: checks=31 requests=525 estimated_tokens=10247585
+step=full forms=BCDEF checks=31 requests=3150 estimated_tokens=57841375
+decision this can change: which form, if any, replaces the present one
+exit=0
+$ jevrun.py send --step sample --first 1 --forms BCDEF --dry-run
+form B: checks=1 requests=2 estimated_tokens=41797
+form C: checks=1 requests=2 estimated_tokens=35122
+form D: checks=1 requests=4 estimated_tokens=56144
+form E: checks=1 requests=2 estimated_tokens=43160
+form F: checks=1 requests=2 estimated_tokens=37910
+step=sample forms=BCDEF checks=1 requests=12 estimated_tokens=214133
+decision this can change: which forms are worth sampling, and whether one or two forms can fit on the full list inside 40 million tokens
+exit=0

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
