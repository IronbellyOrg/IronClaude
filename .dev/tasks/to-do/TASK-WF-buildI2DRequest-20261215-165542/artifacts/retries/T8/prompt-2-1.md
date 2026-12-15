642f8353a61f2a9cb65a373b97f5811c9fc125f9
Review one task for spec compliance.

Task brief: ## Task 8: Read `S/refs/cards.md` against `cards.py` and `workers.py` and fix every disagreement

Depends on: Task 7

Edit `S/refs/cards.md`. Code to read: `S/scripts/lib/cards.py`, `workers.py`, `S/data/thresholds.json`. Rows this task owns: AL-D16 to AL-D18 (`cards.md:7`: `check cards` also refuses a missing machine line, a repository that differs from the key's, a badly formed `answered` link, a gate question with a bad answer and a bad overlap item; "only other keys" is true only for three key lists; the status flip is also refused after the worker deadline, named by its data key `worker_deadline_minutes`), AL-D19 to AL-D21 (`cards.md:1-5, 17`: batches are grouped by repository and cut at the batch size in the data; a replacement worker id must match the pattern the code sets; preflight also refuses duplicated or unwrapped front matter, a missing or repeated `hooks` key and an unreadable copy). Run the independent read of the Constraints on `S/refs/cards.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `cards.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/cards.md` states the extra `check cards` refusals, the key-list scope of "only other keys", the deadline by data key, the batching rule, the worker id pattern and the extra preflight refusals as the code does, with no number copied as a limit.
- The ledger section for `cards.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T8.AC1; T8.AC2; T8.AC3; T8.AC4
T8.AC1: `S/refs/cards.md` states the extra `check cards` refusals, the key-list scope of "only other keys", the deadline by data key, the batching rule, the worker id pattern and the extra preflight refusals as the code does, with no number copied as a limit.
T8.AC2: The ledger section for `cards.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
T8.AC3: Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T8.AC4: No `.py` file outside `tests/` changed.
Global constraints: - `S/` means `src/superclaude/skills/sc-iteration-plan-protocol/`; the refs are `S/refs/<name>.md`, the code is `S/scripts/iterplan.py` and `S/scripts/lib/*.py`, the data is `S/data/*.json`. The command is `src/superclaude/commands/iteration-plan.md`. The protocol test is `tests/skills/test_iteration_plan_protocol.py`.
- Fix the text, never the code. The only Python files that may change are under `tests/`. If a ref disagrees with the code and the code looks wrong against the design, change neither and write the question under "Open questions for the design owner" in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (a stub exists).
- The verifier's rows are in `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-2.md`, section 3: table B (B1 to B16, re-read by the verifier) and table U (reviewer-reported, ids MS-, AL-, IA-). The editing task re-reads the code line of every row it owns and decides whether a table U row holds; a row that holds is fixed, a row that does not is recorded with the reason. A claim about a message, exit code or wave is read at the raise site. A statement the code does not show is deleted or written as "not stated", never guessed.
- No size number anywhere as a limit. A count may appear only as a measured fact. A value that lives in `S/data/*.json` (a deadline, a batch size, `quiet_seconds`) is named by its data key and never copied into a ref.
- Do not edit a finished package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. The ClickUp skill's tests import eight names from the protocol test: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`; each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write. Never stage anything under `.claude/`: edit `src/`, run `make sync-dev`, then `make verify-sync`. `.dev/tasks` is staged. Use `uv run`; ruff is pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`). Plain English, no em dashes, stub-first for every new file.
- Design files: where a design sentence states what a corrected ref or error row says, patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit, by hand, never by re-copy.
- The independent read, for every ref task below (a new fresh read-only `reflect-reviewer` agent for each read, never a continued one). Its prompt names only the file to read and the code files and functions the task lists for that file, and asks it to read every row, cell and sentence of the file against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file, with the text line, the code line and what is wrong, and to say what it compared and found equal. The prompt must not hold the editing task's notes, the verification file or its tables, earlier reads or a list of what was changed. The editing task re-reads the code line of each reported disagreement itself and fixes the ones that hold, in the table or sentence the read named. It repeats with a new agent on the corrected file, three reads at most per ref, until a read finds no disagreement that matters. A disagreement matters when it is a rule table or rule sentence that omits or misstates a condition the code enforces, or a wrong value, order, exit code, wave or error code; wording that changes no condition is a note and never blocks. After the third read it stops and writes down what is left.
- The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a stub exists, first line `Status: STUB`). Each ref task appends one section stub-first and then fills it: the ref, the code read, the number of disagreements each read reported, how many held, for each one that held the text line, the code line, what the text said, what the code does and what changed, what was left after the last read and why. Task 17 sets the first line to `Status: complete`.
- Tests: each condition added to a table or rule sentence gets a named key phrase in the protocol test (`MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES`, or the both-ways error-table check) with a paired negative that removes the phrase from a copy and fails. The phrase states the condition and is not a word that stays when the condition is dropped.
Start sha: 642f8353a61f2a9cb65a373b97f5811c9fc125f9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
index 80d005cb6..bae2fdd3c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
@@ -2,23 +2,23 @@
 
 One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 2, 3, 4 and 9, so the refs of waves 3, 4 and 9 point to it.
 
-1. `prepare --root <checkout>`: needs the wave 1 snapshot. It reads every open in-scope issue and its comments, then writes `inputs/<key>.md`, one stub `cards/batch-NN.md` per batch, one prompt `prompts/card-NN.md` per batch (`card-NN-r<k>.md` after a rebuild) and `manifest.tsv`. With no open in-scope issue it writes nothing. It runs the guard preflight first and registers one worker per batch. A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset; the guard script absent or not an executable file; `jq`, `realpath`, `find` or `timeout` missing from the `PATH`; a `realpath` that does not accept `-m`; a project copy of the worker agent that differs from both the user-level and the shipped copy; no usable copy of the agent; or a copy whose tools are not exactly Read, Grep, Glob and Edit, that has an extra front matter key, or whose hooks block is not the guard hook. The prompt of a card worker is built from `templates/prompts/prompt-card.md`; the 21 card fields are the `card_fields` list of `data/vocabulary.json`. The driver writes the allowed words of the closed-list fields into the prompt, and takes the areas and capability tags from the team file.
+1. `prepare --root <checkout>`: needs the wave 1 snapshot (without one it refuses with `E-ITER-SNAPSHOT-COUNT`, exit 1). It reads every open in-scope issue and its comments (the body and the comments are cut at the fixed lengths `BODY_CHARS` and `COMMENT_CHARS` of `lib/cards.py`, the comments oldest first with a note where they are cut, so a worker never sees the rest and `check cards` does not check that a linked comment exists), then writes `inputs/<key>.md`, one stub `cards/batch-NN.md` per batch, one prompt `prompts/card-NN.md` per batch (`card-NN-r<k>.md` after a rebuild) and `manifest.tsv`. The issues are grouped by repository, each group in issue number order, and a group is cut into batches of at most `card_batch_size` of `data/thresholds.json`; a batch never mixes repositories. With no open in-scope issue it writes nothing and ends there, before the preflight (no `manifest.tsv` exists then, so `check cards` fails with "run prepare first" and wave 2 never ends). Otherwise it runs the guard preflight, then the overwrite check of each stub (a stub whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given; `prepare` itself registers every worker as `started` before any is launched, so a second plain `prepare` is refused at once, while a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`), and registers one worker per batch (it first resets the wave 2 worker records when any exist, in any state). A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset; the guard script absent or not an executable file; `jq`, `realpath`, `find` or `timeout` missing from the `PATH`; a `realpath` that does not accept `-m`; a project copy of the worker agent that differs from both the user-level and the shipped copy; only a plugin copy of the agent (a plugin copy ignores the guard hook) or no installed copy at all; or a copy whose front matter is not wrapped by an opening and a closing `---` line, whose tools are not exactly Read, Grep, Glob and Edit, that has an extra or a repeated front matter key, that lacks the `hooks` key, or whose hooks block is not the guard hook; or a copy that cannot be read. The prompt of a card worker is built from `templates/prompts/prompt-card.md`; the 21 card fields are the `card_fields` list of `data/vocabulary.json`. The driver writes the allowed words of the closed-list fields into the prompt, and takes the areas and capability tags from the team file.
 2. Run the worker loop below with wave number 2.
-3. `check cards`: judges every batch file. No fill marker may be left, the text outside the markers must equal the recorded stub, the cards must be exactly the batch's issues, every card field must be present and not empty, the closed-list fields must hold words of `data/vocabulary.json`, `area` and `needs` must be `none` or come from the team file, the key lists must name only other keys of this run, a gate other than `none` must carry its text, and each open question must read `- question | kind | answer`. Only when every file passes does the checker flip a file's first line to `Status: complete`, and only once that file has been unchanged for the quiet time (`quiet_seconds` of `data/thresholds.json`, 90 seconds). A file that still holds a fill marker fails as still a stub. The worker never flips the line, and a line it set itself is reset.
+3. `check cards`: judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first). For each file, in this order: the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started); the text outside the markers must equal the recorded stub (the first-line status flip is the one difference allowed); and the cards must be exactly the batch's issues. A file that fails one of these five gets no card check. For each card: the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty (a card with one missing or empty gets no further check); the repository on the card must be the one its key belongs to; the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`) must hold words of `data/vocabulary.json`; `hard-depends-on`, `blocks` and `soft-related` must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key; `overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary (the card's own key is not refused there); the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary, and a gate other than `none` must carry its text after a colon; `area` must be `none` or an area of the team file, and `needs` `none` or a comma list of capability tags of the team file; and `open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional) with three parts, none empty, a kind of the vocabulary, and an answer that starts with `answered` being `answered` plus the link of a comment on this card's own issue (`https://github.com/<repository>/issues/<number>#issuecomment-<id>`); a question of the kind `gate` is never answered inside the work, so its answer is `issue-owner-decides`, `not-now` or an `answered` link. Only when every file passes does the checker flip a file's first line to `Status: complete`, and only once that file has been unchanged for the quiet time (`quiet_seconds` of `data/thresholds.json`). A call where a file is still changing, or has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1 and prints `waiting`, `why` and `file`. A file that still holds a fill marker fails as still a stub. The worker never flips the line, and a line it set itself is put back to `Status: incomplete` (`why` then says a worker flipped the status itself), but only on a call where every file already passed these checks.
 
-A failed check prints its problems. Repair by `prepare --rebuild` (it backs up each stub a worker started, rewrites the stubs and registers new workers, which you then start with the worker loop below), or after a lost session by `worker --take-over` (it moves the run lock to this session and puts each unfinished stub back to what the driver wrote; it starts nothing, so restart those jobs with the replacement command of step 3 of the loop), never by editing a stub.
+A failed check prints the number of problems and the first one (`problems`, `first`); every problem is in the `errors` list of that call's receipt. Repair by `prepare --rebuild` (it backs up each stub a worker started, rewrites the stubs and registers new workers, which you then start with the worker loop below), or after a lost session by `worker --take-over` (it moves the run lock to this session and puts the stub of each job still `started` back to what the driver wrote and marks that job abandoned; it starts nothing, so restart those jobs with the replacement command of step 3 of the loop), never by editing a stub.
 
 ## The worker loop
 
 The loop is the same for waves 2, 3, 4 and 9. `<n>` is the wave number: 2 for cards, 3 for the merge worker, 4 for the links slices, and 4 or 9 for a reviewer (4 for the `links` target, 9 for the `plan` target). The driver has registered the workers; the loop starts them as the worker rule of `SKILL.md` says.
 
 1. Start the registered workers, all of the wave together.
-2. When every worker has returned: `worker --wave <n> --end-check --root <checkout>`. It compares each stub with what the driver wrote (a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too) and removes the worker pointers. A driver file that changed outside the stubs is restored from the backup, and a file that appeared during the wave is reported; either stops the run with `E-ITER-OVERWRITE-REFUSED` (exit 4).
-3. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave <n> --id <new id> --prompt <new prompt> --stub <stub> --root <checkout>` with one `--input <file>` for every input file of that stub, and start one worker on it. The id must be new in the run and use only letters, digits, dot, underscore and hyphen; the prompt must be a new file name inside the run folder; the stub must still start with `Status: incomplete`. A second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
+2. When every worker has returned: `worker --wave <n> --end-check --root <checkout>`. It first checks the installed files against what the run recorded, then the run folder: a driver file that changed outside the stubs is restored from the backup, and a file that appeared during the wave is reported; either stops the wave with `E-ITER-OVERWRITE-REFUSED` (exit 4) before any job is judged (only the stop for an installed file marks the run stopped). Then it compares each stub with what the driver wrote (a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too) and removes the worker pointers. When a job fails it exits 1 and prints the number filled and failed and the first failed worker and its reason (`filled`, `failed`, `worker`, `why`).
+3. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave <n> --id <new id> --prompt <new prompt> --stub <stub> --root <checkout>` with one `--input <file>` for every input file of that stub, and start one worker on it. The id must be new in the run, start with a letter or a digit, use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` of `lib/workers.py` allows; the prompt must be a new file name inside the run folder that no earlier worker of that stub used; the stub must still start with `Status: incomplete` (it must also be one the wave started with). The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`; a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4). A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`. A second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
 
 ## Ends when
 
-`check cards` exits 0 and every `cards/batch-*.md` reads `Status: complete` (gate G2, cards).
+The newest `check cards` call exited 0 and every `cards/batch-*.md` reads `Status: complete` (gate G2, cards).
 
 ## Stops
 

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 9a3300326..a1ecdd7da 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -695,6 +695,33 @@ REF_PHRASES: dict[str, list[str]] = {
         "A role that neither gives is resolved by an approver `branch-role` ruling",
         "plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`",
         "and every repository key other than `watched` cannot change in a run",
+        "and a `--config` on the command line wins over it",
+        "a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then",
+        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` naming the key path",
+        "a value that is a leftover placeholder",
+        "a `schema` that is not the supported one",
+        "not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver",
+        "a person whose `access` map does not name every repository key",
+        "a person with the load `light` when there is no `light_profile`",
+        "a watched repository when there is no `release` object",
+        "a `handoff.folder` without `{iteration}`",
+        "a link write switched on (not allowed before a later increment)",
+        "a `config_path` that is not absolute or `~/`, and a pointer that names another pointer",
+        "Check that `gh auth status` succeeds (`E-ITER-GH-AUTH`, exit 4, which also covers `gh` missing or timing out; no token scope is checked here, so a missing scope shows up later as an unreadable repository or a failed read) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
+        "naming each repository and role that is open (after one explanatory line for each)",
+        "Each repository is checked in the order unreadable, owner, rename, node id; the fork-parent check runs once every repository is read",
+        "`E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped)",
+        "A repository that cannot be read is `E-ITER-REPO-UNREADABLE` (exit 3)",
+        "a Project that does not resolve, or an Iteration field that is not an iteration field, is `E-ITER-PROJECT-FIELD`",
+        "an identity file without a `branch_roles` object is `E-ITER-CONFIG-INVALID`, exit 2, and in it only the words `daily`, `staging` and `release` with a non-empty branch name count",
+        "the Pipeline field with all three levels the plan writes",
+        "`no` when the writer's account is not a user, or every list was read and the id is on none; `unknown` when there is no daily branch, no list file exists there, or a list could not be read and the id is on none of the others",
+        "The driver runs with umask 077, so the folder is closed to other local users",
+        "(and `config_changes` after `--amend`, `unresolved_roles` on a wait)",
+        "(a relative `run_root` is taken from the folder the command runs in), or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`",
+        "The `intake` verb prints only its `ITERPLAN` line for a stop (`code=` and `message=`) and never the result block",
+        "the session gets the block of `refs/return-contract.md` by calling `status --stop <code>`",
+        "`E-ITER-USAGE` has no block even from `status --stop`",
     ],
     "snapshot.md": [
         "On a mismatch `pull` reads everything once more by itself",
@@ -712,6 +739,53 @@ REF_PHRASES: dict[str, list[str]] = {
         "a file that appeared during the wave is reported",
         "the stub must still start with `Status: incomplete`",
         "a filled stub that changed outside its fill markers is not this stop",
+        "without one it refuses with `E-ITER-SNAPSHOT-COUNT`, exit 1",
+        "a group is cut into batches of at most `card_batch_size` of `data/thresholds.json`; a batch never mixes repositories",
+        "With no open in-scope issue it writes nothing and ends there, before the preflight (no `manifest.tsv` exists then, so `check cards` fails with \"run prepare first\" and wave 2 never ends)",
+        "a stub whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given; `prepare` itself registers every worker as `started` before any is launched, so a second plain `prepare` is refused at once, while a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`",
+        "the body and the comments are cut at the fixed lengths `BODY_CHARS` and `COMMENT_CHARS` of `lib/cards.py`, the comments oldest first with a note where they are cut, so a worker never sees the rest and `check cards` does not check that a linked comment exists",
+        "the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary",
+        "`open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional)",
+        "the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty",
+        "has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1",
+        "(only the stop for an installed file marks the run stopped)",
+        "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)",
+        "A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`",
+        "it first resets the wave 2 worker records when any exist, in any state",
+        "only a plugin copy of the agent (a plugin copy ignores the guard hook) or no installed copy at all",
+        "that has an extra or a repeated front matter key",
+        "judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first)",
+        "the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started)",
+        "A file that fails one of these five gets no card check",
+        "(a card with one missing or empty gets no further check)",
+        "or a copy whose front matter is not wrapped by an opening and a closing `---` line, whose tools are not exactly Read, Grep, Glob and Edit",
+        "that lacks the `hooks` key, or whose hooks block is not the guard hook; or a copy that cannot be read",
+        "use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` of `lib/workers.py` allows",
+        "`overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary",
+        "a kind of the vocabulary, and an answer that starts with `answered`",
+        "each group in issue number order",
+        "(the first-line status flip is the one difference allowed)",
+        "the repository on the card must be the one its key belongs to",
+        "the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`)",
+        "must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key",
+        "(the card's own key is not refused there)",
+        "a gate other than `none` must carry its text after a colon",
+        "`area` must be `none` or an area of the team file, and `needs` `none` or a comma list of capability tags of the team file",
+        "with three parts, none empty",
+        "`answered` plus the link of a comment on this card's own issue (`https://github.com/<repository>/issues/<number>#issuecomment-<id>`)",
+        "a question of the kind `gate` is never answered inside the work, so its answer is `issue-owner-decides`, `not-now` or an `answered` link",
+        "exits 1 and prints `waiting`, `why` and `file`",
+        "a line it set itself is put back to `Status: incomplete` (`why` then says a worker flipped the status itself), but only on a call where every file already passed these checks",
+        "A failed check prints the number of problems and the first one (`problems`, `first`); every problem is in the `errors` list of that call's receipt",
+        "puts the stub of each job still `started` back to what the driver wrote and marks that job abandoned",
+        "It first checks the installed files against what the run recorded, then the run folder",
+        "either stops the wave with `E-ITER-OVERWRITE-REFUSED` (exit 4) before any job is judged",
+        "(`filled`, `failed`, `worker`, `why`)",
+        "start with a letter or a digit",
+        "that no earlier worker of that stub used",
+        "(it must also be one the wave started with)",
+        "The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`",
+        "The newest `check cards` call exited 0 and every `cards/batch-*.md` reads `Status: complete`",
     ],
     "themes.md": [
         "refuses (exit 1) until wave 2 has ended",
@@ -724,6 +798,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "and when the file has not changed since the worker started and `worker_deadline_minutes` have passed since the worker started (a file the worker never touched never flips)",
         "but only on a call where every content check above already passed (a call that fails a content check exits 1 on that problem and leaves the first line as it is)",
         "`prepare merge` resets the wave 3 worker records itself whenever any wave 3 record exists, in any state, with or without `--rebuild`",
+        "(the reset marks its `started` and `filled` records abandoned and comes after the wave 2 check and the preflight)",
         "A first line of `Status: complete` is trusted only when the file is byte for byte what the checker flipped: any other file with that first line (a worker's own flip, or a flipped file edited afterwards) is put back to `Status: incomplete`",
         "the overwrite check comes first: if a worker already started `plan/buckets.md` it refuses with `E-ITER-OVERWRITE-REFUSED` (exit 4) unless `--rebuild` is given, which backs the started file up (the refusal looks only at worker records that are `started` or `filled`;",
         "so does the same key listed twice in one theme",
@@ -760,10 +835,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "a pair belongs to the slice that holds its first key (the smaller one)",
         "A report fails when the file is missing, still a stub, has no recorded stub or has text outside the fill markers changed (the recorded stub is the file as the wave 4 snapshot saved it: once a links review round has started, that is the filled, flipped report, so any later edit of it fails here), and when its ISSUE blocks are not exactly the slice's issues or its PAIR blocks are not exactly the slice's pairs (a PAIR-block mismatch also skips the judging of that file's pairs; an ISSUE-block mismatch does not)",
         "A type that is not a link type fails too",
-        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) close to the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
-        "followed by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
+        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) before the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
+        "followed, within the same kind of short stretch, by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
         "`E-ITER-NO-REVIEW-ENGINE` is raised at intake (wave 0) and never in this wave",
-        "an adjustment is one line (a continuation line makes it fail)",
+        "an adjustment is one line (a continuation line after text on the first line makes it fail; text that starts on the line after the colon passes)",
+        "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
+        "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
         "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
     ],
     "review.md": [
@@ -778,13 +855,13 @@ REF_PHRASES: dict[str, list[str]] = {
         "up to wave 4 (links loop) or wave 10 (plan loop)",
         "or its last decision is ESCALATE, `prepare qa` refuses the next one with `E-ITER-REVIEW-CAP` (exit 5); this cap check runs before the plan staleness check",
         "refuses (exit 1) when no round is prepared, when the stub or the candidate of the round is missing, and when the loop hash changed since the round was prepared",
-        "a missing `## Findings block` heading",
-        "or not a JSON object",
-        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, at most 16 characters) or an id used twice",
+        "a missing `Findings block` heading (at any heading level, in any letter case)",
+        "a line of the block that is not valid JSON, or is valid JSON but not a JSON object",
+        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, and no longer than the id length `check_finding` of `lib/review.py` allows) or an id used twice",
         "a severity other than CRITICAL, MAJOR or MINOR",
         "a `blocking` that is not true or false",
-        "a claim that is empty or longer than 300 characters",
-        "an `anchor`, or an `anchor2` when it is present, that is not one line of 12 to 200 characters copied from the candidate",
+        "a claim that is empty or longer than the claim length `check_finding` allows",
+        "an `anchor`, or an `anchor2` when it is present, that is not one line, within the anchor length range `check_finding` allows, copied from the candidate",
         "or with a status other than `resolved`, `open` or `regressed`, or saying `open` or `regressed` when no finding is anchored in that row's text",
         "a candidate hash recorded in the stub that differs from the candidate now and, for `plan`, a plan hash that differs from the plan now",
         "a first line that is not a status line",
@@ -793,8 +870,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "it runs the guard preflight (a failure is `E-ITER-WORKER-STALLED`, exit 4), then the overwrite check below",
         "`ruling approve` also the approver, relayed-name, `--at` time, approval-line format, run, plan code and `accept-findings` token checks",
         "when the plan review is in state `escalate`, `ruling approve` also refuses with `E-ITER-REVIEW-STALE` unless every open Decision row of the plan review is named, and a plan review already in state `pass` or `accepted-at-cap` needs no token",
-        "refuse with `E-ITER-REVIEW-STALE` (exit 4) when the plan review has not run, has not passed, ended without a Decision row to accept, or went stale (the plan or the candidate changed after the last round)",
+        "refuse with `E-ITER-REVIEW-STALE` (exit 4) when the plan review has not run, has not passed, ended without a Decision row to accept, or went stale (the plan or the candidate changed after the last round",
         "a plan review that is blocked, with a strict row unresolved, never gets there: it gives the `E-ITER-REVIEW-CAP` above first",
+        "this test is made only for a review whose last verdict is PASS, so at the cap, in state `escalate`, a later change is caught only by the plan code and `plan-writes` staleness checks",
+        "Wave 4: the links ledger passes (state `pass` or `accepted-at-cap`, and the other conditions in `refs/links.md`)",
         "the plan ledger's state is `pass` (the last verdict is PASS",
         "or `accepted-at-cap` (every open Decision row was deferred after the approver named it); an answered wait alone does not end the wave",
         "(`links:<id>` for a row of the links review)",
@@ -809,6 +888,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "when no live read exists, or when the map or the rulings changed after the last one",
         "a changed rewrite after an approval makes the approval stale",
         "`E-ITER-REVIEW-CAP` (exit 5, a wait that can never be accepted at the cap)",
+        "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
+        "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
+        "a row counts as unresolved in any status but `resolved`",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
         "a `move` to an iteration title (not to a person)",
         "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
@@ -826,6 +908,18 @@ REF_PHRASES: dict[str, list[str]] = {
         "the plan-time value leaves it open to be attempted again",
         "`status --final` does not require it",
         "an `iteration` kind that the approval dropped or the config switched off",
+        "Apart from the Status `Backlog` above, two rulings are the only exceptions to \"not set\"",
+        "A row an earlier run settled is never written again",
+        "at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written",
+        "`already-correct` while the Approved field still holds the configured option, `drift` when it does not",
+        "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written",
+        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; the guard waits a few short tries for the next whole second, then refuses)",
+        "A refusal journals the `approved` row as `failed` with the first refusal named",
+        "or because GitHub's refusal to a write names 403 or 404",
+        "A write that times out is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
+        "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
+        "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
+        "a story's target is the run's iteration, or the title of its `move` ruling",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",

diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 66a37253e..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,159 +0,0 @@
-Status: STUB
-
-# Drift sweep, I-2d: independent reads of each ref
-
-
-Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref. Row columns: read number, text line (of the ref before that read's fix), code (file and lines), what the text said, what the code does, what changed. A fix made from a read's "notes" part is a row too, with read number followed by "n".
-
-## refs/map.md (Task 1)
-
-Code read: `scripts/lib/mapcheck.py` (every `map_N` and `check`), `workmap.py`, `planrecord.py`, `render.py`, `assignment.py`, `rulings.py`, `selection.py`, the `build map` and `check map` verbs of `scripts/iterplan.py`.
-
-Verification rows owned: B5 (MAP-10 gate test only when the gate is not `none`, `mapcheck.py:212`): held, fixed. MS-D1 (every check can fail with "the check could not read the map", `mapcheck.py:621-637`): held, fixed. MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, `mapcheck.py:149-154`): held, fixed. MS-D5 (MAP-22 substring match, overviews have no allowed place, `mapcheck.py:473-480`): held, fixed. Text lines below are the lines of `refs/map.md` before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 3 (three reads, the cap). All 11 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 20, 29 (MAP-2) | `mapcheck.py:59` | every story is open | open is read from `keys.tsv`; a story it does not hold counts as open | row says "(by `keys.tsv`)"; sentence says it |
-| 1 | 48 (MAP-21) | `mapcheck.py:17-19, 442-449` | minutes, hours, days, weeks, months, h, d, w; sources "cards" | also min, hr and decimals; "cards" is only `fit-reason` of a story in the map | row lists the forms and the five texts read |
-| 1 | 22 | `mapcheck.py:627-633` | a failed read is never a crash | only `KeyError`, `IndexError`, `TypeError`, `ValueError`, `StopIteration` are caught | sentence names them and says others are not caught |
-| 1 | 18 | `planrecord.py:82-108` | a bare number fails `build map` and MAP-19 | `build map` rewrites `#123`, `PR 123` and wide dashes, then refuses only a bare number that is left | sentence rewritten |
-| 2 | 20 | `selection.py:333-347` | board iteration source not stated | the live read overrides the snapshot's board iteration | sentence says so |
-| 2 | 47 (MAP-20) | `mapcheck.py:20-22` | a stamp with a space | the stamp may have `T` between date and time | row names both forms |
-| 2 | 12 | `workmap.py:463-466` | most direct dependents (edges, any owner) | counts one per edge, so a dependent with two edges counts twice | wording says so |
-| 2 | 14 | `workmap.py:219-229, 230-232, 260-263` | blocking is the story before it in its lane | the start line names the lane predecessor only with no same-owner prerequisite; a `partial` edge adds a note and, across owners, a between-people check | sentence rewritten |
-| 3 | 12 | `workmap.py:23-31, 103-113` | order by the listed values only | no Priority sorts after Low, no kind counts as `chore`, an unknown kind or size sorts last, no Complexity sorts after Complex | sentence added |
-| 3 | 11 | `workmap.py:331-336` | a proposal exists for a task below `tasks.min_stories`, into the largest task | the largest task itself never gets a proposal | clause added |
-| 3 | 43 (MAP-16) | `mapcheck.py:344` | size counts match the map | the `By size` line is found by a substring test, so extra text after the counts passes | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 43 (MAP-16) | `mapcheck.py:346-356` | table rows match the map | only the row count is compared with the story count | row says the rows are counted, not compared |
-| 1n | 44 (MAP-17) | `mapcheck.py:365-372` | a repository to link | a repository the config names | row says so |
-| 1n | 49 (MAP-22) | `mapcheck.py:473-475` | the generated branch-role lines are the one allowed place | any `PLAN.md` line of the shape `- ... is ... (from ...)` is exempt | row names the shape |
-| 1n | 46 (MAP-19) | `mapcheck.py:419` | repeats the render test | a problem whose context holds "dash" is dropped, so only the bare-number test remains | sentence says so |
-| 1n | 65 (Stops) | `workmap.py:313-316` | only a cycle fails with no code | a task id two pairs would share also fails with exit 1 and no code | sentence added |
-| 2n | 44 (MAP-17) | `mapcheck.py:374` | a text the build shortened is exempt | a fenced worker text ending in `...` before its closing sign is exempt too | row says so |
-| 2n | 33 (MAP-6) | `mapcheck.py:133` | people in a between-people check are the exceptions | a plain substring test over the whole start text | row says so |
-| 3n | 29 (MAP-2) | `mapcheck.py:59-67` | an `include` ruling exempts the issue | the exemption is from the iteration test only | row says so |
-
-Left after the last read (notes, or a code question for the owner): MAP-3's parenthetical copies the code's own message wording; `E-ITER-OVERWRITE-REFUSED` reaches these verbs only after an earlier stop (`state.py:179-192`); `ruling add` checks an `assignee-remove` login against `ongoing.tsv` while `build map` and MAP-12 read `issues.tsv` (code question); MAP-19 drops any problem whose 25-character context holds the word "dash" (`mapcheck.py:419`, code question); MAP-4 would flag a self-edge that `lanes_for` ignores (code question).
-
-## refs/select.md (Task 2)
-
-Code read: `scripts/lib/selection.py` (all of it), `rulings.py`, `writeplan.py`, `state.py`, `snapshot.py`, the `select` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B4 (rule 3, an include skips rules 4 to 14, `selection.py:164-165`): held, fixed (the read then showed that rule 16 leaves an owner-added issue in, so only rule 15 can put it out). B6 (the approver's quoted words are also required when the approver records an approver-or-cited kind, `rulings.py:250-259`): held, fixed; `answer` is in the same list (`vocabulary.json:39-46`). MS-D13 (rules 15 and 16 act only on issues still in, `selection.py:237-238`): held, fixed. Sibling sentence of B13 at `select.md:39` ("the other is a ruled `assignee-remove`"): held, fixed: the Iteration of a `move` ruling and a ruled `assignee-remove` login are the two writes over a set value, and the Status is also written over `Backlog`, which the code counts as not set (`writeplan.py:4-7, 409`); a first fix of this task said three writes over a set value, and the task review showed that false against `writeplan.py:4-7`, so it was corrected. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 5, by read 2: 1, by read 3: 3 (three reads, the cap). All 9 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 15 (rule 3) | `selection.py:251-256` | only rules 15 and 16 can still put an include out | rule 16 leaves an `owner-added` issue in; only rule 15 can put it out | row says so |
-| 1 | 27 (rule 15) | `selection.py:113-119` | the stricter of the config and the live read | an unknown or missing live read leaves the config value; a repository missing from the access map counts as none | clause added |
-| 1 | 33 (guarantees) | `selection.py:270-274` | accounting: in plus out is all, no closed issue in, second pass equal | also every reason is in the closed list of its side | clause added |
-| 1 | 19 (rule 7) | `selection.py:59-69, 299-319` | authors of the pull requests that close or name it | only those `ongoing.tsv` lists as `closes:` or `names:`, read from the current snapshot (none without one); a branch with no slash adds no login | clause added |
-| 1 | 47 (Stops) | `iterplan.py:1534`, `state.py:179-192, 716-723`, `rulings.py:55` | `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID`, `E-ITER-RUN-LOCKED` are stops of `select` | `select` checks no file it writes, so the overwrite code appears only with an earlier stop; the ruling code is raised by `ruling add`; a missing `facts.json` is `E-ITER-RUN-NOT-FOUND` | sentence rewritten |
-| 2 | 39 (rulings) | `vocabulary.json:382-411`, `state.py:410` | a `person` ruling is read by rule 15 | the kind is listed under wave 6 only, so it marks wave 6 stale and not wave 5 | clause added |
-| 3 | 5 | `selection.py:353-358, 379-383`, `rulings.py:197-221` | card dependencies and `dependency` rulings are hard prerequisites | only a card's `hard-depends-on` token or a `dependency` ruling value of the form of a story key counts; another form is ignored without a message (the other sources are not filtered by form) | clause added |
-| 3 | 39 (rulings) | `writeplan.py:488-490, 492-508, 556-558` | a `move` ruling writes the Iteration at `apply` | only when the Iteration write is on and the issue is open in the live read; a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board (`writeplan.py:488-508`) | clause added |
-| 3 | 47 (Stops) | `iterplan.py:192-204, 391-393` | a run without `facts.json` is `E-ITER-RUN-NOT-FOUND` | a missing or unreadable `config.lock.json` and a missing run folder give it too (exit 2); a missing `--run` is `E-ITER-USAGE` | sentence rewritten |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 15 (rule 3) | `selection.py:167-170` | "older iteration" and a list of skipped rules without carried over and the fit rule | rule 4 is any other iteration; rules 5 and 14 are skipped too | list completed |
-| 1n | 5 | `selection.py:322-401` | the facts come from the cards, themes, link tables and a few files | also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv`, `live/plan-facts.tsv` | list completed |
-| 2n | 24, 25 (rules 12, 13) | `selection.py:100-110` | a question of the card | only a line of `open-questions` with exactly three parts separated by a bar counts | clause added to rule 12 |
-| 2n | 28 (rule 16) | `selection.py:244-256` | the detail says it starts after the prerequisite | with several prerequisites the detail names the last in plain string order | clause added |
-| 3n | 5 | `selection.py:353-378` | the link tables | `plan/buckets.md`, `plan/link-dependencies.tsv` and `blocked-by.tsv` | files named |
-
-Left after the last read (notes, or a code question for the owner): the verb refuses with exit 1 and no `plan/selection.tsv`, but a record line and a receipt are still written (wording of "nothing written"); `ruling add` neither requires a cited source nor limits `dependency` to the session (`rulings.py:243-259`); a `person` ruling does not mark wave 5 stale although `select` reads it (`data/vocabulary.json:382-411`, code question M-4 for the owner); rule 5 and rule 3 return at once so later rules never run for them (the text states it for rule 3 only).
-
-## refs/assign.md (Task 3)
-
-Code read: `scripts/lib/assignment.py` (all of it), `rulings.py`, `selection.py` (`effective_access`, `writers`, `evidence_logins`, `pull_authors`, `latest`, `load_inputs`), `snapshot.py` (how assignees and branches are written), `config.py` (light profile), `state.py`, the `assign` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B9 (the `dependency` tag counts any state but `closed`, a prerequisite with no state included, `assignment.py:67-71`): held, fixed. AL-D2 (rule 5 depends on pair order, `assignment.py:216-226`): held, fixed. AL-D3 (rule 6 ties break by theme name and count only selected stories, `assignment.py:233-235`): held, fixed. AL-D4 (a `theme-owner` ruling needs a key and an active person, `assignment.py:238-243`): held, fixed. Sibling sentence from the review of the plan (`assign.md:26, 59` omit the approver's quoted words for a `person` ruling, `rulings.py:255-259`): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 6, by read 2: 3, by read 3: 4 (three reads, the cap). All 13 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 27 (rule 2) | `selection.py:62-64, 309-316` | the evidence is read in that order, the first candidate login wins | the authors of several pull requests come sorted by login | clause added |
-| 1 | 59 | `selection.py:131-148`, `rulings.py:160-166` | `select` puts the story out as `no-writer` when the named person cannot write | also when the person is not active or lacks a capability the card needs; the light profile is not tested | sentence rewritten |
-| 1 | 55 | `assignment.py:202-207, 103-117` | fix the input with a `person` ruling | candidates never read a ruling, so a `person` ruling does not make anyone a candidate | remedy rewritten |
-| 1 | 18 | `config.py:446-457`, `assignment.py:124-128` | the maximum number of stories "when one is set" | the config requires both light-profile maxima as integers | wording says the config requires both |
-| 1 | 67 (Stops) | `iterplan.py:1537-1579`, `rulings.py:55` | `E-ITER-RULING-INVALID` is a stop of `assign` | raised by `ruling add` only | sentence rewritten |
-| 1 | 67 (Stops) | `iterplan.py:253, 401-402`, `state.py:716-723` | `E-ITER-OVERWRITE-REFUSED` is a stop of `assign` | `assign` checks no file it writes and has no `--rebuild`; the code appears only with an earlier stop; `E-ITER-RUN-NOT-FOUND` and `E-ITER-USAGE` are not listed | sentence rewritten |
-| 2 | 29 (rule 4) | `snapshot.py:62-63`, `assignment.py:159-162` | the first candidate already assigned on GitHub | the assignees are kept sorted, not in GitHub's order | clause added |
-| 2 | 27 (rule 2) | `snapshot.py:436, 464, 478` | order of the groups only | the assignees and the matching branches are sorted too | clause added |
-| 2 | 67 (Stops) | `iterplan.py:199-204, 647-653`, `state.py:111-112` | a missing run folder or `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | a missing `state.json` and a missing `facts.json` give it too | list completed |
-| 3 | 67 (Stops) | `iterplan.py:199-204`, `config.py:90-102`, `iterplan.py:61-71` | an invalid `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | one that is not valid JSON is; one that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); both are checked before wave 5 | sentence rewritten |
-| 3 | 30 (rule 5) | `assignment.py:216-226` | a story with two placed partners of different owners follows the first pair whose owner is a candidate | the pairs are swept in file order and a story takes the first partner already placed when its pair is met | clause rewritten |
-| 3 | 29, 27 (rules 4, 2) | `snapshot.py:62-63, 434-436`, `selection.py:309-316` | alphabetical order of login | plain sorted order (upper case before lower case); branches by full branch name | clause rewritten |
-| 3 | 27 (rule 2) | `selection.py:299-319` | where the authors come from not stated | read from the current snapshot (none without one); login matching ignores case | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 55 | `iterplan.py:1556-1557` | the message names the first story | the result line gives `first` and the count; the message holds no key | wording says the result line |
-| 1n | 10 | `assignment.py:298-300, 324-327` | the receipt lists such owner and repository pairs | only for the owner a story was finally given | clause added |
-| 1n | 59 | `rulings.py:167-171` | a `theme-owner` ruling names a theme | the key is only checked as non-empty; a name no theme has is ignored by `assign` | sentence added |
-| 2n | 16 | `selection.py:353-383` | a hard prerequisite of the story | the sources are those of `refs/select.md` | pointer added |
-| 3n | 3 | `iterplan.py:1549-1562` | `assign` writes `plan/assignment.tsv` and `plan/themes.tsv` | on `E-ITER-NO-OWNER` it returns before either write | sentence says both are written only when every story has a candidate |
-
-Left after the last read (notes, or a code question for the owner): the `permission` light tag never changes a result because any gate other than `none` already fails the light profile (`assignment.py:83-84, 96-99`); `LIGHT_TAGS` in `assignment.py:20-22` is defined and not used; `assignment.py:128` handles a null `max_stories` that the config refuses; G7 appears in `SKILL.md` and the ref with no code behind the name.
-
-## refs/dependencies.md (Task 4)
-
-Code read: `scripts/lib/themes.py` (`parse_dependencies`, `find_cycle`, `check_text`), `selection.py` (hard-edge loading, rule 16), `workmap.py` (`load_inputs`, `lanes_for`, `start_info`), `live.py` (`planned_keys`, `projection`, `drift`, `read`, `write`), the `check buckets`, `build map` and `live` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B10 (a `merge-scope` pair orders two stories only when that closes no cycle, otherwise it is skipped, `workmap.py:148-160`): held, fixed. AL-D9 (the drift compares every plan-facts column except `evidence`, not only open blockers, `live.py:32, 125-145`): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 6, by read 2: 0 (two reads; the last found none that matters). All 6 of read 1 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 35 | `themes.py:290-291, 300-304` | a line that does not parse or names an unknown key fails | a story that waits for itself also fails (`a story cannot wait for itself`) and, for a kind of the cycle check, gives `E-ITER-CYCLE` | sentence added |
-| 1 | 38 | `workmap.py:619-621, 634-667, 207-209` | each edge adds a note, a wait or a start line | the map keeps one edge per story, prerequisite and kind; the first source read wins and a later copy loses its scope, condition and evidence; two `after-state` lines keep the first | sentence added |
-| 1 | 38 | `workmap.py:244-259` | an edge to another owner becomes a start check "between people" | a `merge-scope` pair between two owners adds that check for the later story only | sentence added |
-| 1 | 39 | `live.py:39-58` | `live` reads each planned story | it reads the stories of `plan/map.json` (or the selected rows without a map), every open issue assigned to a login whose person has left, and every key a `move` ruling sends to another iteration | list added |
-| 1 | 39 | `live.py:246, 255-263`, `iterplan.py:1759-1777` | a change is reported once | an issue opened since the snapshot is reported on every `live` until a new snapshot is pulled, because a live read does not update `keys.tsv` | sentence rewritten |
-| 1 | 39 | `live.py:246, 259` | an issue has opened since the snapshot | only an issue of a repository in scope | clause added |
-
-Fixes made from the notes part of read 1: none; the notes concern wording that changes no condition, or detail that `refs/map.md` states.
-
-Left after the last read (notes only): the spacing around the bar in a dependency line is not enforced (the code splits on a bare bar and strips); the cycle message lists every story the lane build could not place, not only the cycle members (`workmap.py:190`); `check buckets` stops at once when the Themes section has no theme block, so the dependency checks do not run then (`themes.py:212-213`); `live` also writes the full read files and fails with exit 1 when `keys.tsv` or a plan file is missing (`iterplan.py:1731-1742`), and `--require-fresh` exits 4 with `E-ITER-LIVE-STALE`.
-
-## refs/themes.md (Task 5)
-
-Code read: `scripts/lib/themes.py` (`check_file`, `check_text`, `parse_themes`, `parse_dependencies`, `find_cycle`, `stub_text`), `cards.py` (`batch_state`, `flip_when_quiet`), `workers.py` (the byte-for-byte flip check), `state.py` (`check_overwrite`, `quiet_status`, `ends_3`), `config.py` (feature ids and listed themes), `rulings.py` (`feature` ruling), the `prepare merge` and `check buckets` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B11 (what `check buckets` refuses and the quiet and deadline rule): held, fixed. AL-D10 (the theme and dependency rules the checker applies that the ref left out): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 2 (three reads, the most allowed; read 3 found two Medium items, both fixed, and no Blocking one). All 10 held. The per-read split of the first eight is by change group below, because I wrote this section after the fact and did not keep each read's own numbering.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 or 2 | 5 | `iterplan.py:401-403, 1118-1131`, `state.py:640-659` | `prepare merge` refuses until wave 2 has ended, then the overwrite check | the overwrite check runs first (exit 4), and only for a worker record that is `started` or `filled` | order and exit code added |
-| 1 or 2 | 6 | `themes.py:310-320`, `cards.py:356-364`, `workers.py:435-462` | `check buckets` flips after quiet time | it refuses when the file is missing, a fill marker is left, no stub was recorded, or the text outside the markers changed (the first-line flip is the one allowed change) | refusal list added |
-| 1 or 2 | 6 | `state.py:754-762`, `cards.py:436-451` | flips only after quiet | it exits 1 while the file is changing (`quiet_seconds`) and when the file is unchanged since the worker started for `worker_deadline_minutes`; a foreign `Status: complete` is put back to `Status: incomplete` | quiet, deadline and reset rules added |
-| 1 or 2 | 10 | `themes.py:211-213, 228-236, 117-127` | every issue in exactly one theme, as a row with a rank | at least one `### Theme:` block; a key in two themes or in none fails; the same key twice in one theme fails; rank has no leading zero; the row starts with `- ` and has exactly three parts | clauses added |
-| 1 or 2 | 11 | `themes.py:111, 114, 263-266` | one `feature` and one `feature_reason` | also at most one `evidence` line (a second line of any of the three fails) | clause added |
-| 1 or 2 | 12 | `themes.py:254-262, 267-270` | a listed theme is never in another feature; a theme in `other` has reason `none` | a listed theme keeps reason `listed`; `listed` is refused for an unlisted theme; a theme is in `other` exactly when its reason is `none` | sentence rewritten |
-| 1 or 2 | 14 | `themes.py:174-201, 288-289, 321-329` | there is no cycle; keys of this run | keys of the form of a story key that the snapshot knows (`manifest.tsv`, `keys.tsv`, `known.tsv`); the cycle check covers `hard`, `partial`, `completion` and `planned-order` only, so a loop of `conditional` or `after-state` lines passes | two clauses added |
-| 1 or 2 | 16 | `iterplan.py:1194-1199`, `state.py:500-529` | a failed check prints each problem | it prints `problems`, `first` and `code`; the full list is in the `errors` of the receipt | sentence rewritten |
-| 3 | 5 | `iterplan.py:1130-1131`, `state.py:640-659` | `--rebuild` backs the file up and resets the wave 3 worker records | only the backup depends on `--rebuild`; the reset runs whenever any wave 3 worker record exists, in any state | clause rewritten |
-| 3 | 6 | `cards.py:436-443`, `iterplan.py:1193-1200` | a foreign `Status: complete` is put back to `Status: incomplete` | only on a call where every content check passed; a failed content check leaves the first line alone | clause added |
-
-Fixes made from the notes part of read 3: the garbled deadline clause ("`worker_deadline_minutes` of the same file have passed") now says the file has not changed since the worker started and the deadline has passed since the worker started.
-
-Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the duplicate-line sentence now says a second line fails only when the first held text (`themes.py:114`), and a sentence says a waiting or reset call prints `waiting`, `why` and `file`. The QA reviewer's note that the first eight rows carry "1 or 2" instead of one read number stands: the split was not kept.
-
-Left after the last read (notes only): an indented `- ` line in `## Dependencies` is skipped silently; a dependency line with an empty field reports "does not parse", not the evidence message; any theme name ending in `/<digits>` counts as a part and parts share one feature and reason even when no theme was split (`themes.py:271-275`); when no theme block exists the single problem is reported and the dependency checks do not run; the wait and reset failures of `check buckets` print `waiting`, `why` and `file` instead of `problems` and `first` (`iterplan.py:1202-1209`).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index bef1c23b1..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,226 +0,0 @@
-Status: STUB
-
-# Drift sweep, I-2d: independent reads of each ref
-
-
-Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref. Row columns: read number, text line (of the ref before that read's fix), code (file and lines), what the text said, what the code does, what changed. A fix made from a read's "notes" part is a row too, with read number followed by "n".
-
-## refs/map.md (Task 1)
-
-Code read: `scripts/lib/mapcheck.py` (every `map_N` and `check`), `workmap.py`, `planrecord.py`, `render.py`, `assignment.py`, `rulings.py`, `selection.py`, the `build map` and `check map` verbs of `scripts/iterplan.py`.
-
-Verification rows owned: B5 (MAP-10 gate test only when the gate is not `none`, `mapcheck.py:212`): held, fixed. MS-D1 (every check can fail with "the check could not read the map", `mapcheck.py:621-637`): held, fixed. MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, `mapcheck.py:149-154`): held, fixed. MS-D5 (MAP-22 substring match, overviews have no allowed place, `mapcheck.py:473-480`): held, fixed. Text lines below are the lines of `refs/map.md` before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 3 (three reads, the cap). All 11 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 20, 29 (MAP-2) | `mapcheck.py:59` | every story is open | open is read from `keys.tsv`; a story it does not hold counts as open | row says "(by `keys.tsv`)"; sentence says it |
-| 1 | 48 (MAP-21) | `mapcheck.py:17-19, 442-449` | minutes, hours, days, weeks, months, h, d, w; sources "cards" | also min, hr and decimals; "cards" is only `fit-reason` of a story in the map | row lists the forms and the five texts read |
-| 1 | 22 | `mapcheck.py:627-633` | a failed read is never a crash | only `KeyError`, `IndexError`, `TypeError`, `ValueError`, `StopIteration` are caught | sentence names them and says others are not caught |
-| 1 | 18 | `planrecord.py:82-108` | a bare number fails `build map` and MAP-19 | `build map` rewrites `#123`, `PR 123` and wide dashes, then refuses only a bare number that is left | sentence rewritten |
-| 2 | 20 | `selection.py:333-347` | board iteration source not stated | the live read overrides the snapshot's board iteration | sentence says so |
-| 2 | 47 (MAP-20) | `mapcheck.py:20-22` | a stamp with a space | the stamp may have `T` between date and time | row names both forms |
-| 2 | 12 | `workmap.py:463-466` | most direct dependents (edges, any owner) | counts one per edge, so a dependent with two edges counts twice | wording says so |
-| 2 | 14 | `workmap.py:219-229, 230-232, 260-263` | blocking is the story before it in its lane | the start line names the lane predecessor only with no same-owner prerequisite; a `partial` edge adds a note and, across owners, a between-people check | sentence rewritten |
-| 3 | 12 | `workmap.py:23-31, 103-113` | order by the listed values only | no Priority sorts after Low, no kind counts as `chore`, an unknown kind or size sorts last, no Complexity sorts after Complex | sentence added |
-| 3 | 11 | `workmap.py:331-336` | a proposal exists for a task below `tasks.min_stories`, into the largest task | the largest task itself never gets a proposal | clause added |
-| 3 | 43 (MAP-16) | `mapcheck.py:344` | size counts match the map | the `By size` line is found by a substring test, so extra text after the counts passes | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 43 (MAP-16) | `mapcheck.py:346-356` | table rows match the map | only the row count is compared with the story count | row says the rows are counted, not compared |
-| 1n | 44 (MAP-17) | `mapcheck.py:365-372` | a repository to link | a repository the config names | row says so |
-| 1n | 49 (MAP-22) | `mapcheck.py:473-475` | the generated branch-role lines are the one allowed place | any `PLAN.md` line of the shape `- ... is ... (from ...)` is exempt | row names the shape |
-| 1n | 46 (MAP-19) | `mapcheck.py:419` | repeats the render test | a problem whose context holds "dash" is dropped, so only the bare-number test remains | sentence says so |
-| 1n | 65 (Stops) | `workmap.py:313-316` | only a cycle fails with no code | a task id two pairs would share also fails with exit 1 and no code | sentence added |
-| 2n | 44 (MAP-17) | `mapcheck.py:374` | a text the build shortened is exempt | a fenced worker text ending in `...` before its closing sign is exempt too | row says so |
-| 2n | 33 (MAP-6) | `mapcheck.py:133` | people in a between-people check are the exceptions | a plain substring test over the whole start text | row says so |
-| 3n | 29 (MAP-2) | `mapcheck.py:59-67` | an `include` ruling exempts the issue | the exemption is from the iteration test only | row says so |
-
-Left after the last read (notes, or a code question for the owner): MAP-3's parenthetical copies the code's own message wording; `E-ITER-OVERWRITE-REFUSED` reaches these verbs only after an earlier stop (`state.py:179-192`); `ruling add` checks an `assignee-remove` login against `ongoing.tsv` while `build map` and MAP-12 read `issues.tsv` (code question); MAP-19 drops any problem whose 25-character context holds the word "dash" (`mapcheck.py:419`, code question); MAP-4 would flag a self-edge that `lanes_for` ignores (code question).
-
-## refs/select.md (Task 2)
-
-Code read: `scripts/lib/selection.py` (all of it), `rulings.py`, `writeplan.py`, `state.py`, `snapshot.py`, the `select` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B4 (rule 3, an include skips rules 4 to 14, `selection.py:164-165`): held, fixed (the read then showed that rule 16 leaves an owner-added issue in, so only rule 15 can put it out). B6 (the approver's quoted words are also required when the approver records an approver-or-cited kind, `rulings.py:250-259`): held, fixed; `answer` is in the same list (`vocabulary.json:39-46`). MS-D13 (rules 15 and 16 act only on issues still in, `selection.py:237-238`): held, fixed. Sibling sentence of B13 at `select.md:39` ("the other is a ruled `assignee-remove`"): held, fixed: the Iteration of a `move` ruling and a ruled `assignee-remove` login are the two writes over a set value, and the Status is also written over `Backlog`, which the code counts as not set (`writeplan.py:4-7, 409`); a first fix of this task said three writes over a set value, and the task review showed that false against `writeplan.py:4-7`, so it was corrected. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 5, by read 2: 1, by read 3: 3 (three reads, the cap). All 9 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 15 (rule 3) | `selection.py:251-256` | only rules 15 and 16 can still put an include out | rule 16 leaves an `owner-added` issue in; only rule 15 can put it out | row says so |
-| 1 | 27 (rule 15) | `selection.py:113-119` | the stricter of the config and the live read | an unknown or missing live read leaves the config value; a repository missing from the access map counts as none | clause added |
-| 1 | 33 (guarantees) | `selection.py:270-274` | accounting: in plus out is all, no closed issue in, second pass equal | also every reason is in the closed list of its side | clause added |
-| 1 | 19 (rule 7) | `selection.py:59-69, 299-319` | authors of the pull requests that close or name it | only those `ongoing.tsv` lists as `closes:` or `names:`, read from the current snapshot (none without one); a branch with no slash adds no login | clause added |
-| 1 | 47 (Stops) | `iterplan.py:1534`, `state.py:179-192, 716-723`, `rulings.py:55` | `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID`, `E-ITER-RUN-LOCKED` are stops of `select` | `select` checks no file it writes, so the overwrite code appears only with an earlier stop; the ruling code is raised by `ruling add`; a missing `facts.json` is `E-ITER-RUN-NOT-FOUND` | sentence rewritten |
-| 2 | 39 (rulings) | `vocabulary.json:382-411`, `state.py:410` | a `person` ruling is read by rule 15 | the kind is listed under wave 6 only, so it marks wave 6 stale and not wave 5 | clause added |
-| 3 | 5 | `selection.py:353-358, 379-383`, `rulings.py:197-221` | card dependencies and `dependency` rulings are hard prerequisites | only a card's `hard-depends-on` token or a `dependency` ruling value of the form of a story key counts; another form is ignored without a message (the other sources are not filtered by form) | clause added |
-| 3 | 39 (rulings) | `writeplan.py:488-490, 492-508, 556-558` | a `move` ruling writes the Iteration at `apply` | only when the Iteration write is on and the issue is open in the live read; a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board (`writeplan.py:488-508`) | clause added |
-| 3 | 47 (Stops) | `iterplan.py:192-204, 391-393` | a run without `facts.json` is `E-ITER-RUN-NOT-FOUND` | a missing or unreadable `config.lock.json` and a missing run folder give it too (exit 2); a missing `--run` is `E-ITER-USAGE` | sentence rewritten |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 15 (rule 3) | `selection.py:167-170` | "older iteration" and a list of skipped rules without carried over and the fit rule | rule 4 is any other iteration; rules 5 and 14 are skipped too | list completed |
-| 1n | 5 | `selection.py:322-401` | the facts come from the cards, themes, link tables and a few files | also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv`, `live/plan-facts.tsv` | list completed |
-| 2n | 24, 25 (rules 12, 13) | `selection.py:100-110` | a question of the card | only a line of `open-questions` with exactly three parts separated by a bar counts | clause added to rule 12 |
-| 2n | 28 (rule 16) | `selection.py:244-256` | the detail says it starts after the prerequisite | with several prerequisites the detail names the last in plain string order | clause added |
-| 3n | 5 | `selection.py:353-378` | the link tables | `plan/buckets.md`, `plan/link-dependencies.tsv` and `blocked-by.tsv` | files named |
-
-Left after the last read (notes, or a code question for the owner): the verb refuses with exit 1 and no `plan/selection.tsv`, but a record line and a receipt are still written (wording of "nothing written"); `ruling add` neither requires a cited source nor limits `dependency` to the session (`rulings.py:243-259`); a `person` ruling does not mark wave 5 stale although `select` reads it (`data/vocabulary.json:382-411`, code question M-4 for the owner); rule 5 and rule 3 return at once so later rules never run for them (the text states it for rule 3 only).
-
-## refs/assign.md (Task 3)
-
-Code read: `scripts/lib/assignment.py` (all of it), `rulings.py`, `selection.py` (`effective_access`, `writers`, `evidence_logins`, `pull_authors`, `latest`, `load_inputs`), `snapshot.py` (how assignees and branches are written), `config.py` (light profile), `state.py`, the `assign` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B9 (the `dependency` tag counts any state but `closed`, a prerequisite with no state included, `assignment.py:67-71`): held, fixed. AL-D2 (rule 5 depends on pair order, `assignment.py:216-226`): held, fixed. AL-D3 (rule 6 ties break by theme name and count only selected stories, `assignment.py:233-235`): held, fixed. AL-D4 (a `theme-owner` ruling needs a key and an active person, `assignment.py:238-243`): held, fixed. Sibling sentence from the review of the plan (`assign.md:26, 59` omit the approver's quoted words for a `person` ruling, `rulings.py:255-259`): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 6, by read 2: 3, by read 3: 4 (three reads, the cap). All 13 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 27 (rule 2) | `selection.py:62-64, 309-316` | the evidence is read in that order, the first candidate login wins | the authors of several pull requests come sorted by login | clause added |
-| 1 | 59 | `selection.py:131-148`, `rulings.py:160-166` | `select` puts the story out as `no-writer` when the named person cannot write | also when the person is not active or lacks a capability the card needs; the light profile is not tested | sentence rewritten |
-| 1 | 55 | `assignment.py:202-207, 103-117` | fix the input with a `person` ruling | candidates never read a ruling, so a `person` ruling does not make anyone a candidate | remedy rewritten |
-| 1 | 18 | `config.py:446-457`, `assignment.py:124-128` | the maximum number of stories "when one is set" | the config requires both light-profile maxima as integers | wording says the config requires both |
-| 1 | 67 (Stops) | `iterplan.py:1537-1579`, `rulings.py:55` | `E-ITER-RULING-INVALID` is a stop of `assign` | raised by `ruling add` only | sentence rewritten |
-| 1 | 67 (Stops) | `iterplan.py:253, 401-402`, `state.py:716-723` | `E-ITER-OVERWRITE-REFUSED` is a stop of `assign` | `assign` checks no file it writes and has no `--rebuild`; the code appears only with an earlier stop; `E-ITER-RUN-NOT-FOUND` and `E-ITER-USAGE` are not listed | sentence rewritten |
-| 2 | 29 (rule 4) | `snapshot.py:62-63`, `assignment.py:159-162` | the first candidate already assigned on GitHub | the assignees are kept sorted, not in GitHub's order | clause added |
-| 2 | 27 (rule 2) | `snapshot.py:436, 464, 478` | order of the groups only | the assignees and the matching branches are sorted too | clause added |
-| 2 | 67 (Stops) | `iterplan.py:199-204, 647-653`, `state.py:111-112` | a missing run folder or `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | a missing `state.json` and a missing `facts.json` give it too | list completed |
-| 3 | 67 (Stops) | `iterplan.py:199-204`, `config.py:90-102`, `iterplan.py:61-71` | an invalid `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | one that is not valid JSON is; one that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); both are checked before wave 5 | sentence rewritten |
-| 3 | 30 (rule 5) | `assignment.py:216-226` | a story with two placed partners of different owners follows the first pair whose owner is a candidate | the pairs are swept in file order and a story takes the first partner already placed when its pair is met | clause rewritten |
-| 3 | 29, 27 (rules 4, 2) | `snapshot.py:62-63, 434-436`, `selection.py:309-316` | alphabetical order of login | plain sorted order (upper case before lower case); branches by full branch name | clause rewritten |
-| 3 | 27 (rule 2) | `selection.py:299-319` | where the authors come from not stated | read from the current snapshot (none without one); login matching ignores case | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 55 | `iterplan.py:1556-1557` | the message names the first story | the result line gives `first` and the count; the message holds no key | wording says the result line |
-| 1n | 10 | `assignment.py:298-300, 324-327` | the receipt lists such owner and repository pairs | only for the owner a story was finally given | clause added |
-| 1n | 59 | `rulings.py:167-171` | a `theme-owner` ruling names a theme | the key is only checked as non-empty; a name no theme has is ignored by `assign` | sentence added |
-| 2n | 16 | `selection.py:353-383` | a hard prerequisite of the story | the sources are those of `refs/select.md` | pointer added |
-| 3n | 3 | `iterplan.py:1549-1562` | `assign` writes `plan/assignment.tsv` and `plan/themes.tsv` | on `E-ITER-NO-OWNER` it returns before either write | sentence says both are written only when every story has a candidate |
-
-Left after the last read (notes, or a code question for the owner): the `permission` light tag never changes a result because any gate other than `none` already fails the light profile (`assignment.py:83-84, 96-99`); `LIGHT_TAGS` in `assignment.py:20-22` is defined and not used; `assignment.py:128` handles a null `max_stories` that the config refuses; G7 appears in `SKILL.md` and the ref with no code behind the name.
-
-## refs/dependencies.md (Task 4)
-
-Code read: `scripts/lib/themes.py` (`parse_dependencies`, `find_cycle`, `check_text`), `selection.py` (hard-edge loading, rule 16), `workmap.py` (`load_inputs`, `lanes_for`, `start_info`), `live.py` (`planned_keys`, `projection`, `drift`, `read`, `write`), the `check buckets`, `build map` and `live` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B10 (a `merge-scope` pair orders two stories only when that closes no cycle, otherwise it is skipped, `workmap.py:148-160`): held, fixed. AL-D9 (the drift compares every plan-facts column except `evidence`, not only open blockers, `live.py:32, 125-145`): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 6, by read 2: 0 (two reads; the last found none that matters). All 6 of read 1 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 35 | `themes.py:290-291, 300-304` | a line that does not parse or names an unknown key fails | a story that waits for itself also fails (`a story cannot wait for itself`) and, for a kind of the cycle check, gives `E-ITER-CYCLE` | sentence added |
-| 1 | 38 | `workmap.py:619-621, 634-667, 207-209` | each edge adds a note, a wait or a start line | the map keeps one edge per story, prerequisite and kind; the first source read wins and a later copy loses its scope, condition and evidence; two `after-state` lines keep the first | sentence added |
-| 1 | 38 | `workmap.py:244-259` | an edge to another owner becomes a start check "between people" | a `merge-scope` pair between two owners adds that check for the later story only | sentence added |
-| 1 | 39 | `live.py:39-58` | `live` reads each planned story | it reads the stories of `plan/map.json` (or the selected rows without a map), every open issue assigned to a login whose person has left, and every key a `move` ruling sends to another iteration | list added |
-| 1 | 39 | `live.py:246, 255-263`, `iterplan.py:1759-1777` | a change is reported once | an issue opened since the snapshot is reported on every `live` until a new snapshot is pulled, because a live read does not update `keys.tsv` | sentence rewritten |
-| 1 | 39 | `live.py:246, 259` | an issue has opened since the snapshot | only an issue of a repository in scope | clause added |
-
-Fixes made from the notes part of read 1: none; the notes concern wording that changes no condition, or detail that `refs/map.md` states.
-
-Left after the last read (notes only): the spacing around the bar in a dependency line is not enforced (the code splits on a bare bar and strips); the cycle message lists every story the lane build could not place, not only the cycle members (`workmap.py:190`); `check buckets` stops at once when the Themes section has no theme block, so the dependency checks do not run then (`themes.py:212-213`); `live` also writes the full read files and fails with exit 1 when `keys.tsv` or a plan file is missing (`iterplan.py:1731-1742`), and `--require-fresh` exits 4 with `E-ITER-LIVE-STALE`.
-
-## refs/themes.md (Task 5)
-
-Code read: `scripts/lib/themes.py` (`check_file`, `check_text`, `parse_themes`, `parse_dependencies`, `find_cycle`, `stub_text`), `cards.py` (`batch_state`, `flip_when_quiet`), `workers.py` (the byte-for-byte flip check), `state.py` (`check_overwrite`, `quiet_status`, `ends_3`), `config.py` (feature ids and listed themes), `rulings.py` (`feature` ruling), the `prepare merge` and `check buckets` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B11 (what `check buckets` refuses and the quiet and deadline rule): held, fixed. AL-D10 (the theme and dependency rules the checker applies that the ref left out): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 2 (three reads, the most allowed; read 3 found two Medium items, both fixed, and no Blocking one). All 10 held. The per-read split of the first eight is by change group below, because I wrote this section after the fact and did not keep each read's own numbering.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 or 2 | 5 | `iterplan.py:401-403, 1118-1131`, `state.py:640-659` | `prepare merge` refuses until wave 2 has ended, then the overwrite check | the overwrite check runs first (exit 4), and only for a worker record that is `started` or `filled` | order and exit code added |
-| 1 or 2 | 6 | `themes.py:310-320`, `cards.py:356-364`, `workers.py:435-462` | `check buckets` flips after quiet time | it refuses when the file is missing, a fill marker is left, no stub was recorded, or the text outside the markers changed (the first-line flip is the one allowed change) | refusal list added |
-| 1 or 2 | 6 | `state.py:754-762`, `cards.py:436-451` | flips only after quiet | it exits 1 while the file is changing (`quiet_seconds`) and when the file is unchanged since the worker started for `worker_deadline_minutes`; a foreign `Status: complete` is put back to `Status: incomplete` | quiet, deadline and reset rules added |
-| 1 or 2 | 10 | `themes.py:211-213, 228-236, 117-127` | every issue in exactly one theme, as a row with a rank | at least one `### Theme:` block; a key in two themes or in none fails; the same key twice in one theme fails; rank has no leading zero; the row starts with `- ` and has exactly three parts | clauses added |
-| 1 or 2 | 11 | `themes.py:111, 114, 263-266` | one `feature` and one `feature_reason` | also at most one `evidence` line (a second line of any of the three fails) | clause added |
-| 1 or 2 | 12 | `themes.py:254-262, 267-270` | a listed theme is never in another feature; a theme in `other` has reason `none` | a listed theme keeps reason `listed`; `listed` is refused for an unlisted theme; a theme is in `other` exactly when its reason is `none` | sentence rewritten |
-| 1 or 2 | 14 | `themes.py:174-201, 288-289, 321-329` | there is no cycle; keys of this run | keys of the form of a story key that the snapshot knows (`manifest.tsv`, `keys.tsv`, `known.tsv`); the cycle check covers `hard`, `partial`, `completion` and `planned-order` only, so a loop of `conditional` or `after-state` lines passes | two clauses added |
-| 1 or 2 | 16 | `iterplan.py:1194-1199`, `state.py:500-529` | a failed check prints each problem | it prints `problems`, `first` and `code`; the full list is in the `errors` of the receipt | sentence rewritten |
-| 3 | 5 | `iterplan.py:1130-1131`, `state.py:640-659` | `--rebuild` backs the file up and resets the wave 3 worker records | only the backup depends on `--rebuild`; the reset runs whenever any wave 3 worker record exists, in any state | clause rewritten |
-| 3 | 6 | `cards.py:436-443`, `iterplan.py:1193-1200` | a foreign `Status: complete` is put back to `Status: incomplete` | only on a call where every content check passed; a failed content check leaves the first line alone | clause added |
-
-Fixes made from the notes part of read 3: the garbled deadline clause ("`worker_deadline_minutes` of the same file have passed") now says the file has not changed since the worker started and the deadline has passed since the worker started.
-
-Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the duplicate-line sentence now says a second line fails only when the first held text (`themes.py:114`), and a sentence says a waiting or reset call prints `waiting`, `why` and `file`. The QA reviewer's note that the first eight rows carry "1 or 2" instead of one read number stands: the split was not kept.
-
-Left after the last read (notes only): an indented `- ` line in `## Dependencies` is skipped silently; an `after-state` line with an empty field reports "does not parse" (an edge line with five parts and an empty evidence field gives the evidence message); any theme name ending in `/<digits>` counts as a part and parts share one feature and reason even when no theme was split (`themes.py:271-275`); when no theme block exists the single problem is reported and the dependency checks do not run; the wait and reset failures of `check buckets` print `waiting`, `why` and `file` instead of `problems` and `first` (`iterplan.py:1202-1209`).
-
-## refs/links.md (Task 6)
-
-Code read: `scripts/lib/links.py` (`candidate_pairs`, `make_slices`, `title_words`, `PATH`, `IDENT`, `GATE_DECIDES`, `parse_report`, `parse_adjustment`, `check_slices`, `check_pair`, `plan_rows`, `apply_links`, `repeat_safe`), `cards.py` (`BODY_CHARS`, `COMMENT_CHARS`, `batch_state`, `flip_when_quiet`), `workers.py`, `state.py` (`check_overwrite`, `worker_started`, `ends_4`), `qa.py` (`_qa_round`, `candidate_parts`, `run_reads`), `review.py`, `intake.py` (`check_review_engine`), the `pairs`, `check links`, `apply links`, `prepare qa` and `worker` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/thresholds.json`, `data/error-codes.json`.
-
-Verification rows owned: B8 (`E-ITER-NO-REVIEW-ENGINE` is raised only at intake, wave 0, never in wave 4): held, fixed. AL-D13 (the candidate-pair signals, their cuts and the slice rule) and AL-D14 (the report failure modes, the gate-word pattern, the no-pairs behaviour and the preflight order): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 5, by read 2: 5, by read 3: 0 (three reads). All 10 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 5 | `links.py:89-103`, `cards.py:25-26, 73, 117` | a pair is a candidate when the issues mention each other | the signal reads the body and the comments only (not the title), each cut at `BODY_CHARS` and `COMMENT_CHARS`; a key or `#<number>` past the cut is not seen; `#<number>` counts only for the same repository | signal list rewritten |
-| 1 | 7 | `links.py:325-332` | a report fails when its blocks do not match | an ISSUE-block mismatch does not skip the pair judging, a PAIR-block mismatch does | parenthesis added |
-| 1 | 11 | `links.py:31-35` | the gate words need a verb close to them | the verbs match as word prefixes (settle, setup and clearly count), the noun is a whole word, the stretch holds no full stop or semicolon, and a second branch takes the noun followed by a participle | sentence rewritten |
-| 1 | 8 | `iterplan.py:1387-1388, 1443-1449` | `apply links` writes five files | with no pair `check links` and `apply links` write none of the five, `plan/questions.tsv` included | sentence added |
-| 1 | 5 | `iterplan.py:1265-1277` | the preflight runs, then the stubs are written | with no pair the preflight is skipped; with a pair it runs before any write and its failure is `E-ITER-WORKER-STALLED` (exit 4) | order added |
-| 2 | 5 | `links.py:28` | they name the same file path | the pattern needs a path not preceded by a slash, dot, hyphen or word character, so an absolute path and the path in a URL are not seen, and `./src/a.py` is not `src/a.py` | clause rewritten |
-| 2 | 5 | `iterplan.py:1280-1281, 1963-1964`, `state.py:640-659` | a stub a worker started is refused unless `--rebuild` | only a worker row that is `started` or `filled` refuses; a links review round abandons the wave 4 rows, so a later `pairs` overwrites the filled reports | clause added |
-| 2 | 7 | `links.py:311`, `cards.py:356-364`, `iterplan.py:1963-1965` | the recorded stub is the one the driver wrote | after a review round the wave 4 snapshot holds the filled, flipped report, so a later edit fails the check | parenthesis added |
-| 2 | 7 | `links.py:219-221, 229-251` | the adjustment forms with `<text>` | a continuation line makes an adjustment fail the full-line match | clause added |
-| 2 | 19 | `qa.py:567-597`, `gh.py:289-315` | the stops list | `prepare qa` also stops with `E-ITER-GH-READ` (exit 3) after three failed live reads | stop added |
-
-Fixes made from the notes part of read 2: the title-word clause now says four or more letters or digits, not all digits; the identifier clause now names its character set; "nothing is written" after a failed preflight now says no plan file is written (a record line and a receipt are still written).
-
-Left after the last read (notes only): an adjustment whose text starts on the line after the colon passes because the pattern's whitespace takes the line break (`links.py:233-250`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
-
-## refs/review.md (Task 7)
-
-Code read: `scripts/lib/qa.py`, `scripts/lib/review.py`, `scripts/lib/brief.py` (`parse_line`), `rulings.py`, `workers.py`, `state.py` (`ends_4`, `ends_9`, `check_overwrite`), `apply.py` (`check_approved`), `data/qa-reads.json`, `data/vocabulary.json`, `data/error-codes.json`, the `prepare qa`, `check qa`, `brief`, `ruling approve` and `worker` verbs of `scripts/iterplan.py`, and the engine commands under `src/superclaude/cli/review/` (`merge`, `ledger revise`, `defer`, `verdict`).
-
-Verification rows owned: none of table B names this ref; the table U rows reported for it (the cap wait, the `check qa` refusals, `accept-findings`) were re-read here and held where listed below.
-
-Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). All 9 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 7 | `iterplan.py:1896-1911`, `qa.py:144-180` | `prepare qa` for `links` needs every link report complete and `link-dependencies.tsv` | it also refuses (exit 1) when there are no link reports at all | clause added |
-| 1 | 10 | `review.py:32, 209-222` and the `check qa` verb | `check qa` refuses a report that fails its checks | the full refusal list: no round, missing stub or candidate, changed loop hash, fill marker, heading, block, JSON, id, severity, `blocking`, category, claim, anchors, `prior` lines, hashes, first line | list added |
-| 1 | 13 | `review.py:246-256` | a member whose report cannot be read back counts as unreadable | a category outside the four counts as unreadable too | clause added |
-| 1 | 19 | `iterplan.py:2143-2164, 2242-2308`, `review.py:399-411` | `brief` and `ruling approve` raise `E-ITER-REVIEW-CAP` after their earlier checks | the earlier checks of `ruling approve` are the approver, relayed name, `--at` time, line format, run, plan code and token checks; after the cap check both refuse with `E-ITER-REVIEW-STALE` unless the plan review is `pass`, `accepted-at-cap` or `escalate` with open Decision rows (and, for `ruling approve`, every open row named) | refusals and order added |
-| 1 | 19 | `iterplan.py:2300-2308` | every open Decision row must be named | only for a plan review in state `escalate`; a review in `pass` or `accepted-at-cap` needs no token | sentence rewritten |
-| 1 | 23 | `state.py:846-847`, `review.py:323-326` | wave 9 ends on PASS, or when the wait was answered | it ends on state `pass` or `accepted-at-cap`; an answered wait alone ends nothing | sentence rewritten |
-| 1 | 7 | `iterplan.py:1912-1916` | the guard preflight was not mentioned for `prepare qa` | it runs after the candidate parts exist: a failure is `E-ITER-WORKER-STALLED` (exit 4), then the overwrite check runs | clause added |
-| 2 | 19 | `iterplan.py:2152-2158, 2144, 2294`, `review.py:312-315` | `E-ITER-REVIEW-STALE` also when the plan review is blocked | a blocked review always gives `E-ITER-REVIEW-CAP` first, so the case never reaches the stale refusal | clause removed, sentence added |
-| 3 | 19 | `review.py:312-319`, `iterplan.py:2147-2164, 2295-2308` | the plan review "went stale" refusal covers the cap case | the staleness test runs only when the last verdict is PASS; at the cap only the plan code and `plan-writes` checks catch a later change | clause added |
-
-Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.
-
-Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the findings heading may be any level from 1 to 6 in any letter case, and a missing candidate or plan hash line in the stub fails `check qa`; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
-
-## refs/cards.md (Task 8)
-
-Code read: `scripts/lib/cards.py` (all), `scripts/lib/workers.py` (all), `scripts/lib/state.py` (`quiet_status`, `check_overwrite`, `worker_started`, `check_install`, `refuse_if_stopped`, `hold`, `take_over`, `ends_2`), the `prepare`, `check cards` and `worker` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`, `templates/card-file.md`, `templates/prompts/prompt-card.md`.
-
-Verification rows owned: the table U rows for this ref (the copied quiet-time number, the scope of "only other keys", the extra `check cards` refusals, the batching rule, the replacement id pattern and the extra preflight causes): all held and fixed. No table B row names this ref. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found none that matters). All 3 of read 1 held. The first edit pass (before read 1) made the changes of the pre-read list: the copied number `90 seconds` is gone (the text names `quiet_seconds`); the `check cards` order and every card refusal were written out; the batching rule, the overwrite order, the replacement rules and the end-check order were added.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 5, 7, 9 | `workers.py:419-429`, `iterplan.py:1030-1040, 1054-1068`, `state.py:640-659` | a stub "a worker started" is refused, and the deadline runs from "the worker started" | the row is `started` from the moment `prepare` registers the worker, so a second plain `prepare` is refused at once and the deadline clock starts at registration; a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild` | three sentences rewritten |
-| 1 | 7 | `cards.py:303-311` | a gate other than `none` must carry its text | the word before the colon must also be a word of `card_gate_kinds` | clause added |
-| 1 | 5 | `cards.py:25-26, 62-75, 117` | `prepare` reads the issue and its comments | the body and the comments are cut at fixed lengths; a worker never sees the rest and `check cards` does not check that a linked comment exists | clause added |
-
-Fixes made from the notes part of read 1: `open-questions` may be `none` and the leading dash is optional; the machine lines only have to be present; the end check stops the wave, and only the installed-file stop marks the run stopped; a restart after `--take-over` does not use up the one replacement; a stub already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4), not exit 2. From read 2 (an observation, not a disagreement): with no open in-scope issue no `manifest.tsv` exists, so wave 2 never ends; a sentence says so.
-
-Left after the last read (notes only): a worker id is also limited in length (`workers.py:317`); the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
index 7c6fb7321..bae2fdd3c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
@@ -2,9 +2,9 @@
 
 One worker writes the judgment cards of one batch of issues. The driver does all the counting and all the checking. The worker loop below is the same in waves 2, 3, 4 and 9, so the refs of waves 3, 4 and 9 point to it.
 
-1. `prepare --root <checkout>`: needs the wave 1 snapshot (without one it refuses with `E-ITER-SNAPSHOT-COUNT`, exit 1). It reads every open in-scope issue and its comments (the body and the comments are cut at the fixed lengths `BODY_CHARS` and `COMMENT_CHARS` of `lib/cards.py`, the comments oldest first with a note where they are cut, so a worker never sees the rest and `check cards` does not check that a linked comment exists), then writes `inputs/<key>.md`, one stub `cards/batch-NN.md` per batch, one prompt `prompts/card-NN.md` per batch (`card-NN-r<k>.md` after a rebuild) and `manifest.tsv`. The issues are grouped by repository, each group in issue number order, and a group is cut into batches of at most `card_batch_size` of `data/thresholds.json`; a batch never mixes repositories. With no open in-scope issue it writes nothing and ends there, before the preflight (no `manifest.tsv` exists then, so `check cards` fails with "run prepare first" and wave 2 never ends). Otherwise it runs the guard preflight, then the overwrite check of each stub (a stub whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given; `prepare` itself registers every worker as `started` before any is launched, so a second plain `prepare` is refused at once, while a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`), and registers one worker per batch (it first resets the wave 2 worker records when any exist, in any state). A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset; the guard script absent or not an executable file; `jq`, `realpath`, `find` or `timeout` missing from the `PATH`; a `realpath` that does not accept `-m`; a project copy of the worker agent that differs from both the user-level and the shipped copy; only a plugin copy of the agent (a plugin copy ignores the guard hook) or no installed copy at all; or a copy whose tools are not exactly Read, Grep, Glob and Edit, that has an extra or a repeated front matter key, or whose hooks block is not the guard hook. The prompt of a card worker is built from `templates/prompts/prompt-card.md`; the 21 card fields are the `card_fields` list of `data/vocabulary.json`. The driver writes the allowed words of the closed-list fields into the prompt, and takes the areas and capability tags from the team file.
+1. `prepare --root <checkout>`: needs the wave 1 snapshot (without one it refuses with `E-ITER-SNAPSHOT-COUNT`, exit 1). It reads every open in-scope issue and its comments (the body and the comments are cut at the fixed lengths `BODY_CHARS` and `COMMENT_CHARS` of `lib/cards.py`, the comments oldest first with a note where they are cut, so a worker never sees the rest and `check cards` does not check that a linked comment exists), then writes `inputs/<key>.md`, one stub `cards/batch-NN.md` per batch, one prompt `prompts/card-NN.md` per batch (`card-NN-r<k>.md` after a rebuild) and `manifest.tsv`. The issues are grouped by repository, each group in issue number order, and a group is cut into batches of at most `card_batch_size` of `data/thresholds.json`; a batch never mixes repositories. With no open in-scope issue it writes nothing and ends there, before the preflight (no `manifest.tsv` exists then, so `check cards` fails with "run prepare first" and wave 2 never ends). Otherwise it runs the guard preflight, then the overwrite check of each stub (a stub whose worker row is `started` or `filled` refuses with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild` is given; `prepare` itself registers every worker as `started` before any is launched, so a second plain `prepare` is refused at once, while a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`), and registers one worker per batch (it first resets the wave 2 worker records when any exist, in any state). A failed preflight starts no worker and stops with `E-ITER-WORKER-STALLED` (exit 4), naming its cause: `HOME` unset; the guard script absent or not an executable file; `jq`, `realpath`, `find` or `timeout` missing from the `PATH`; a `realpath` that does not accept `-m`; a project copy of the worker agent that differs from both the user-level and the shipped copy; only a plugin copy of the agent (a plugin copy ignores the guard hook) or no installed copy at all; or a copy whose front matter is not wrapped by an opening and a closing `---` line, whose tools are not exactly Read, Grep, Glob and Edit, that has an extra or a repeated front matter key, that lacks the `hooks` key, or whose hooks block is not the guard hook; or a copy that cannot be read. The prompt of a card worker is built from `templates/prompts/prompt-card.md`; the 21 card fields are the `card_fields` list of `data/vocabulary.json`. The driver writes the allowed words of the closed-list fields into the prompt, and takes the areas and capability tags from the team file.
 2. Run the worker loop below with wave number 2.
-3. `check cards`: judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first). For each file, in this order: the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started); the text outside the markers must equal the recorded stub (the first-line status flip is the one difference allowed); and the cards must be exactly the batch's issues. A file that fails one of these five gets no card check. For each card: the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty (a card with one missing gets no further check); the repository on the card must be the one its key belongs to; the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`) must hold words of `data/vocabulary.json`; `hard-depends-on`, `blocks` and `soft-related` must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key; `overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary (the card's own key is not refused there); the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary, and a gate other than `none` must carry its text after a colon; `area` must be `none` or an area of the team file, and `needs` `none` or a comma list of capability tags of the team file; and `open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional) with three parts, none empty, a kind of the vocabulary, and an answer that starts with `answered` being `answered` plus the link of a comment on this card's own issue (`https://github.com/<repository>/issues/<number>#issuecomment-<id>`); a question of the kind `gate` is never answered inside the work, so its answer is `issue-owner-decides`, `not-now` or an `answered` link. Only when every file passes does the checker flip a file's first line to `Status: complete`, and only once that file has been unchanged for the quiet time (`quiet_seconds` of `data/thresholds.json`). A call where a file is still changing, or has not changed since its worker was registered by `prepare` and `worker_deadline_minutes` have passed since then, exits 1 and prints `waiting`, `why` and `file`. A file that still holds a fill marker fails as still a stub. The worker never flips the line, and a line it set itself is put back to `Status: incomplete` (`why` then says a worker flipped the status itself), but only on a call where every file already passed these checks.
+3. `check cards`: judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first). For each file, in this order: the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started); the text outside the markers must equal the recorded stub (the first-line status flip is the one difference allowed); and the cards must be exactly the batch's issues. A file that fails one of these five gets no card check. For each card: the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty (a card with one missing or empty gets no further check); the repository on the card must be the one its key belongs to; the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`) must hold words of `data/vocabulary.json`; `hard-depends-on`, `blocks` and `soft-related` must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key; `overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary (the card's own key is not refused there); the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary, and a gate other than `none` must carry its text after a colon; `area` must be `none` or an area of the team file, and `needs` `none` or a comma list of capability tags of the team file; and `open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional) with three parts, none empty, a kind of the vocabulary, and an answer that starts with `answered` being `answered` plus the link of a comment on this card's own issue (`https://github.com/<repository>/issues/<number>#issuecomment-<id>`); a question of the kind `gate` is never answered inside the work, so its answer is `issue-owner-decides`, `not-now` or an `answered` link. Only when every file passes does the checker flip a file's first line to `Status: complete`, and only once that file has been unchanged for the quiet time (`quiet_seconds` of `data/thresholds.json`). A call where a file is still changing, or has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1 and prints `waiting`, `why` and `file`. A file that still holds a fill marker fails as still a stub. The worker never flips the line, and a line it set itself is put back to `Status: incomplete` (`why` then says a worker flipped the status itself), but only on a call where every file already passed these checks.
 
 A failed check prints the number of problems and the first one (`problems`, `first`); every problem is in the `errors` list of that call's receipt. Repair by `prepare --rebuild` (it backs up each stub a worker started, rewrites the stubs and registers new workers, which you then start with the worker loop below), or after a lost session by `worker --take-over` (it moves the run lock to this session and puts the stub of each job still `started` back to what the driver wrote and marks that job abandoned; it starts nothing, so restart those jobs with the replacement command of step 3 of the loop), never by editing a stub.
 
@@ -14,7 +14,7 @@ The loop is the same for waves 2, 3, 4 and 9. `<n>` is the wave number: 2 for ca
 
 1. Start the registered workers, all of the wave together.
 2. When every worker has returned: `worker --wave <n> --end-check --root <checkout>`. It first checks the installed files against what the run recorded, then the run folder: a driver file that changed outside the stubs is restored from the backup, and a file that appeared during the wave is reported; either stops the wave with `E-ITER-OVERWRITE-REFUSED` (exit 4) before any job is judged (only the stop for an installed file marks the run stopped). Then it compares each stub with what the driver wrote (a marker left, or text outside the markers changed, fails the job; a worker with no line in its guard log fails too) and removes the worker pointers. When a job fails it exits 1 and prints the number filled and failed and the first failed worker and its reason (`filled`, `failed`, `worker`, `why`).
-3. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave <n> --id <new id> --prompt <new prompt> --stub <stub> --root <checkout>` with one `--input <file>` for every input file of that stub, and start one worker on it. The id must be new in the run, start with a letter or a digit and use only letters, digits, dot, underscore and hyphen; the prompt must be a new file name inside the run folder that no earlier worker of that stub used; the stub must still start with `Status: incomplete` (it must also be one the wave started with). The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`; a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4). A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`. A second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
+3. A job the end check rejects gets one replacement: copy its prompt to a new file name under `prompts/`, run `worker --wave <n> --id <new id> --prompt <new prompt> --stub <stub> --root <checkout>` with one `--input <file>` for every input file of that stub, and start one worker on it. The id must be new in the run, start with a letter or a digit, use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` of `lib/workers.py` allows; the prompt must be a new file name inside the run folder that no earlier worker of that stub used; the stub must still start with `Status: incomplete` (it must also be one the wave started with). The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`; a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4). A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`. A second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
 
 ## Ends when
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 7750eb805..a1ecdd7da 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -707,7 +707,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "a `handoff.folder` without `{iteration}`",
         "a link write switched on (not allowed before a later increment)",
         "a `config_path` that is not absolute or `~/`, and a pointer that names another pointer",
-        "(`E-ITER-GH-AUTH`, exit 4) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
+        "Check that `gh auth status` succeeds (`E-ITER-GH-AUTH`, exit 4, which also covers `gh` missing or timing out; no token scope is checked here, so a missing scope shows up later as an unreadable repository or a failed read) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
+        "naming each repository and role that is open (after one explanatory line for each)",
+        "Each repository is checked in the order unreadable, owner, rename, node id; the fork-parent check runs once every repository is read",
+        "`E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped)",
         "A repository that cannot be read is `E-ITER-REPO-UNREADABLE` (exit 3)",
         "a Project that does not resolve, or an Iteration field that is not an iteration field, is `E-ITER-PROJECT-FIELD`",
         "an identity file without a `branch_roles` object is `E-ITER-CONFIG-INVALID`, exit 2, and in it only the words `daily`, `staging` and `release` with a non-empty branch name count",
@@ -744,7 +747,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary",
         "`open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional)",
         "the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty",
-        "has not changed since its worker was registered by `prepare` and `worker_deadline_minutes` have passed since then, exits 1",
+        "has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1",
         "(only the stop for an installed file marks the run stopped)",
         "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)",
         "A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`",
@@ -754,7 +757,14 @@ REF_PHRASES: dict[str, list[str]] = {
         "judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first)",
         "the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started)",
         "A file that fails one of these five gets no card check",
-        "(a card with one missing gets no further check)",
+        "(a card with one missing or empty gets no further check)",
+        "or a copy whose front matter is not wrapped by an opening and a closing `---` line, whose tools are not exactly Read, Grep, Glob and Edit",
+        "that lacks the `hooks` key, or whose hooks block is not the guard hook; or a copy that cannot be read",
+        "use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` of `lib/workers.py` allows",
+        "`overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary",
+        "a kind of the vocabulary, and an answer that starts with `answered`",
+        "each group in issue number order",
+        "(the first-line status flip is the one difference allowed)",
         "the repository on the card must be the one its key belongs to",
         "the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`)",
         "must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key",
@@ -825,10 +835,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "a pair belongs to the slice that holds its first key (the smaller one)",
         "A report fails when the file is missing, still a stub, has no recorded stub or has text outside the fill markers changed (the recorded stub is the file as the wave 4 snapshot saved it: once a links review round has started, that is the filled, flipped report, so any later edit of it fails here), and when its ISSUE blocks are not exactly the slice's issues or its PAIR blocks are not exactly the slice's pairs (a PAIR-block mismatch also skips the judging of that file's pairs; an ISSUE-block mismatch does not)",
         "A type that is not a link type fails too",
-        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) close to the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
-        "followed by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
+        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) before the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
+        "followed, within the same kind of short stretch, by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
         "`E-ITER-NO-REVIEW-ENGINE` is raised at intake (wave 0) and never in this wave",
-        "an adjustment is one line (a continuation line makes it fail)",
+        "an adjustment is one line (a continuation line after text on the first line makes it fail; text that starts on the line after the colon passes)",
+        "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
+        "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
         "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
     ],
     "review.md": [
@@ -843,13 +855,13 @@ REF_PHRASES: dict[str, list[str]] = {
         "up to wave 4 (links loop) or wave 10 (plan loop)",
         "or its last decision is ESCALATE, `prepare qa` refuses the next one with `E-ITER-REVIEW-CAP` (exit 5); this cap check runs before the plan staleness check",
         "refuses (exit 1) when no round is prepared, when the stub or the candidate of the round is missing, and when the loop hash changed since the round was prepared",
-        "a missing `## Findings block` heading",
-        "or not a JSON object",
-        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, at most 16 characters) or an id used twice",
+        "a missing `Findings block` heading (at any heading level, in any letter case)",
+        "a line of the block that is not valid JSON, or is valid JSON but not a JSON object",
+        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, and no longer than the id length `check_finding` of `lib/review.py` allows) or an id used twice",
         "a severity other than CRITICAL, MAJOR or MINOR",
         "a `blocking` that is not true or false",
-        "a claim that is empty or longer than 300 characters",
-        "an `anchor`, or an `anchor2` when it is present, that is not one line of 12 to 200 characters copied from the candidate",
+        "a claim that is empty or longer than the claim length `check_finding` allows",
+        "an `anchor`, or an `anchor2` when it is present, that is not one line, within the anchor length range `check_finding` allows, copied from the candidate",
         "or with a status other than `resolved`, `open` or `regressed`, or saying `open` or `regressed` when no finding is anchored in that row's text",
         "a candidate hash recorded in the stub that differs from the candidate now and, for `plan`, a plan hash that differs from the plan now",
         "a first line that is not a status line",
@@ -876,6 +888,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "when no live read exists, or when the map or the rulings changed after the last one",
         "a changed rewrite after an approval makes the approval stale",
         "`E-ITER-REVIEW-CAP` (exit 5, a wait that can never be accepted at the cap)",
+        "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
+        "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
+        "a row counts as unresolved in any status but `resolved`",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
         "a `move` to an iteration title (not to a person)",
         "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
@@ -893,6 +908,18 @@ REF_PHRASES: dict[str, list[str]] = {
         "the plan-time value leaves it open to be attempted again",
         "`status --final` does not require it",
         "an `iteration` kind that the approval dropped or the config switched off",
+        "Apart from the Status `Backlog` above, two rulings are the only exceptions to \"not set\"",
+        "A row an earlier run settled is never written again",
+        "at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written",
+        "`already-correct` while the Approved field still holds the configured option, `drift` when it does not",
+        "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written",
+        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; the guard waits a few short tries for the next whole second, then refuses)",
+        "A refusal journals the `approved` row as `failed` with the first refusal named",
+        "or because GitHub's refusal to a write names 403 or 404",
+        "A write that times out is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
+        "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
+        "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
+        "a story's target is the run's iteration, or the title of its `move` ruling",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T8.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md:17 anchor="states ... the worker id pattern ... as the code does" chk=y,n,n,n family=ac1-worker-id-length fix=add that the id is also limited in length, naming `register_worker` in `lib/workers.py` and copying no number [covers="the worker id pattern"]: the ref omits the id length limit of `workers.py:317`
F1.2 ac=T8.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md:5 anchor="states ... the extra preflight refusals as the code does" chk=y,n,n,n family=ac1-preflight-causes fix=add front matter not wrapped by --- lines, a missing hooks key and an unreadable copy to the preflight list [covers="the extra preflight refusals"]: the list omits them
F1.3 ac=T8.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1057-1068 anchor=iterplan.py:1057-1068 chk=n,y,n,n family=ac1-deadline-origin fix=say the clock starts at the current worker's registration, by prepare or by a replacement, and that a stub with no started or filled row has no deadline [covers="the deadline by data key"]: the ref says the deadline runs from prepare
F1.4 ac=T8.AC3 at=tests/skills/test_iteration_plan_protocol.py:730-779 anchor="Each added condition has a `REF_PHRASES` phrase" chk=y,n,n,n family=ac3-missing-phrases fix=add phrases for the overlap item form, the question kind, the group order and the first-line status flip [covers="Each added condition has a `REF_PHRASES` phrase"]: four added conditions have no phrase
F2.1 ac=T8.AC2 at=.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md:214 anchor=src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md:5 chk=n,y,n,n family=ac2-ledger-claim fix=keep the line after F1.1 and F1.2 are fixed, or list the unfixed causes under left [covers="the ledger section records the changes"]: the ledger says all held and fixed while two preflight causes and the id length were open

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
