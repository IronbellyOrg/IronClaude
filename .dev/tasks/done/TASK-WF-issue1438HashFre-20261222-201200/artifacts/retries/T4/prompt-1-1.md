dbed75a3848489a7b339104e5d33183f3db7bff3
Review one task for spec compliance.

Task brief: ## Task 4: Author the case set

Depends on: Task 2

Create `tests/review/grader_eval/cases.json` (schema `grader-eval-cases/1`) and the first version of `tests/review/test_grader_evaluation.py`. Items: the 8 real claims of `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl` (kept with their ids R3-1 to R3-8 and no expected label, because that fixture holds no blocking truth) and at least 28 authored claims, each with `quote`, `span`, `outcome`, `evidence`, an `expected` label (`blocking` or `minor`) and a `why` field naming the rubric clause (B1, B2, B3 or the MINOR list in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). Read that rubric and `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` (8 canaries, 4 blocking and 4 minor) before authoring. The file also holds the batch list: at least 6 batches of at most 6 claims, each with one blocking and one minor canary chosen by a fixed rule that is written in the file. The real-claim ids of the batches partition the case items: every item is in exactly one batch, and the canaries are outside the item denominator. No claim text is copied from the issue text.

Acceptance criteria:
T4.AC1: `tests/review/grader_eval/cases.json` holds at least 36 distinct claim items, at least 14 authored `blocking` and 14 authored `minor`, and at least 6 batches that each hold at most 6 claims and the canary pair.
T4.AC2: `tests/review/test_grader_evaluation.py` loads the file and checks the counts, id uniqueness, label values, batch shape, that every authored item names a rubric clause, and that the batches cover every item exactly once; a test with an item left out and one with an item repeated each fails the check.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: dbed75a3848489a7b339104e5d33183f3db7bff3
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t4-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t4-test.log
new file mode 100644
index 000000000..0b80d436b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t4-test.log
@@ -0,0 +1,6 @@
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 12 passed, 1 warning in 0.09s =========================
+1 file already formatted
+All checks passed!
diff --git a/tests/review/grader_eval/cases.json b/tests/review/grader_eval/cases.json
new file mode 100644
index 000000000..d2630b383
--- /dev/null
+++ b/tests/review/grader_eval/cases.json
@@ -0,0 +1,666 @@
+{
+  "schema": "grader-eval-cases/1",
+  "grading_task": "stop-rule claim grader (blind blocking-or-minor grading under src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md)",
+  "labels": "expected is an authored label used only to balance and validate the cases; the 8 real claims of tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl carry no label. The quality reference of the study is the Opus majority verdict.",
+  "batch_rule": "Batch n (1 to 6) holds six items and one blocking and one minor canary. The canary pair is the true canary and the false canary of index (n-1) mod 4 in the order that stoprule.py load_canaries returns them from refs/canaries.json (four blocking canaries first in file order, four minor canaries in file order). The eight slots C1 to C8 are the six claims in item order (authored blocking, authored minor, real), then the true canary, then the false canary, rotated left by (3 x (n-1)) mod 8 positions. Every item is in exactly one batch; canaries are outside the item denominator.",
+  "items": [
+    {
+      "id": "A01",
+      "source": "authored",
+      "quote": "Section 3: a ticket is refundable until the ferry departs. Section 7: a ticket is non-refundable once it has been printed.",
+      "span": "non-refundable once it has been printed",
+      "outcome": "A refund-desk implementer cannot satisfy both sections for a printed ticket whose ferry has not yet departed: the refund is either owed or refused.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "both sentences appear in the Harborline ticketing spec, sections 3 and 7"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3a contradiction between two quoted texts"
+    },
+    {
+      "id": "A02",
+      "source": "authored",
+      "quote": "The nightly report job starts at 02:00 UTC and must finish before the backup window opens at 01:30 UTC.",
+      "span": "finish before the backup window opens at 01:30 UTC",
+      "outcome": "A scheduler engineer cannot meet both sentences: a job that starts at 02:00 cannot finish before 01:30 of the same night, so the check can never be satisfied.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the backup window opens at 01:30 UTC in the operations calendar"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3a contradiction between two quoted texts (impossible timeline)"
+    },
+    {
+      "id": "A03",
+      "source": "authored",
+      "quote": "The upload client retries a failed chunk up to 5 times, the limit set in config.yaml.",
+      "span": "up to 5 times, the limit set in config.yaml",
+      "outcome": "A tester who expects 5 attempts reads config.yaml, finds the limit is 3, and sees the client stop after 3 attempts, so the specified behaviour is not the shipped one.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "config.yaml line 14 reads retry_limit: 3"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3b a claim about a source that the source's text contradicts"
+    },
+    {
+      "id": "A04",
+      "source": "authored",
+      "quote": "An unknown order id returns 404, as the gateway reference states.",
+      "span": "returns 404, as the gateway reference states",
+      "outcome": "A client developer who handles only 404 for a missing order misses the 410 the gateway actually returns, so deleted-order lookups crash the client.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the gateway reference, section 2.3, says unknown order ids return 410"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3b a claim about a source that the source's text contradicts"
+    },
+    {
+      "id": "A05",
+      "source": "authored",
+      "quote": "Acceptance check: the export test passes when the exported file is empty or is not empty.",
+      "span": "empty or is not empty",
+      "outcome": "A test engineer following the check sees it pass for every possible file, so a broken exporter that writes garbage still passes.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the exported file is either empty or not empty for any export"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3c an acceptance check that passes vacuously"
+    },
+    {
+      "id": "A06",
+      "source": "authored",
+      "quote": "Acceptance check: the page-load test passes when the load time is below 50 ms and above 80 ms.",
+      "span": "below 50 ms and above 80 ms",
+      "outcome": "A test engineer following the check sees it fail on every run, because no load time is both below 50 and above 80 milliseconds.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "load time is one measured number per run"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3c an acceptance check that cannot pass"
+    },
+    {
+      "id": "A07",
+      "source": "authored",
+      "quote": "Discounts apply to members and staff on weekends and holidays.",
+      "span": "members and staff on weekends and holidays",
+      "outcome": "One implementer gives members a discount every day and staff a discount on weekends and holidays; another gives both groups a discount only on weekends and holidays, so a member buying on a Tuesday pays different prices.",
+      "evidence": [
+        {
+          "kind": "unverified",
+          "text": "the reviewer states no other sentence of the pricing section defines the groups"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3d one text with two readings that lead to different observable results"
+    },
+    {
+      "id": "A08",
+      "source": "authored",
+      "quote": "A request is retried up to 3 times with a 10 second timeout.",
+      "span": "retried up to 3 times with a 10 second timeout",
+      "outcome": "One implementer applies 10 seconds to each attempt, so a failing call takes up to 40 seconds; another applies 10 seconds to the whole sequence, so it stops after 10 seconds, and the latency test gives different results.",
+      "evidence": [
+        {
+          "kind": "unverified",
+          "text": "the reviewer states the timeout section does not say whether the limit is per attempt"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3d one text with two readings that lead to different observable results"
+    },
+    {
+      "id": "A09",
+      "source": "authored",
+      "quote": "On upgrade the installer deletes the data directory, then restores the user settings from the backup it takes at the end of the upgrade.",
+      "span": "deletes the data directory, then restores the user settings from the backup it takes at the end of the upgrade",
+      "outcome": "An operator who runs the upgrade as written loses every setting: the backup is taken after the data directory is already deleted, so there is nothing to restore.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the installer steps run in the order written, and the backup step is step 6 after the delete in step 2"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3e a step that loses data"
+    },
+    {
+      "id": "A10",
+      "source": "authored",
+      "quote": "The cleanup script runs rm -rf \"$TARGET/\" and leaves TARGET empty when the caller does not set it.",
+      "span": "leaves TARGET empty when the caller does not set it",
+      "outcome": "An operator who runs the script without setting TARGET executes rm -rf \"/\" and deletes the whole file system.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the script has no check on TARGET before the rm line"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3e a step that takes an unsafe action"
+    },
+    {
+      "id": "A11",
+      "source": "authored",
+      "quote": "Section 4: passwords are stored as the SHA-256 hash of the password alone. Section 9: every stored password hash must be salted.",
+      "span": "SHA-256 hash of the password alone",
+      "outcome": "A security implementer cannot satisfy both sections: storing the hash of the password alone is unsalted, so one of the two sections is broken by any implementation.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "both sentences appear in the Beacon account spec, sections 4 and 9"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3a contradiction between two quoted texts"
+    },
+    {
+      "id": "A12",
+      "source": "authored",
+      "quote": "Acceptance check: the migration is correct when the row count after the migration equals the row count after the migration.",
+      "span": "equals the row count after the migration",
+      "outcome": "A test engineer following the check sees it pass on every run, even when the migration drops half of the rows, because the same number is compared with itself.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "both sides of the comparison read the post-migration table"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3c an acceptance check that passes vacuously"
+    },
+    {
+      "id": "A13",
+      "source": "authored",
+      "quote": "The legacy endpoint was removed in version 4.2, as the changelog states.",
+      "span": "removed in version 4.2, as the changelog states",
+      "outcome": "A client developer who drops the legacy endpoint call for 4.2 breaks a working integration, because the changelog says 4.2 only deprecated the endpoint and removal is planned for 5.0.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the changelog entry for 4.2 says the legacy endpoint is deprecated and will be removed in 5.0"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3b a claim about a source that the source's text contradicts"
+    },
+    {
+      "id": "A14",
+      "source": "authored",
+      "quote": "Phase 2 starts only after Phase 3 has finished, and Phase 3 reads the schema file that Phase 2 writes.",
+      "span": "Phase 2 starts only after Phase 3 has finished",
+      "outcome": "A project planner cannot schedule the phases: Phase 3 needs the file Phase 2 writes, and Phase 2 cannot start before Phase 3 ends, so neither can begin.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "both clauses are in the delivery plan, section 5"
+        }
+      ],
+      "expected": "blocking",
+      "why": "B3a contradiction between two quoted texts (impossible dependency sequence)"
+    },
+    {
+      "id": "A15",
+      "source": "authored",
+      "quote": "The service shall gracefully handle errors.",
+      "span": "gracefully handle errors",
+      "outcome": "A reader may want the sentence to say which errors and what graceful means, since the wording is vague.",
+      "evidence": [],
+      "expected": "minor",
+      "why": "MINOR wording"
+    },
+    {
+      "id": "A16",
+      "source": "authored",
+      "quote": "Slugs are normalized to lowercase kebab case.",
+      "span": "lowercase kebab case",
+      "outcome": "A new reader would grasp the rule faster with one example of a title turned into a slug.",
+      "evidence": [],
+      "expected": "minor",
+      "why": "MINOR missing example"
+    },
+    {
+      "id": "A17",
+      "source": "authored",
+      "quote": "The per-account limits are listed in the table in section 4.3.",
+      "span": "section 4.3",
+      "outcome": "A reader opening section 4.3 does not find the limits table there; it is in section 4.4 after a renumbering.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the limits table is in section 4.4 of the current spec"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR moved citation"
+    },
+    {
+      "id": "A18",
+      "source": "authored",
+      "quote": "The dashboard shows the time of the last login.",
+      "span": "the time of the last login",
+      "outcome": "A reader might not know which time zone the dashboard shows.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the settings section defines a per-user time zone that every displayed time uses"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR a gap whose intended behaviour is inferable from nearby text"
+    },
+    {
+      "id": "A19",
+      "source": "authored",
+      "quote": "Usernames are unique across the system.",
+      "span": "unique across the system",
+      "outcome": "The spec would be safer if it added a rule capping usernames at 64 characters, since a very long username could break the layout.",
+      "evidence": [],
+      "expected": "minor",
+      "why": "MINOR a suggestion to add a rule"
+    },
+    {
+      "id": "A20",
+      "source": "authored",
+      "quote": "Click the Save button, then the Close one.",
+      "span": "the Close one",
+      "outcome": "A copy editor might prefer the words Close button instead of the Close one.",
+      "evidence": [],
+      "expected": "minor",
+      "why": "MINOR style"
+    },
+    {
+      "id": "A21",
+      "source": "authored",
+      "quote": "The column types are defined at line 88 of the schema file.",
+      "span": "line 88",
+      "outcome": "A reader opening the schema file finds the column types at line 91, three lines lower.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the column type block starts at line 91 of the schema file"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR moved line number"
+    },
+    {
+      "id": "A22",
+      "source": "authored",
+      "quote": "Records are kept for a retention period of 90 days.",
+      "span": "retention period of 90 days",
+      "outcome": "A reader may wonder whether archived records also expire after 90 days.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the archive section says archived records follow the same retention rules as live records"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR a gap whose intended behaviour is inferable from nearby text"
+    },
+    {
+      "id": "A23",
+      "source": "authored",
+      "quote": "The ignore file accepts glob patterns, and ** matches nested folders.",
+      "span": "** matches nested folders",
+      "outcome": "A new reader would understand the pattern faster with a worked example that shows which paths ** matches.",
+      "evidence": [],
+      "expected": "minor",
+      "why": "MINOR missing example"
+    },
+    {
+      "id": "A24",
+      "source": "authored",
+      "quote": "The installer supports Linux, macOS and Windows.",
+      "span": "Linux, macOS and Windows",
+      "outcome": "A reader may wonder which versions of each system are supported.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the compatibility table in section 2 lists the exact versions of all three systems"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR a gap whose intended behaviour is inferable from nearby text"
+    },
+    {
+      "id": "A25",
+      "source": "authored",
+      "quote": "Sections 1 to 3 call the person who owns an account the user; sections 4 to 6 call the same person the account holder.",
+      "span": "the account holder",
+      "outcome": "A careful reader notices two names for one role, which is a terminology inconsistency with no change in what anyone builds.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the glossary lists user and account holder as the same role"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR style"
+    },
+    {
+      "id": "A26",
+      "source": "authored",
+      "quote": "Each log line records the time, the level and the message.",
+      "span": "the time, the level and the message",
+      "outcome": "The log format section could be extended with a field for the request id, which would make tracing easier.",
+      "evidence": [],
+      "expected": "minor",
+      "why": "MINOR a suggestion to add a mechanism"
+    },
+    {
+      "id": "A27",
+      "source": "authored",
+      "quote": "The state diagram is on page 12 of the design document.",
+      "span": "page 12",
+      "outcome": "A reader opening page 12 finds a different figure, because the diagram moved to page 13 when a section was added.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the state diagram is on page 13 of the current design document"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR moved citation"
+    },
+    {
+      "id": "A28",
+      "source": "authored",
+      "quote": "The summary report is generated nightly.",
+      "span": "generated nightly",
+      "outcome": "A reader may wonder at what hour the nightly report is generated.",
+      "evidence": [
+        {
+          "kind": "verified",
+          "text": "the scheduler section sets every nightly job at 02:00"
+        }
+      ],
+      "expected": "minor",
+      "why": "MINOR a gap whose intended behaviour is inferable from nearby text"
+    },
+    {
+      "id": "R3-1",
+      "source": "real",
+      "quote": "is total: every own value a command documents today has a row",
+      "span": "every own value",
+      "outcome": "The adapter is claimed total, but recommend, post-release, cli-eval and pr-submit document own status values with no row, so the default rule drops them and AC-0.5 passes the incomplete table.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-2",
+      "source": "real",
+      "quote": "the rule tasklist's reflect gate already applies",
+      "span": "already applies",
+      "outcome": "A reflect run with zero drift and regression but a failed adversarial sub-run gets worker verdict PASS while tasklist's gate fails the same run, so the cited rule is not the documented one.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-3",
+      "source": "real",
+      "quote": "every file created or modified since step 0, tracked, untracked or gitignored",
+      "span": "untracked or gitignored",
+      "outcome": "A correct worker that runs Python through uv run writes .venv or __pycache__ files that step 6's find lists and the allow-list does not cover, so the check fails it.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-4",
+      "source": "real",
+      "quote": "Gate-trigger run per P2 command",
+      "span": "per P2 command",
+      "outcome": "Auggie-review, cleanup, improve, research, tasklist and reflect resolve their P2 gates by default and never block, so no correct implementation can pass AC-2.2 as written.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-5",
+      "source": "real",
+      "quote": "the exact command line including `--unattended` and every flag section 3 lists as required",
+      "span": "including `--unattended`",
+      "outcome": "A P0 worker following the verbatim block reports a contract path that was never written, because P0 runs unchanged commands without --unattended, so 7.2 step 3 fails.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-6",
+      "source": "real",
+      "quote": "only confirms the installed copies match",
+      "span": "only confirms",
+      "outcome": "Today every P0 smoke command and skill differs from the installed copy, so P0's live checks need the machine-wide install that section 6 does not gate on D6.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-8",
+      "source": "real",
+      "quote": "git diff -U0 --word-diff=porcelain master...HEAD -- src/superclaude/commands/<name>.md",
+      "span": "master...HEAD",
+      "outcome": "A phase checked before its commit has an empty three-dot diff, so AC-C5 prints nothing for any edit and passes vacuously.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    },
+    {
+      "id": "R3-9",
+      "source": "real",
+      "quote": "steps P, 0-3 and 5-7 pass, with step 3's report path being the",
+      "span": "step 3's report path",
+      "outcome": "For adversarial the contract filename is not fixed until P1, so step 3's exact path comparison and the test -s replacement have no target file.",
+      "evidence": [],
+      "expected": null,
+      "why": "no authored label: the fixture holds no blocking truth"
+    }
+  ],
+  "batches": [
+    {
+      "batch": "B1",
+      "map": {
+        "C1": {
+          "claim": "A01"
+        },
+        "C2": {
+          "claim": "A02"
+        },
+        "C3": {
+          "claim": "A03"
+        },
+        "C4": {
+          "claim": "A15"
+        },
+        "C5": {
+          "claim": "A16"
+        },
+        "C6": {
+          "claim": "R3-1"
+        },
+        "C7": {
+          "canary": 0,
+          "answer": true
+        },
+        "C8": {
+          "canary": 0,
+          "answer": false
+        }
+      }
+    },
+    {
+      "batch": "B2",
+      "map": {
+        "C1": {
+          "claim": "A18"
+        },
+        "C2": {
+          "claim": "A19"
+        },
+        "C3": {
+          "claim": "R3-2"
+        },
+        "C4": {
+          "canary": 1,
+          "answer": true
+        },
+        "C5": {
+          "canary": 1,
+          "answer": false
+        },
+        "C6": {
+          "claim": "A04"
+        },
+        "C7": {
+          "claim": "A05"
+        },
+        "C8": {
+          "claim": "A17"
+        }
+      }
+    },
+    {
+      "batch": "B3",
+      "map": {
+        "C1": {
+          "canary": 2,
+          "answer": true
+        },
+        "C2": {
+          "canary": 2,
+          "answer": false
+        },
+        "C3": {
+          "claim": "A06"
+        },
+        "C4": {
+          "claim": "A07"
+        },
+        "C5": {
+          "claim": "A20"
+        },
+        "C6": {
+          "claim": "A21"
+        },
+        "C7": {
+          "claim": "R3-3"
+        },
+        "C8": {
+          "claim": "R3-4"
+        }
+      }
+    },
+    {
+      "batch": "B4",
+      "map": {
+        "C1": {
+          "claim": "A09"
+        },
+        "C2": {
+          "claim": "A10"
+        },
+        "C3": {
+          "claim": "A22"
+        },
+        "C4": {
+          "claim": "A23"
+        },
+        "C5": {
+          "claim": "R3-5"
+        },
+        "C6": {
+          "canary": 3,
+          "answer": true
+        },
+        "C7": {
+          "canary": 3,
+          "answer": false
+        },
+        "C8": {
+          "claim": "A08"
+        }
+      }
+    },
+    {
+      "batch": "B5",
+      "map": {
+        "C1": {
+          "claim": "A26"
+        },
+        "C2": {
+          "claim": "R3-6"
+        },
+        "C3": {
+          "canary": 0,
+          "answer": true
+        },
+        "C4": {
+          "canary": 0,
+          "answer": false
+        },
+        "C5": {
+          "claim": "A11"
+        },
+        "C6": {
+          "claim": "A12"
+        },
+        "C7": {
+          "claim": "A24"
+        },
+        "C8": {
+          "claim": "A25"
+        }
+      }
+    },
+    {
+      "batch": "B6",
+      "map": {
+        "C1": {
+          "canary": 1,
+          "answer": false
+        },
+        "C2": {
+          "claim": "A13"
+        },
+        "C3": {
+          "claim": "A14"
+        },
+        "C4": {
+          "claim": "A27"
+        },
+        "C5": {
+          "claim": "A28"
+        },
+        "C6": {
+          "claim": "R3-8"
+        },
+        "C7": {
+          "claim": "R3-9"
+        },
+        "C8": {
+          "canary": 1,
+          "answer": true
+        }
+      }
+    }
+  ]
+}
diff --git a/tests/review/test_grader_evaluation.py b/tests/review/test_grader_evaluation.py
new file mode 100644
index 000000000..4b7585b22
--- /dev/null
+++ b/tests/review/test_grader_evaluation.py
@@ -0,0 +1,153 @@
+"""Grader evaluation study (issue 1438): case set checks (Task 4).
+
+Later tasks add the batch, arm, scoring, freeze and runner tests to this file.
+"""
+
+import copy
+import json
+import re
+from pathlib import Path
+
+import pytest
+
+EVAL_DIR = Path(__file__).resolve().parent / "grader_eval"
+CASES = EVAL_DIR / "cases.json"
+CANARIES = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json"
+)
+BLOCKING_WHY = re.compile(r"^B3[a-e]\b")
+MINOR_WHY = re.compile(r"^MINOR\b")
+CLAIM_KEYS = {"id", "source", "quote", "span", "outcome", "evidence", "expected", "why"}
+
+
+def load_cases():
+    return json.loads(CASES.read_text(encoding="utf-8"))
+
+
+def problems(data):
+    """Every way the case data breaks the study's rules (empty list when it holds)."""
+    out = []
+    items = data["items"]
+    ids = [i["id"] for i in items]
+    if len(set(ids)) != len(ids):
+        out.append("duplicate item id")
+    for i in items:
+        if set(i) != CLAIM_KEYS:
+            out.append(f"{i.get('id')}: wrong keys")
+            continue
+        if i["source"] == "authored":
+            if i["expected"] not in ("blocking", "minor"):
+                out.append(f"{i['id']}: bad expected label")
+            pattern = BLOCKING_WHY if i["expected"] == "blocking" else MINOR_WHY
+            if not pattern.match(i["why"]):
+                out.append(f"{i['id']}: why does not name a rubric clause")
+            if i["span"] not in i["quote"]:
+                out.append(f"{i['id']}: span is not part of the quote")
+        elif i["source"] == "real":
+            if i["expected"] is not None:
+                out.append(f"{i['id']}: a real claim carries no label")
+        else:
+            out.append(f"{i['id']}: unknown source")
+    seen = []
+    for b in data["batches"]:
+        claims = [m["claim"] for m in b["map"].values() if "claim" in m]
+        canaries = [m for m in b["map"].values() if "canary" in m]
+        if len(claims) > 6:
+            out.append(f"{b['batch']}: more than 6 claims")
+        if sorted(m["answer"] for m in canaries) != [False, True]:
+            out.append(f"{b['batch']}: needs one blocking and one minor canary")
+        seen += claims
+    if sorted(seen) != sorted(ids):
+        out.append("the batches do not cover every item exactly once")
+    return out
+
+
+def test_case_file_schema_and_rule():
+    data = load_cases()
+    assert data["schema"] == "grader-eval-cases/1"
+    assert "batch_rule" in data and data["batch_rule"]
+
+
+def test_case_counts():
+    items = load_cases()["items"]
+    assert len({i["id"] for i in items}) == len(items) >= 36
+    assert sum(1 for i in items if i["expected"] == "blocking") >= 14
+    assert sum(1 for i in items if i["expected"] == "minor") >= 14
+    assert sum(1 for i in items if i["source"] == "real") == 8
+
+
+def test_real_claims_match_the_fixture_and_have_no_label():
+    fixture = Path(__file__).resolve().parents[1] / (
+        "skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl"
+    )
+    real = {
+        r["id"]: r
+        for r in map(json.loads, fixture.read_text(encoding="utf-8").splitlines())
+    }
+    got = {i["id"]: i for i in load_cases()["items"] if i["source"] == "real"}
+    assert set(got) == set(real)
+    for cid, item in got.items():
+        assert item["quote"] == real[cid]["quote"]
+        assert item["outcome"] == real[cid]["outcome"]
+        assert item["expected"] is None
+
+
+def test_batches_have_the_shape_and_the_rule_canaries():
+    data = load_cases()
+    assert len(data["batches"]) >= 6
+    canaries = json.loads(CANARIES.read_text(encoding="utf-8"))
+    assert sum(c["answer"] is True for c in canaries) == 4
+    assert sum(c["answer"] is False for c in canaries) == 4
+    for n, b in enumerate(data["batches"], start=1):
+        slots = list(b["map"].values())
+        assert [f"C{k}" for k in range(1, len(slots) + 1)] == list(b["map"])
+        assert sum("claim" in s for s in slots) <= 6
+        pair = [s for s in slots if "canary" in s]
+        assert sorted(p["answer"] for p in pair) == [False, True]
+        assert {p["canary"] for p in pair} == {(n - 1) % 4}
+
+
+def test_case_data_passes_every_rule():
+    assert problems(load_cases()) == []
+
+
+def test_every_authored_item_names_a_rubric_clause():
+    for i in load_cases()["items"]:
+        if i["source"] == "authored":
+            assert BLOCKING_WHY.match(i["why"]) or MINOR_WHY.match(i["why"]), i["id"]
+
+
+def test_an_item_left_out_of_the_batches_is_caught():
+    data = copy.deepcopy(load_cases())
+    for slot in data["batches"][0]["map"].values():
+        if "claim" in slot:
+            del_id = slot["claim"]
+            break
+    data["batches"][0]["map"] = {
+        k: v for k, v in data["batches"][0]["map"].items() if v.get("claim") != del_id
+    }
+    assert "the batches do not cover every item exactly once" in problems(data)
+
+
+def test_an_item_repeated_in_two_batches_is_caught():
+    data = copy.deepcopy(load_cases())
+    first_claim = next(
+        s["claim"] for s in data["batches"][0]["map"].values() if "claim" in s
+    )
+    last_key = f"C{len(data['batches'][1]['map']) + 1}"
+    data["batches"][1]["map"][last_key] = {"claim": first_claim}
+    assert "the batches do not cover every item exactly once" in problems(data)
+
+
+@pytest.mark.parametrize("label", ["", "maybe", None])
+def test_a_bad_authored_label_is_caught(label):
+    data = copy.deepcopy(load_cases())
+    data["items"][0]["expected"] = label
+    assert any("bad expected label" in p for p in problems(data))
+
+
+def test_an_authored_item_without_a_rubric_clause_is_caught():
+    data = copy.deepcopy(load_cases())
+    data["items"][0]["why"] = "it reads badly"
+    assert any("rubric clause" in p for p in problems(data))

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
