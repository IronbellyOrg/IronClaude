fddf0e1b6bacc4fcbcbdcffd307d1b2ad9b76367
Review one task for spec compliance.

Task brief: 
Depends on: Task 6, Task 7

Extend `SB/scripts/lib/inputs.py` with `previous_projection(handoff_dir, mapping)` and `read_receipt(path, default_repo=None)`, add `import_receipt(...)` to `SB/scripts/lib/journal.py`, add scrubbed fixtures under `TD/fixtures/receipts/` (`iteration3-shape.json`: one parent of type `story` with no assignee and no `issues` key, two subtasks with the key `parent_clickup_id`, bare issue numbers 12 and 2; `iteration4-shape.json`: 17 entries, 5 of type `story` with `parent` null and `issues` empty, 12 of type `subtask`, one assignee name each, 129 issues as `Owner/Repo#N`) and `TD/fixtures/handoff/iteration-3/` and `iteration-4/` (a `stories.json`, plus a `stories/` folder holding story files, some that `stories.json` omits, bare-number files such as `552.md` and prefixed files such as `coder-544.md`), and write `TD/test_import_receipt.py`. Follow DESIGN section 7 ("Importing the receipts made by hand", the two-receipt table) and section 8 ("Story files that `stories.json` omits"). The previous-handoff adapter lists every story file, reads the `file` key when a row has one and otherwise lists the `stories/` folder (never builds a file name from a guess), and warns on a file `stories.json` omits. `import_receipt` joins items by ClickUp id and issue set, never by name: for the run's own iteration each receipt task item must hold exactly the issue set of one desired task with the same person and each feature item must be the parent of matched task items that all belong to one desired feature (names are not compared, DV-B5), else `E-CLK-IMPORT-UNMATCHED`; for an earlier iteration items become `legacy-parent` and `legacy-task` keyed `["legacy", <clickup id>]`; people are matched from a receipt's assignee names through the planning config's `name` and the team file's `aliases` and then checked against live assignee ids, and a name that matches no person (a person who left) leaves `person_id` null with the name kept in the `imported` event (DV-B9) for an earlier iteration only; a bare number gets a repository only from the entry's `default_repo` and only when the previous handoff holds a story file of that bare number with no repository prefix (record `repo_source: default-repo`), otherwise its outcome is `unknown`, so a bare 552 never matches a story of another repository; each listed id is read live through a `read_task(id)` callable (its answer gives the live name and description SHA-256, assignee ids and parent; not found or refused is journaled `missing` or `inaccessible` after its `imported` event and does not stop the import); `imported` events carry the receipt's SHA-256 and the receipt's own entry; ids that already hold an `imported` event with that SHA-256 are skipped, and the import counts as recorded only when every listed id has one; the mapping gets `origin: imported` and `imported_from`, and an imported item keeps `sent_sha256` and `recovery_line` null (task 20 relies on that).

Acceptance criteria:
T8.AC1: `TD/test_import_receipt.py` passes: the scrubbed Iteration 4 receipt imports as the run's own iteration with every task matched by issue set and every feature by its matched children although its names hold first names; one item whose issue set matches nothing gives `E-CLK-IMPORT-UNMATCHED`; the same receipt as an earlier iteration imports as `legacy` items keyed by id; an unchanged receipt is not imported twice and a half-imported one finishes without repeating events; the Iteration 3 shaped receipt's bare number becomes `<default_repo>#<N>` and never another repository's, and without `default_repo` it is `unknown`; a left-the-team name keeps `person_id` null for an earlier iteration and fails the import for the run's own iteration.
T8.AC2: The previous-handoff adapter returns one row per story file including the ones `stories.json` omits, with the warning, and builds no file name by guess.
T8.AC3: Every new fixture passes the id scan of `TD/idrules.py` (read it first; see the Fixture folders constraint for dates).
T8.AC4: Under E0 `uv run pytest TD/test_import_receipt.py TD/test_inputs_contract.py TD/test_mapping_journal.py -q` and pinned ruff pass.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: fddf0e1b6bacc4fcbcbdcffd307d1b2ad9b76367
Diff against the start snapshot: # diff against the start snapshot fddf0e1b6bacc4fcbcbdcffd307d1b2ad9b76367 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
31a32,33
> STATE_INVALID = "E-CLK-STATE-INVALID"
> PREVIOUS_MISSING = "E-CLK-PREVIOUS-MISSING"
137a140,146
> RE_REF = re.compile(r"(" + RE_REPO.pattern + r")#([0-9]{1,10})")
> RE_STORY_FILE = re.compile(r"(?:([A-Za-z0-9][A-Za-z0-9.-]*)-)?([0-9]{1,10})\.md")
> RE_FILE_REPO = re.compile(r"Repository `(" + RE_REPO.pattern + r")`")
> RECEIPT_TYPES = (
>     "story",
>     "subtask",
> )  # a feature or legacy parent, and a task or legacy task
558a568,837
>     }
> 
> 
> # ---------------------------------------------------------------- a receipt made by hand
> def _bad_receipt(path, what):
>     return InputError(STATE_INVALID, f"receipt {Path(path).name}: {what}")
> 
> 
> def _receipt_issue(value, default_repo, path):
>     """One listed issue: a full ``Owner/Repo#N``, or a bare number that takes ``default_repo`` only provisionally."""
>     if isinstance(value, bool):
>         raise _bad_receipt(path, "an issue has an unknown form")
>     if isinstance(value, int) or (isinstance(value, str) and value.isdecimal()):
>         number = int(value)
>         repo = default_repo
>         return {
>             "number": number,
>             "repo": repo,
>             "ref": f"{repo}#{number}" if repo else None,
>             "bare": True,
>             "repo_source": "default-repo" if repo else None,
>         }
>     found = RE_REF.fullmatch(value) if isinstance(value, str) else None
>     if not found:
>         raise _bad_receipt(path, "an issue has an unknown form")
>     return {
>         "number": int(found.group(2)),
>         "repo": found.group(1),
>         "ref": value,
>         "bare": False,
>         "repo_source": "receipt",
>     }
> 
> 
> def _receipt_entry(raw, default_repo, path):
>     if not isinstance(raw, dict):
>         raise _bad_receipt(path, "an item is not an object")
>     cid, kind = raw.get("clickup_id"), raw.get("type")
>     if not isinstance(cid, str) or not cid.strip():
>         raise _bad_receipt(path, "an item has no ClickUp id")
>     if kind not in RECEIPT_TYPES:
>         raise _bad_receipt(path, f"item {cid} has a type this skill does not know")
>     parent = raw["parent"] if "parent" in raw else raw.get("parent_clickup_id")
>     if parent is not None and (not isinstance(parent, str) or parent == cid):
>         raise _bad_receipt(path, f"item {cid} has an unusable parent")
>     names = raw.get("assignees", [])
>     issues = raw.get("issues", [])
>     if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
>         raise _bad_receipt(path, f"item {cid} has assignees that are not names")
>     if not isinstance(issues, list):
>         raise _bad_receipt(path, f"item {cid} has issues that are not a list")
>     for key in ("url", "name"):
>         if not isinstance(raw.get(key, ""), str):
>             raise _bad_receipt(path, f"item {cid} has a {key} that is not text")
>     return {
>         "clickup_id": cid,
>         "url": raw.get("url") or None,
>         "name": raw.get("name") or "",
>         "type": kind,
>         "parent": parent,
>         "assignees": names,
>         "issues": [_receipt_issue(v, default_repo, path) for v in issues],
>         "raw": raw,
>     }
> 
> 
> def read_receipt(path, default_repo=None):
>     """A push receipt made by hand, in either of the two shapes of design 7, as one dict.
> 
>     Returns ``path``, ``sha256`` (of the file's bytes), ``list_id``, ``due``, ``status``, ``source`` and ``entries``:
>     one dict per item with ``clickup_id``, ``url``, ``name``, ``type`` (``story`` or ``subtask``), ``parent`` (the key
>     ``parent`` or ``parent_clickup_id``, whichever the item has), ``assignees`` (names), ``issues`` and ``raw`` (the
>     receipt's own item). Each issue has ``number``, ``repo``, ``ref`` (``Owner/Repo#N`` or None), ``bare`` and
>     ``repo_source`` (``receipt``, ``default-repo`` or None). A bare number takes ``default_repo`` here only provisionally:
>     the import keeps it when the published handoff holds an unprefixed story file of that number, and otherwise the
>     story stays unknown. A receipt that cannot be read, or has a shape this skill does not know, is
>     ``E-CLK-STATE-INVALID``.
>     """
>     if default_repo is not None and not (
>         isinstance(default_repo, str) and RE_REPO.fullmatch(default_repo)
>     ):
>         raise ValueError("default_repo is Owner/Name")
>     try:
>         raw = Path(path).read_bytes()
>         data = json.loads(raw.decode("utf-8"))
>     except (OSError, ValueError):
>         raise _bad_receipt(path, "cannot be read as JSON") from None
>     created = data.get("created") if isinstance(data, dict) else None
>     if not isinstance(created, list):
>         raise _bad_receipt(path, "has no list of created items")
>     entries = [_receipt_entry(item, default_repo, path) for item in created]
>     ids = [e["clickup_id"] for e in entries]
>     if len(set(ids)) != len(ids):
>         raise _bad_receipt(path, "names one ClickUp id twice")
>     return {
>         "path": str(path),
>         "sha256": hashlib.sha256(raw).hexdigest(),
>         "list_id": data.get("list_id"),
>         "due": data.get("due"),
>         "status": data.get("status"),
>         "source": data.get("source"),
>         "entries": entries,
>     }
> 
> 
> # ---------------------------------------------------------------- the previous published handoff
> def _story_files(folder):
>     """``(files, warnings)``: each story file name in ``stories/`` as ``(name, prefix or None, number)``."""
>     base = Path(folder) / "stories"
>     if not base.is_dir():
>         return [], ["the published handoff has no stories folder"]
>     files, warnings = [], []
>     for path in sorted(base.iterdir(), key=lambda p: p.name):
>         found = RE_STORY_FILE.fullmatch(path.name) if path.is_file() else None
>         if found:
>             files.append((path.name, found.group(1), int(found.group(2))))
>         elif path.is_file():
>             warnings.append(
>                 f"{path.name} in the stories folder is not a story file name"
>             )
>     return files, warnings
> 
> 
> def _file_repo(folder, name, prefix):
>     """The repository a prefixed story file states about itself, when its name part agrees with the file's prefix."""
>     try:
>         head = (Path(folder) / "stories" / name).read_text(
>             encoding="utf-8", errors="replace"
>         )[:2000]
>     except OSError:
>         return None
>     found = RE_FILE_REPO.search(head)
>     if found and found.group(1).split("/")[1].casefold() == prefix.casefold():
>         return found.group(1)
>     return None
> 
> 
> def _mapping_lookup(mapping):
>     """``(item of each ref, [(ref, item)] of each bare number that an import resolved by default_repo)``."""
>     by_ref, by_number, items = {}, {}, (mapping or {}).get("items") or []
>     keyed = {json.dumps(i.get("item_key")): i for i in items}
>     for ref, found in ((mapping or {}).get("issue_index") or {}).items():
>         item = keyed.get(json.dumps(found.get("item_key")))
>         if item is not None:
>             by_ref[ref] = item
>     for item in items:
>         sources = item.get("repo_sources") or {}
>         for ref in item.get("issues") or []:
>             by_ref.setdefault(ref, item)
>             if sources.get(ref) == "default-repo":
>                 by_number.setdefault(int(ref.rsplit("#", 1)[1]), []).append((ref, item))
>     return by_ref, by_number
> 
> 
> def previous_projection(handoff_dir, mapping=None):
>     """Every story of a published handoff with its previous owner and its previous ClickUp item (design 5.2 and 8).
> 
>     ``handoff_dir`` holds ``stories.json`` (a list of rows) and a ``stories/`` folder of story files. A row's ``file``
>     key names its file; a row without one is joined to the unprefixed file of its number in the folder's listing; no file
>     name is ever built from a guess. Every story file that no row names is its own story with a warning that
>     ``stories.json`` omits it. ``mapping`` is the previous iteration's ``mapping.json`` (or None): a story whose
>     ``Owner/Repo#N`` an item holds gets that item's ``item_key``, ``clickup_id`` and ``person_id``, and a bare number
>     takes the repository an import gave it through ``default_repo`` (``repo_source`` ``default-repo``), never another
>     repository's. A story file with a prefix takes the repository its own first lines state when the name agrees with the
>     prefix. A story whose repository is not known has ``ref`` None.
> 
>     Returns ``v``, ``handoff``, ``stories`` (each with ``ref``, ``number``, ``repo``, ``repo_source``, ``owner``,
>     ``title``, ``story_id``, ``file``, ``in_stories_json``, ``warning``, ``item_key``, ``clickup_id``, ``person_id``),
>     ``bare_files`` (the numbers of the unprefixed story files) and ``warnings``.
>     """
>     folder = Path(handoff_dir)
>     if not folder.is_dir():
>         raise InputError(
>             PREVIOUS_MISSING, f"the handoff folder {folder.name} does not exist"
>         )
>     try:
>         rows = json.loads((folder / "stories.json").read_bytes().decode("utf-8"))
>     except FileNotFoundError:
>         raise _shape("stories.json", "is missing") from None
>     except (OSError, ValueError):
>         raise _shape("stories.json", "cannot be read as JSON") from None
>     if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
>         raise _shape("stories.json", "is not a list of stories")
>     files, warnings = _story_files(folder)
>     listed = {name for name, _, _ in files}
>     bare_by_number = {n: name for name, prefix, n in files if prefix is None}
>     claimed, stories = set(), []
>     for row in rows:
>         number = next(
>             (
>                 row[k]
>                 for k in ("num", "issue", "key")
>                 if type(row.get(k)) is int and row[k] >= 0
>             ),
>             None,
>         )
>         repo = row.get("repo")
>         if number is None or not (repo is None or RE_REPO.fullmatch(str(repo))):
>             raise _shape(
>                 "stories.json", "a story has no issue number or a bad repository"
>             )
>         name = row.get("file")
>         if name is not None and not isinstance(name, str):
>             raise _shape("stories.json", "a story has a file that is not a name")
>         if name is None:
>             name = bare_by_number.get(number)
>             warning = None if name else f"no story file for issue {number}"
>         else:
>             warning = (
>                 None
>                 if name in listed
>                 else f"{name} is named by stories.json but is not in the stories folder"
>             )
>         if name in listed:
>             claimed.add(name)
>         stories.append(
>             _story(number, repo, "handoff" if repo else None, row, name, True, warning)
>         )
>     for name, prefix, number in files:
>         if name in claimed:
>             continue
>         repo = _file_repo(folder, name, prefix) if prefix else None
>         note = f"stories.json omits the story file {name}"
>         if prefix and repo is None:
>             note += ", and the file does not say which repository it belongs to"
>         warnings.append(note)
>         stories.append(
>             _story(number, repo, "story-file" if repo else None, {}, name, False, note)
>         )
>     by_ref, by_number = _mapping_lookup(mapping)
>     for s in stories:
>         if s["ref"] is None:
>             found = by_number.get(s["number"], [])
>             bare_file = bare_by_number.get(s["number"])
>             if len(found) == 1 and bare_file is not None and s["file"] == bare_file:
>                 s["ref"], s["repo"] = found[0][0], found[0][0].rsplit("#", 1)[0]
>                 s["repo_source"] = "default-repo"
>         item = by_ref.get(s["ref"]) if s["ref"] else None
>         if item is not None:
>             s.update(
>                 item_key=item.get("item_key"),
>                 clickup_id=item.get("clickup_id"),
>                 person_id=item.get("person_id"),
>             )
>     warnings += [s["warning"] for s in stories if s["warning"] and s["in_stories_json"]]
>     return {
>         "v": 1,
>         "handoff": str(folder),
>         "stories": stories,
>         "bare_files": sorted(bare_by_number),
>         "warnings": warnings,
>     }
> 
> 
> def _story(number, repo, source, row, name, in_json, warning):
>     owner, title = row.get("owner"), row.get("title")
>     return {
>         "ref": f"{repo}#{number}" if repo else None,
>         "number": number,
>         "repo": repo,
>         "repo_source": source,
>         "owner": owner if isinstance(owner, str) else None,
>         "title": texts.clean_title(title) if isinstance(title, str) else "",
>         "story_id": row.get("story_id"),
>         "file": name,
>         "in_stories_json": in_json,
>         "warning": warning,
>         "item_key": None,
>         "clickup_id": None,
>         "person_id": None,
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
29a30
> IMPORT_UNMATCHED = "E-CLK-IMPORT-UNMATCHED"
31c32
< CODES = (STATE_INVALID, AMBIGUOUS, UNMAPPED_MATCH)
---
> CODES = (STATE_INVALID, AMBIGUOUS, UNMAPPED_MATCH, IMPORT_UNMATCHED)
65a67,68
>     "repo_sources",
>     "unresolved_issues",
66a70,72
> IMPORT_PREFIX = "import:"
> # What a ``read_task`` answer may be besides the task itself, and the event each word is journaled as.
> LIVE_WORDS = {"not_found": "missing", "inaccessible": "inaccessible"}
951a958,1312
> 
> 
> # ---------------------------------------------------------------- importing a receipt made by hand
> def _norm(name):
>     return " ".join(str(name).split()).casefold()
> 
> 
> def _person_for(name, people):
>     """The one person id whose names (planning name and team-file aliases) include ``name``, else None."""
>     want = _norm(name)
>     hits = [
>         pid
>         for pid, person in people.items()
>         if want in {_norm(n) for n in person.get("names", ())}
>     ]
>     return hits[0] if len(hits) == 1 else None
> 
> 
> def _live_ids(task):
>     ids = []
>     for found in task.get("assignees") or []:
>         try:
>             ids.append(int(found.get("id") if isinstance(found, dict) else found))
>         except (TypeError, ValueError):
>             pass
>     return ids
> 
> 
> def _persons(entry, live, people):
>     """``(matched person ids, names left over)`` for one receipt entry.
> 
>     A name is matched when it names exactly one person and, once the task could be read, that person's ClickUp user id
>     is among the task's live assignee ids.
>     """
>     ids = _live_ids(live) if isinstance(live, dict) else None
>     matched, left = [], []
>     for name in entry["assignees"]:
>         pid = _person_for(name, people)
>         if pid is not None and (ids is None or people[pid]["clickup_user_id"] in ids):
>             if pid not in matched:
>                 matched.append(pid)
>         else:
>             left.append(name)
>     return matched, left
> 
> 
> def _entry_issues(entry, bare_files):
>     """``(refs, unresolved numbers, repo sources)`` of a receipt entry.
> 
>     A bare number that took its repository from ``default_repo`` keeps it only when the handoff holds an unprefixed
>     story file of that number (``bare_files``); otherwise it stays an unresolved number.
>     """
>     refs, unresolved, sources = [], [], {}
>     for issue in entry["issues"]:
>         ref = issue["ref"]
>         if issue["repo_source"] == "default-repo" and issue["number"] not in bare_files:
>             ref = None
>         if ref is None:
>             if issue["number"] not in unresolved:
>                 unresolved.append(issue["number"])
>             continue
>         if ref not in refs:
>             refs.append(ref)
>         if issue["repo_source"] == "default-repo":
>             sources[ref] = "default-repo"
>     return refs, unresolved, sources
> 
> 
> def _match_own(entries, info, plan):
>     """Join the entries of a receipt of the run's own iteration to the planned items by issue set and children.
> 
>     Names are never compared. Returns ``(placed, problems)``: ``placed`` maps a ClickUp id to ``(item key, kind,
>     parent key, person id)``; ``problems`` is a list of plain sentences, one per entry that matches nothing.
>     """
>     by_set = {}
>     for planned in plan.get("tasks") or []:
>         by_set.setdefault(frozenset(planned["stories"]), planned)
>     problems, tasks, used = [], {}, {}
>     for e in entries:
>         cid = e["clickup_id"]
>         if e["type"] != "subtask":
>             continue
>         i = info[cid]
>         if i["unresolved"] or not i["refs"]:
>             problems.append(
>                 f"{cid} lists an issue with no repository, or no issue at all"
>             )
>             continue
>         planned = by_set.get(frozenset(i["refs"]))
>         if planned is None:
>             problems.append(f"{cid} holds the issue set of no planned task")
>         elif i["matched"] != [planned["person"]] or i["left"]:
>             problems.append(f"{cid} is not assigned to the person of the planned task")
>         elif planned["id"] in used:
>             problems.append(
>                 f"{cid} holds the same issue set as {used[planned['id']]}, which came first"
>             )
>         else:
>             used[planned["id"]] = cid
>             tasks[cid] = planned
>     placed, features = {}, {}
>     for cid, planned in tasks.items():
>         fid = planned["feature"]
>         placed[cid] = (
>             ["task", fid, planned["person"]],
>             "task",
>             ["feature", fid],
>             planned["person"],
>         )
>     for e in entries:
>         cid = e["clickup_id"]
>         if e["type"] != "story":
>             continue
>         kids = [k["clickup_id"] for k in entries if k["parent"] == cid]
>         belong = {tasks[k]["feature"] for k in kids if k in tasks}
>         if not kids or not all(k in tasks for k in kids) or len(belong) != 1:
>             problems.append(
>                 f"{cid} is not the parent of task items that all belong to one planned feature"
>             )
>             continue
>         fid = belong.pop()
>         if fid in features:
>             problems.append(
>                 f"{cid} is a second item for the planned feature of {features[fid]}"
>             )
>             continue
>         features[fid] = cid
>         placed[cid] = (["feature", fid], "feature", None, None)
>     return placed, problems
> 
> 
> def _match_legacy(entries, info):
>     """An earlier iteration's items: ``["legacy", <ClickUp id>]``, whatever the shape, with no person required."""
>     ids = {e["clickup_id"] for e in entries}
>     placed = {}
>     for e in entries:
>         cid = e["clickup_id"]
>         kind = "legacy-parent" if e["type"] == "story" else "legacy-task"
>         parent = ["legacy", e["parent"]] if e["parent"] in ids else None
>         matched = info[cid]["matched"]
>         placed[cid] = (
>             ["legacy", cid],
>             kind,
>             parent,
>             matched[0] if len(matched) == 1 else None,
>         )
>     return placed
> 
> 
> def _read_live(read_task, entries):
>     live = {}
>     for e in entries:
>         answer = read_task(e["clickup_id"])
>         if isinstance(answer, str):
>             if answer not in LIVE_WORDS:
>                 raise ValueError(f"read_task answered {answer!r}")
>         elif not isinstance(answer, dict):
>             raise ValueError("read_task answers a task, 'not_found' or 'inaccessible'")
>         live[e["clickup_id"]] = answer
>     return live
> 
> 
> def _due_ms(task):
>     try:
>         return int(task.get("due_date"))
>     except (TypeError, ValueError):
>         return None
> 
> 
> def _imported_event(run, action, receipt, e, i, place, task, workspace_id):
>     key, kind, parent_key, person = place
>     ok = isinstance(task, dict)
>     desc = (
>         (task.get("markdown_description") or task.get("description") or "")
>         if ok
>         else ""
>     )
>     event = _event(
>         "imported",
>         run,
>         action,
>         key,
>         clickup_id=e["clickup_id"],
>         url=(task.get("url") if ok else None) or e["url"],
>         name=(task.get("name") if ok else None) or e["name"],
>         parent_clickup_id=task.get("parent")
>         if ok and "parent" in task
>         else e["parent"],
>         kind=kind,
>         parent_key=parent_key,
>         person_id=person,
>         assignee_ids=_live_ids(task) if ok else [],
>         issues=i["refs"],
>         due_ms=_due_ms(task) if ok else None,
>         live_name_sha256=_digest(str(task.get("name") or "")) if ok else None,
>         live_desc_sha256=_digest(desc if isinstance(desc, str) else "") if ok else None,
>         list=receipt.get("list_id"),
>         receipt_path=receipt["path"],
>         receipt_sha256=receipt["sha256"],
>         live="ok" if ok else task,
>         entry=e["raw"],
>     )
>     if i["sources"]:
>         event["repo_sources"] = i["sources"]
>     if i["unresolved"]:
>         event["unresolved_issues"] = i["unresolved"]
>     if workspace_id:
>         event["workspace_id"] = workspace_id
>     return event
> 
> 
> def import_receipt(
>     iter_dir,
>     receipt,
>     run,
>     people,
>     read_task,
>     plan=None,
>     bare_files=(),
>     workspace_id=None,
> ):
>     """Journal every item of one receipt made by hand as an ``imported`` event of ``iter_dir`` (design 7).
> 
>     ``receipt`` is what ``lib/inputs.py`` ``read_receipt`` returns. ``people`` maps a person id to ``names`` (the planning
>     name and the team-file aliases) and ``clickup_user_id``. ``read_task(id)`` is the caller's one read of a task: it
>     returns the task as ClickUp has it (``name``, ``markdown_description`` or ``description``, ``assignees``, ``parent``,
>     ``url``, ``due_date``), or the word ``not_found`` or ``inaccessible``; it sends nothing but a read, and a failure to
>     read at all is its own exception. ``plan`` is the plan projection when the receipt is the run's own iteration (each
>     receipt task must then hold exactly the issue set of one planned task with the same person, each receipt feature
>     must be the parent of such tasks that all belong to one planned feature; otherwise ``E-CLK-IMPORT-UNMATCHED`` and
>     nothing is written); None for an earlier iteration, whose items become ``legacy-parent`` and ``legacy-task`` items
>     keyed ``["legacy", <ClickUp id>]`` and whose unknown people keep a null ``person_id``. ``bare_files`` holds the
>     numbers of the unprefixed story files of the receipt's published handoff.
> 
>     An id that already holds an ``imported`` event of this receipt's SHA-256 is skipped, so a repeat writes nothing and
>     a half-done import finishes without repeating an event. A task read as ``not_found`` or ``inaccessible`` is journaled
>     ``missing`` or ``inaccessible`` after its ``imported`` event and does not stop the import. The caller holds
>     ``writer.lock``. Returns ``action``, ``receipt_sha256``, ``imported``, ``skipped``, ``missing``, ``inaccessible``,
>     ``recorded`` (every listed id has its event) and ``items`` (each ``clickup_id`` with its ``item_key`` and ``kind``).
>     """
>     folder = Path(iter_dir)
>     sha = receipt["sha256"]
>     action = IMPORT_PREFIX + sha[:12]
>     entries = receipt["entries"]
>     evs = events(folder)
>     done = {
>         e["clickup_id"]: e
>         for e in evs
>         if e["ev"] == "imported"
>         and e.get("receipt_sha256") == sha
>         and not e.get("duplicate_id")
>     }
>     followed = {
>         (_key_text(e["item_key"]), e["ev"])
>         for e in evs
>         if e["ev"] in LIVE_WORDS.values() and e["action"] == action
>     }
> 
>     def owed(cid):
>         was = done[cid].get("live")
>         return (
>             was in LIVE_WORDS
>             and (
>                 _key_text(done[cid]["item_key"]),
>                 LIVE_WORDS[was],
>             )
>             not in followed
>         )
> 
>     if all(e["clickup_id"] in done and not owed(e["clickup_id"]) for e in entries):
>         return _import_summary(action, sha, entries, done, 0, [])
> 
>     live = _read_live(read_task, entries)
>     bare = set(bare_files)
>     info = {}
>     for e in entries:
>         refs, unresolved, sources = _entry_issues(e, bare)
>         matched, left = _persons(e, live[e["clickup_id"]], people)
>         info[e["clickup_id"]] = {
>             "refs": refs,
>             "unresolved": unresolved,
>             "sources": sources,
>             "matched": matched,
>             "left": left,
>         }
>     if plan is None:
>         placed = _match_legacy(entries, info)
>     else:
>         placed, problems = _match_own(entries, info, plan)
>         if problems:
>             raise state.StateError(
>                 IMPORT_UNMATCHED,
>                 "a receipt item matches nothing the plan wants: " + "; ".join(problems),
>                 iteration=folder.name,
>                 detail={"problems": problems},
>             )
> 
>     written, answered = 0, []
>     for e in entries:
>         cid = e["clickup_id"]
>         was = done.get(cid)
>         if was is None:
>             append(
>                 folder,
>                 _imported_event(
>                     run,
>                     action,
>                     receipt,
>                     e,
>                     info[cid],
>                     placed[cid],
>                     live[cid],
>                     workspace_id,
>                 ),
>             )
>             written += 1
>             key = placed[cid][0]
>             word = None if isinstance(live[cid], dict) else live[cid]
>         else:
>             key, word = was["item_key"], was.get("live")
>         if word in LIVE_WORDS and (_key_text(key), LIVE_WORDS[word]) not in followed:
>             append(
>                 folder,
>                 _event(LIVE_WORDS[word], run, action, key, clickup_id=cid, answer=word),
>             )
>             answered.append((cid, word))
>     rebuild(folder)
>     done = {
>         e["clickup_id"]: {
>             "item_key": placed[e["clickup_id"]][0],
>             "kind": placed[e["clickup_id"]][1],
>         }
>         for e in entries
>     }
>     return _import_summary(action, sha, entries, done, written, answered)
> 
> 
> def _import_summary(action, sha, entries, done, written, answered):
>     return {
>         "action": action,
>         "receipt_sha256": sha,
>         "imported": written,
>         "skipped": len(entries) - written,
>         "missing": [c for c, w in answered if w == "not_found"],
>         "inaccessible": [c for c, w in answered if w == "inaccessible"],
>         "recorded": True,
>         "items": [
>             {
>                 "clickup_id": e["clickup_id"],
>                 "item_key": done[e["clickup_id"]]["item_key"],
>                 "kind": done[e["clickup_id"]].get("kind"),
>             }
>             for e in entries
>         ],
>     }
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
```
[
  {
    "story_id": "E3-F1-S1",
    "issue": 301,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 301",
    "repo": null,
    "file": null
  },
  {
    "story_id": "E3-F1-S2",
    "issue": 302,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 302"
  },
  {
    "story_id": "E3-F1-S3",
    "issue": 303,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 303"
  },
  {
    "story_id": "E3-F1-S4",
    "issue": 304,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 304"
  },
  {
    "story_id": "E3-F1-S5",
    "issue": 305,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 305",
    "repo": null,
    "file": null
  },
  {
    "story_id": "E3-F1-S6",
    "issue": 306,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 306"
  },
  {
    "story_id": "E3-F1-S7",
    "issue": 307,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 307"
  },
  {
    "story_id": "E3-F1-S8",
    "issue": 308,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 308"
  },
  {
    "story_id": "E3-F1-S9",
    "issue": 309,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 309",
    "repo": null,
    "file": null
  },
  {
    "story_id": "E3-F1-S10",
    "issue": 310,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 310"
  },
  {
    "story_id": "E3-F1-S11",
    "issue": 311,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 311"
  },
  {
    "story_id": "E3-F1-S12",
    "issue": 552,
    "owner": "Wes",
    "title": "[FEATURE] Sample story 552"
  },
  {
    "story_id": "E3-F1-S13",
    "issue": 321,
    "owner": "omar-ib",
    "title": "[FEATURE] Sample story 321",
    "repo": null,
    "file": null
  },
  {
    "story_id": "E3-F1-S14",
    "issue": 322,
    "owner": "omar-ib",
    "title": "[FEATURE] Sample story 322"
  },
  {
    "story_id": "E3-F1-S15",
    "issue": 701,
    "owner": "Ceri",
    "title": "[FEATURE] Sample story 701"
  },
  {
    "story_id": "E3-F1-S16",
    "issue": 702,
    "owner": "Rhea",
    "title": "[FEATURE] Sample story 702"
  }
]
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
```
# Story #301: [FEATURE] Sample story 301

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/301

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
```
# Story #302: [FEATURE] Sample story 302

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/302

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
```
# Story #303: [FEATURE] Sample story 303

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/303

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
```
# Story #304: [FEATURE] Sample story 304

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/304

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
```
# Story #305: [FEATURE] Sample story 305

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/305

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
```
# Story #306: [FEATURE] Sample story 306

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/306

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
```
# Story #307: [FEATURE] Sample story 307

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/307

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
```
# Story #308: [FEATURE] Sample story 308

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/308

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
```
# Story #309: [FEATURE] Sample story 309

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/309

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
```
# Story #310: [FEATURE] Sample story 310

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/310

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
```
# Story #311: [FEATURE] Sample story 311

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/311

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
```
# Story #321: [FEATURE] Sample story 321

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/321

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
```
# Story #322: [FEATURE] Sample story 322

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/322

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
```
# Story #552: [FEATURE] Sample story 552

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/552

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
```
# Story #611: [FEATURE] Sample omitted story 611

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/611

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
```
# Story #701: [FEATURE] Sample story 701

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/701

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
```
# Story #702: [FEATURE] Sample story 702

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/702

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
```
# Story #26: [FEATURE] Sample docs story 26

Repository `sample-org/docs`, base branch `integration`. Issue: https://github.com/sample-org/docs/issues/26

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
```
# Story #3: [FEATURE] Sample ops story 3

Repository `sample-org/ops`, base branch `integration`. Issue: https://github.com/sample-org/ops/issues/3

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
```
# Story #5: [FEATURE] Sample ops story 5 (header names another repository)

Repository `sample-org/other`, base branch `integration`. Issue: https://github.com/sample-org/other/issues/5

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
```
# Story #552: [BUG] Sample other-repository story 552

Repository `sample-org/tools`, base branch `integration`. Issue: https://github.com/sample-org/tools/issues/552

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
```
[
  {
    "story_id": "E1-F1-S1",
    "key": 1,
    "repo": "sample-org/web",
    "short": "web",
    "num": 1,
    "url": "https://github.com/sample-org/web/issues/1",
    "title": "[FEATURE] Sample story 1",
    "file": "1.md",
    "owner": "Rhea"
  },
  {
    "story_id": "E1-F1-S2",
    "key": 17,
    "repo": "sample-org/web",
    "short": "web",
    "num": 17,
    "url": "https://github.com/sample-org/web/issues/17",
    "title": "[FEATURE] Sample story 17",
    "file": "17.md",
    "owner": "Ceri"
  },
  {
    "story_id": "E1-F1-S3",
    "key": 35,
    "repo": "sample-org/web",
    "short": "web",
    "num": 35,
    "url": "https://github.com/sample-org/web/issues/35",
    "title": "[FEATURE] Sample story 35",
    "file": "35.md",
    "owner": "Wren"
  },
  {
    "story_id": "E1-F1-S4",
    "key": 129,
    "repo": "sample-org/web",
    "short": "web",
    "num": 129,
    "url": "https://github.com/sample-org/web/issues/129",
    "title": "[FEATURE] Sample story 129",
    "file": "129.md",
    "owner": "Ceri"
  },
  {
    "story_id": "E1-F1-S5",
    "key": 552,
    "repo": "sample-org/web",
    "short": "web",
    "num": 552,
    "url": "https://github.com/sample-org/web/issues/552",
    "title": "[FEATURE] Sample story 552",
    "file": "552.md",
    "owner": "Rhea"
  },
  {
    "story_id": "E1-F1-S6",
    "key": 552,
    "repo": "sample-org/tools",
    "short": "tools",
    "num": 552,
    "url": "https://github.com/sample-org/tools/issues/552",
    "title": "[BUG] Sample other-repository story 552",
    "file": "tools-552.md",
    "owner": "Ceri"
  }
]
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
```
# Story #1: [FEATURE] Sample story 1

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/1

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
```
# Story #129: [FEATURE] Sample story 129

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/129

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
```
# Story #17: [FEATURE] Sample story 17

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/17

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
```
# Story #35: [FEATURE] Sample story 35

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/35

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
```
# Story #552: [FEATURE] Sample story 552

Repository `sample-org/web`, base branch `integration`. Issue: https://github.com/sample-org/web/issues/552

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
```
# Story #26: [FEATURE] Sample docs story 26

Repository `sample-org/docs`, base branch `integration`. Issue: https://github.com/sample-org/docs/issues/26

A made-up story file for the tests: nothing here is a real story.
```
## FILE tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
```
# Story #552: [BUG] Sample other-repository story 552

Repository `sample-org/tools`, base branch `integration`. Issue: https://github.com/sample-org/tools/issues/552

A made-up story file for the tests: nothing here is a real story.
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## FILE tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
```
{
  "_provenance": "A made-up receipt with the layout of a hand-made push receipt of the third iteration: one item of type story with no assignee and no issues key, two items of type subtask with the key parent_clickup_id, and bare issue numbers (twelve and two). Every id, name and url is invented.",
  "list_id": "list0001",
  "source": "sample handoff files of the third iteration (integration)",
  "status": "to do",
  "due": "2027-01-01",
  "created": [
    {
      "clickup_id": "task0301",
      "url": "https://app.clickup.com/t/task0301",
      "name": "Sample iteration 3: Wes's epic E3 and Omar's epic E4",
      "assignees": [],
      "type": "story"
    },
    {
      "clickup_id": "task0302",
      "url": "https://app.clickup.com/t/task0302",
      "name": "Wes Harlan: iteration 3 epic E3 (12 stories)",
      "parent_clickup_id": "task0301",
      "assignees": [
        "Wes Harlan"
      ],
      "issues": [
        301,
        302,
        303,
        304,
        305,
        306,
        307,
        308,
        309,
        310,
        311,
        552
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0303",
      "url": "https://app.clickup.com/t/task0303",
      "name": "Omar Tolliver: iteration 3 epic E4 (2 stories)",
      "parent_clickup_id": "task0301",
      "assignees": [
        "Omar Tolliver"
      ],
      "issues": [
        321,
        322
      ],
      "type": "subtask"
    }
  ]
}
```
## FILE tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
```
{
  "_provenance": "A made-up receipt with the layout of a hand-made push receipt of the fourth iteration: five items of type story with no parent and no issues, twelve items of type subtask with the key parent, one assignee name each. Every id, name and url is invented; the issue sets are those of the made-up planning run of planrun.py.",
  "list_id": "list0001",
  "source": {
    "repository": "sample-org/web",
    "path": ".dev/iterations/iteration-4/stories.json",
    "branch": "integration"
  },
  "status": "to do",
  "due": "2027-01-15",
  "created": [
    {
      "clickup_id": "task0401",
      "url": "https://app.clickup.com/t/task0401",
      "name": "Sample iteration 4: Coordinators and watchers",
      "parent": null,
      "assignees": [],
      "issues": [],
      "type": "story"
    },
    {
      "clickup_id": "task0402",
      "url": "https://app.clickup.com/t/task0402",
      "name": "Rhea: iteration 4, Coordinators and watchers (16 issues)",
      "parent": "task0401",
      "assignees": [
        "Rhea Marsh"
      ],
      "issues": [
        "sample-org/web#1",
        "sample-org/web#2",
        "sample-org/web#3",
        "sample-org/web#4",
        "sample-org/web#5",
        "sample-org/web#6",
        "sample-org/web#7",
        "sample-org/web#8",
        "sample-org/web#9",
        "sample-org/web#10",
        "sample-org/web#11",
        "sample-org/web#12",
        "sample-org/web#13",
        "sample-org/web#14",
        "sample-org/web#15",
        "sample-org/web#16"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0403",
      "url": "https://app.clickup.com/t/task0403",
      "name": "Ceri: iteration 4, Coordinators and watchers (18 issues)",
      "parent": "task0401",
      "assignees": [
        "Ceri Dunmore"
      ],
      "issues": [
        "sample-org/web#17",
        "sample-org/web#18",
        "sample-org/web#19",
        "sample-org/web#20",
        "sample-org/web#21",
        "sample-org/web#22",
        "sample-org/web#23",
        "sample-org/web#24",
        "sample-org/web#25",
        "sample-org/web#26",
        "sample-org/web#27",
        "sample-org/web#28",
        "sample-org/web#29",
        "sample-org/web#30",
        "sample-org/web#31",
        "sample-org/web#32",
        "sample-org/web#33",
        "sample-org/web#34"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0404",
      "url": "https://app.clickup.com/t/task0404",
      "name": "Wren: iteration 4, Coordinators and watchers (6 issues)",
      "parent": "task0401",
      "assignees": [
        "Wren"
      ],
      "issues": [
        "sample-org/web#35",
        "sample-org/web#36",
        "sample-org/web#37",
        "sample-org/web#38",
        "sample-org/web#39",
        "sample-org/web#40"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0405",
      "url": "https://app.clickup.com/t/task0405",
      "name": "Sample iteration 4: Worker safety and review quality",
      "parent": null,
      "assignees": [],
      "issues": [],
      "type": "story"
    },
    {
      "clickup_id": "task0406",
      "url": "https://app.clickup.com/t/task0406",
      "name": "Ceri: iteration 4, Worker safety and review quality (21 issues)",
      "parent": "task0405",
      "assignees": [
        "Ceri Dunmore"
      ],
      "issues": [
        "sample-org/web#41",
        "sample-org/web#42",
        "sample-org/web#43",
        "sample-org/web#44",
        "sample-org/web#45",
        "sample-org/web#46",
        "sample-org/web#47",
        "sample-org/web#48",
        "sample-org/web#49",
        "sample-org/web#50",
        "sample-org/web#51",
        "sample-org/web#52",
        "sample-org/web#53",
        "sample-org/web#54",
        "sample-org/web#55",
        "sample-org/web#56",
        "sample-org/web#57",
        "sample-org/web#58",
        "sample-org/web#59",
        "sample-org/web#60",
        "sample-org/web#61"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0407",
      "url": "https://app.clickup.com/t/task0407",
      "name": "Wren: iteration 4, Worker safety and review quality (7 issues)",
      "parent": "task0405",
      "assignees": [
        "Wren"
      ],
      "issues": [
        "sample-org/web#62",
        "sample-org/web#63",
        "sample-org/web#64",
        "sample-org/web#65",
        "sample-org/web#66",
        "sample-org/web#67",
        "sample-org/web#68"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0408",
      "url": "https://app.clickup.com/t/task0408",
      "name": "Sample iteration 4: Platform, Orca and infrastructure",
      "parent": null,
      "assignees": [],
      "issues": [],
      "type": "story"
    },
    {
      "clickup_id": "task0409",
      "url": "https://app.clickup.com/t/task0409",
      "name": "Rhea: iteration 4, Platform, Orca and infrastructure (16 issues)",
      "parent": "task0408",
      "assignees": [
        "Rhea Marsh"
      ],
      "issues": [
        "sample-org/web#69",
        "sample-org/web#70",
        "sample-org/web#71",
        "sample-org/web#72",
        "sample-org/web#73",
        "sample-org/web#74",
        "sample-org/web#75",
        "sample-org/web#76",
        "sample-org/web#77",
        "sample-org/web#78",
        "sample-org/web#79",
        "sample-org/web#80",
        "sample-org/web#81",
        "sample-org/web#82",
        "sample-org/web#83",
        "sample-org/web#84"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0410",
      "url": "https://app.clickup.com/t/task0410",
      "name": "Ceri: iteration 4, Platform, Orca and infrastructure (18 issues)",
      "parent": "task0408",
      "assignees": [
        "Ceri Dunmore"
      ],
      "issues": [
        "sample-org/web#85",
        "sample-org/web#86",
        "sample-org/web#87",
        "sample-org/web#88",
        "sample-org/web#89",
        "sample-org/web#90",
        "sample-org/web#91",
        "sample-org/web#92",
        "sample-org/web#93",
        "sample-org/web#94",
        "sample-org/web#95",
        "sample-org/web#96",
        "sample-org/web#97",
        "sample-org/web#98",
        "sample-org/web#99",
        "sample-org/web#100",
        "sample-org/web#101",
        "sample-org/web#102"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0411",
      "url": "https://app.clickup.com/t/task0411",
      "name": "Sample iteration 4: Developer tooling, release and harness",
      "parent": null,
      "assignees": [],
      "issues": [],
      "type": "story"
    },
    {
      "clickup_id": "task0412",
      "url": "https://app.clickup.com/t/task0412",
      "name": "Rhea: iteration 4, Developer tooling, release and harness (8 issues)",
      "parent": "task0411",
      "assignees": [
        "Rhea Marsh"
      ],
      "issues": [
        "sample-org/web#103",
        "sample-org/web#104",
        "sample-org/web#105",
        "sample-org/web#106",
        "sample-org/web#107",
        "sample-org/web#108",
        "sample-org/web#109",
        "sample-org/web#110"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0413",
      "url": "https://app.clickup.com/t/task0413",
      "name": "Ceri: iteration 4, Developer tooling, release and harness (2 issues)",
      "parent": "task0411",
      "assignees": [
        "Ceri Dunmore"
      ],
      "issues": [
        "sample-org/web#111",
        "sample-org/web#112"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0414",
      "url": "https://app.clickup.com/t/task0414",
      "name": "Wren: iteration 4, Developer tooling, release and harness (11 issues)",
      "parent": "task0411",
      "assignees": [
        "Wren"
      ],
      "issues": [
        "sample-org/web#113",
        "sample-org/web#114",
        "sample-org/web#115",
        "sample-org/web#116",
        "sample-org/web#117",
        "sample-org/web#118",
        "sample-org/web#119",
        "sample-org/web#120",
        "sample-org/web#121",
        "sample-org/web#122",
        "sample-org/web#123"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0415",
      "url": "https://app.clickup.com/t/task0415",
      "name": "Sample iteration 4: Company knowledge and reporting",
      "parent": null,
      "assignees": [],
      "issues": [],
      "type": "story"
    },
    {
      "clickup_id": "task0416",
      "url": "https://app.clickup.com/t/task0416",
      "name": "Rhea: iteration 4, Company knowledge and reporting (5 issues)",
      "parent": "task0415",
      "assignees": [
        "Rhea Marsh"
      ],
      "issues": [
        "sample-org/web#124",
        "sample-org/web#125",
        "sample-org/web#126",
        "sample-org/web#127",
        "sample-org/web#128"
      ],
      "type": "subtask"
    },
    {
      "clickup_id": "task0417",
      "url": "https://app.clickup.com/t/task0417",
      "name": "Ceri: iteration 4, Company knowledge and reporting (1 issues)",
      "parent": "task0415",
      "assignees": [
        "Ceri Dunmore"
      ],
      "issues": [
        "sample-org/web#129"
      ],
      "type": "subtask"
    }
  ]
}
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## FILE tests/skills/iteration_clickup/test_import_receipt.py
```
"""The receipt and previous-handoff readers of ``lib/inputs.py`` and ``import_receipt`` of ``lib/journal.py`` (design 7 and 8).

Every case works in ``tmp_path``. ``read_task`` is a fake that answers from the receipt it is given; nothing sends a
request and nothing reads the real home folder, a real state folder or a real receipt. The receipts and handoff folders
under ``fixtures/receipts`` and ``fixtures/handoff`` have the layout of the hand-made Iteration 3 and 4 files, with made-up
ids, names and numbers.
"""

import hashlib
import json
import re
import shutil
from pathlib import Path

import pytest

from . import planrun
from .idrules import problems, string_problems
from .journal_kit import (
    EARLIER,
    KEY,
    RUN,
    install_clock,
    iteration_dir,
    journal,
    make_root,
    state,
)
from .loader import FIXTURES, load_lib

inputs = load_lib("inputs")

RECEIPTS = FIXTURES / "receipts"
HANDOFF = FIXTURES / "handoff"
THREE = RECEIPTS / "iteration3-shape.json"
FOUR = RECEIPTS / "iteration4-shape.json"
WEB = "sample-org/web"
UNMATCHED = "E-CLK-IMPORT-UNMATCHED"

# the planning config's names and the team file's aliases, with each person's made-up ClickUp user id
PEOPLE = {
    "ceri": {"names": ["Ceri", "Ceri Dunmore"], "clickup_user_id": 9000201},
    "rhea": {"names": ["Rhea", "Rhea Marsh"], "clickup_user_id": 9000202},
    "wren": {"names": ["Wren"], "clickup_user_id": 9000203},
    "omar": {"names": ["Omar", "Omar Tolliver", "omar-ib"], "clickup_user_id": 9000204},
}
LEFT_USER = 9000299  # a ClickUp user who is in no team file (the person who left, and any stranger)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)


@pytest.fixture(scope="module")
def plan(tmp_path_factory):
    """The projection of a made-up planning run with 5 features, 12 tasks and 129 stories."""
    run = planrun.build_iteration4_shaped(tmp_path_factory.mktemp("plan") / "run")
    return inputs.plan_projection(run, planrun.ITERATION["id"])


class Live:
    """The ``read_task`` callable: serves each receipt item as a live task and records every id asked."""

    def __init__(self, receipt, answers=None):
        self.entries = {e["clickup_id"]: e for e in receipt["entries"]}
        self.answers = answers or {}
        self.calls = []

    @staticmethod
    def user(name):
        want = " ".join(name.split()).casefold()
        for person in PEOPLE.values():
            if want in {n.casefold() for n in person["names"]}:
                return person["clickup_user_id"]
        return LEFT_USER

    def __call__(self, task_id):
        self.calls.append(task_id)
        answer = self.answers.get(task_id)
        if isinstance(answer, str):
            return answer
        entry = self.entries[task_id]
        task = {
            "id": task_id,
            "name": entry["name"],
            "markdown_description": f"The text of {task_id}.",
            "assignees": [{"id": self.user(n)} for n in entry["assignees"]],
            "parent": entry["parent"],
            "url": entry["url"],
            "due_date": "1798000000000",
        }
        return {**task, **(answer or {})}


def load(path, default_repo=None):
    return inputs.read_receipt(path, default_repo)


def edited(tmp_path, source, change, default_repo=None):
    """A copy of a receipt fixture changed by ``change(data)``, read through ``read_receipt``."""
    data = json.loads(Path(source).read_text(encoding="utf-8"))
    change(data)
    path = tmp_path / "edited-receipt.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return load(path, default_repo)


def importing(folder, receipt, live=None, plan=None, bare=(), people=PEOPLE):
    return journal.import_receipt(
        folder,
        receipt,
        RUN,
        people,
        live if live is not None else Live(receipt),
        plan=plan,
        bare_files=bare,
    )


def stored(folder):
    return (folder / "journal.jsonl").read_bytes()


def by_id(folder):
    return {i["clickup_id"]: i for i in journal.rebuild(folder)["items"]}


# ---------------------------------------------------------------- reading the two receipt shapes
def test_the_iteration_4_shaped_receipt_has_17_items_5_features_12_tasks_and_129_issues():
    receipt = load(FOUR)
    kinds = [e["type"] for e in receipt["entries"]]
    assert (len(kinds), kinds.count("story"), kinds.count("subtask")) == (17, 5, 12)
    features = [e for e in receipt["entries"] if e["type"] == "story"]
    assert all(e["parent"] is None and e["issues"] == [] for e in features)
    tasks = [e for e in receipt["entries"] if e["type"] == "subtask"]
    assert all(len(e["assignees"]) == 1 and e["parent"] for e in tasks)
    issues = [i for e in tasks for i in e["issues"]]
    assert len(issues) == 129 and not any(i["bare"] for i in issues)
    assert {i["repo_source"] for i in issues} == {"receipt"}
    assert receipt["sha256"] == hashlib.sha256(FOUR.read_bytes()).hexdigest()
    assert (receipt["list_id"], receipt["status"]) == ("list0001", "to do")
    assert receipt["entries"][0]["raw"] == json.loads(FOUR.read_text())["created"][0]


def test_the_iteration_3_shaped_receipt_has_one_parent_and_two_tasks_with_bare_numbers():
    receipt = load(THREE)
    parent, wes, omar = receipt["entries"]
    assert (parent["type"], parent["assignees"], parent["issues"]) == ("story", [], [])
    assert "issues" not in parent["raw"] and parent["parent"] is None
    assert [e["parent"] for e in (wes, omar)] == ["task0301", "task0301"]
    assert all(
        "parent_clickup_id" in e["raw"] and "parent" not in e["raw"]
        for e in (wes, omar)
    )
    assert (len(wes["issues"]), len(omar["issues"])) == (12, 2)
    assert all(
        i["bare"] and i["ref"] is None and i["repo_source"] is None
        for i in wes["issues"]
    )


def test_a_bare_number_takes_default_repo_provisionally_and_a_full_reference_never_does():
    bare = load(THREE, WEB)["entries"][1]["issues"]
    assert bare[-1] == {
        "number": 552,
        "repo": WEB,
        "ref": f"{WEB}#552",
        "bare": True,
        "repo_source": "default-repo",
    }
    full = load(FOUR, "other-org/other")["entries"][1]["issues"]
    assert {i["repo"] for i in full} == {WEB} and not any(i["bare"] for i in full)


@pytest.mark.parametrize(
    "why, change",
    [
        ("no list of created items", lambda d: d.pop("created")),
        ("a list that is a number", lambda d: d.update(created=7)),
        ("an item that is not an object", lambda d: d["created"].append("text")),
        ("an item with no id", lambda d: d["created"][0].pop("clickup_id")),
        ("an item of an unknown type", lambda d: d["created"][0].update(type="epic")),
        (
            "a parent that is the item itself",
            lambda d: d["created"][1].update(parent_clickup_id="task0302"),
        ),
        ("one id twice", lambda d: d["created"].append(dict(d["created"][1]))),
        (
            "assignees that are not names",
            lambda d: d["created"][1].update(assignees=[7]),
        ),
        (
            "an issue of an unknown form",
            lambda d: d["created"][1]["issues"].append("not an issue"),
        ),
        ("a boolean issue", lambda d: d["created"][1]["issues"].append(True)),
        ("issues that are not a list", lambda d: d["created"][1].update(issues="x")),
    ],
)
def test_a_receipt_of_a_shape_this_skill_does_not_know_is_refused(
    tmp_path, why, change
):
    with pytest.raises(inputs.InputError) as caught:
        edited(tmp_path, THREE, change)
    assert (caught.value.code, caught.value.exit_code) == ("E-CLK-STATE-INVALID", 4), (
        why
    )


def test_a_receipt_that_is_not_json_or_not_there_is_refused(tmp_path):
    (tmp_path / "bad.json").write_text("{not json", encoding="utf-8")
    for path in (tmp_path / "bad.json", tmp_path / "absent.json"):
        with pytest.raises(inputs.InputError) as caught:
            load(path)
        assert caught.value.code == "E-CLK-STATE-INVALID"
    with pytest.raises(ValueError):
        load(THREE, "no-slash")


# ---------------------------------------------------------------- the previous handoff
def test_the_adapter_returns_one_row_per_story_file_and_warns_about_the_ones_stories_json_omits():
    found = inputs.previous_projection(HANDOFF / "iteration-3")
    files = sorted(p.name for p in (HANDOFF / "iteration-3" / "stories").iterdir())
    assert len(files) == 21 and len(found["stories"]) == 21
    assert sorted(s["file"] for s in found["stories"]) == files
    omitted = {s["file"] for s in found["stories"] if not s["in_stories_json"]}
    assert omitted == {"611.md", "tools-552.md", "docs-26.md", "ops-3.md", "ops-5.md"}
    for name in omitted:
        assert any(
            f"stories.json omits the story file {name}" in w for w in found["warnings"]
        )
    assert all(s["warning"] for s in found["stories"] if not s["in_stories_json"])
    assert not any(s["warning"] for s in found["stories"] if s["in_stories_json"])
    assert found["bare_files"] == sorted(
        int(re.match(r"[0-9]+", f).group())
        for f in files
        if re.fullmatch(r"[0-9]+\.md", f)
    )
    assert 552 in found["bare_files"] and 611 in found["bare_files"]


def test_a_prefixed_file_takes_its_repository_from_its_own_lines_only_when_the_prefix_agrees():
    stories = {
        s["file"]: s
        for s in inputs.previous_projection(HANDOFF / "iteration-3")["stories"]
    }
    assert (stories["tools-552.md"]["ref"], stories["tools-552.md"]["repo_source"]) == (
        "sample-org/tools#552",
        "story-file",
    )
    assert stories["docs-26.md"]["ref"] == "sample-org/docs#26"
    assert stories["ops-3.md"]["ref"] == "sample-org/ops#3"
    other = stories["ops-5.md"]  # its header names another repository than its prefix
    assert (other["ref"], other["repo"]) == (None, None)
    assert "does not say which repository" in other["warning"]


def test_a_bare_story_has_no_repository_until_an_import_gave_it_one():
    stories = {
        s["file"]: s
        for s in inputs.previous_projection(HANDOFF / "iteration-3")["stories"]
    }
    bare = stories["552.md"]
    assert (bare["ref"], bare["repo"], bare["repo_source"]) == (None, None, None)
    assert bare["owner"] == "Wes" and bare["number"] == 552 and bare["story_id"]
    assert bare["clickup_id"] is None and bare["item_key"] is None


def test_a_row_with_a_file_key_names_its_file_and_a_row_without_one_is_joined_by_the_listing():
    found = inputs.previous_projection(HANDOFF / "iteration-4")
    rows = {s["file"]: s for s in found["stories"]}
    assert len(found["stories"]) == 7
    assert (
        rows["tools-552.md"]["ref"] == "sample-org/tools#552"
        and rows["tools-552.md"]["repo_source"] == "handoff"
    )
    assert rows["552.md"]["ref"] == f"{WEB}#552"
    assert rows["1.md"]["owner"] == "Rhea" and rows["1.md"]["in_stories_json"]
    assert (
        rows["docs-26.md"]["in_stories_json"] is False
        and rows["docs-26.md"]["ref"] == "sample-org/docs#26"
    )
    assert any("docs-26.md" in w for w in found["warnings"])


def test_no_file_name_is_built_from_a_guess(tmp_path, monkeypatch):
    folder = tmp_path / "handoff"
    shutil.copytree(HANDOFF / "iteration-3", folder)
    rows = json.loads((folder / "stories.json").read_text())
    rows.append(
        {
            "story_id": "E9-F9-S9",
            "issue": 998,
            "owner": "Ceri",
            "title": "no file for this one",
        }
    )
    rows.append(
        {
            "story_id": "E9-F9-S8",
            "issue": 999,
            "owner": "Ceri",
            "title": "a file that is gone",
            "file": "999-gone.md",
        }
    )
    (folder / "stories.json").write_text(json.dumps(rows))
    listing = {p.name for p in (folder / "stories").iterdir()}
    opened = []
    real = Path.read_text

    def spy(self, *args, **kwargs):
        opened.append(self)
        return real(self, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "read_text", spy)
        found = inputs.previous_projection(folder)
    by_number = {s["number"]: s for s in found["stories"] if s["in_stories_json"]}
    assert (
        by_number[998]["file"] is None and "no story file" in by_number[998]["warning"]
    )
    assert (
        by_number[999]["file"] == "999-gone.md"
        and "not in the stories folder" in by_number[999]["warning"]
    )
    assert {p.name for p in opened if p.parent.name == "stories"} <= listing
    assert len(found["stories"]) == 23  # 21 files and the two rows without a file


@pytest.mark.parametrize(
    "why, content, code",
    [
        ("not JSON", "{no", "E-CLK-PLAN-SHAPE"),
        ("not a list", "{}", "E-CLK-PLAN-SHAPE"),
        ("a row with no number", '[{"title": "x"}]', "E-CLK-PLAN-SHAPE"),
        ("a bad repository", '[{"issue": 4, "repo": "bad"}]', "E-CLK-PLAN-SHAPE"),
        ("a file that is not a name", '[{"issue": 4, "file": 5}]', "E-CLK-PLAN-SHAPE"),
    ],
)
def test_a_handoff_whose_stories_json_has_another_shape_is_refused(
    tmp_path, why, content, code
):
    (tmp_path / "stories").mkdir()
    (tmp_path / "stories.json").write_text(content)
    with pytest.raises(inputs.InputError) as caught:
        inputs.previous_projection(tmp_path)
    assert caught.value.code == code, why


def test_a_missing_handoff_folder_is_previous_missing_and_a_missing_stories_json_is_a_shape_refusal(
    tmp_path,
):
    with pytest.raises(inputs.InputError) as caught:
        inputs.previous_projection(tmp_path / "absent")
    assert caught.value.code == "E-CLK-PREVIOUS-MISSING"
    (tmp_path / "empty").mkdir()
    with pytest.raises(inputs.InputError) as caught:
        inputs.previous_projection(tmp_path / "empty")
    assert caught.value.code == "E-CLK-PLAN-SHAPE"


# ---------------------------------------------------------------- the run's own iteration
def test_the_iteration_4_receipt_imports_as_the_runs_own_iteration_with_every_task_matched_by_issue_set(
    tmp_path, plan
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    live = Live(receipt)
    done = importing(folder, receipt, live, plan=plan)
    assert (done["imported"], done["skipped"], done["recorded"]) == (17, 0, True)
    assert done["action"] == "import:" + receipt["sha256"][:12]
    mapping = journal.rebuild(folder)
    assert (mapping["origin"], mapping["list"]["id"]) == ("imported", "list0001")
    assert mapping["imported_from"] == {"path": str(FOUR), "sha256": receipt["sha256"]}
    items = {i["clickup_id"]: i for i in mapping["items"]}
    kinds = sorted(i["kind"] for i in items.values())
    assert kinds == ["feature"] * 5 + ["task"] * 12
    planned = {t["id"]: t for t in plan["tasks"]}
    keys = {tuple(i["item_key"]) for i in items.values() if i["kind"] == "task"}
    assert keys == {("task", t["feature"], t["person"]) for t in planned.values()}
    for item in items.values():
        assert item["state"] == "verified" and item["last_action"] == done["action"]
        assert (item["sent_sha256"], item["recovery_line"]) == (None, None)
        assert re.fullmatch("[0-9a-f]{64}", item["live_name_sha256"])
        assert re.fullmatch("[0-9a-f]{64}", item["live_desc_sha256"])
        if item["kind"] == "task":
            task = planned[f"{item['item_key'][1]}-{item['item_key'][2]}"]
            assert (
                item["issues"] == task["stories"]
                and item["person_id"] == task["person"]
            )
            assert item["parent_key"] == ["feature", task["feature"]]
            assert items[item["parent_clickup_id"]]["item_key"] == [
                "feature",
                task["feature"],
            ]
            assert item["assignee_ids"] == [PEOPLE[task["person"]]["clickup_user_id"]]
            assert item["due_ms"] == 1798000000000
        else:
            assert (item["issues"], item["person_id"], item["parent_key"]) == (
                [],
                None,
                None,
            )
    assert sum(len(i["issues"]) for i in items.values()) == 129
    assert len(mapping["issue_index"]) == 129
    assert live.calls == [
        e["clickup_id"] for e in receipt["entries"]
    ]  # one read each, and nothing else


def test_names_are_never_compared_so_first_names_in_item_names_change_nothing(
    tmp_path, plan
):
    receipt = load(FOUR)
    assert any(
        "Rhea" in e["name"] for e in receipt["entries"]
    )  # the names hold first names on purpose

    def rename(data):
        for n, item in enumerate(data["created"]):
            item["name"] = f"Some other name {n}"

    renamed = edited(tmp_path, FOUR, rename)
    folder = iteration_dir(make_root(tmp_path))
    assert importing(folder, renamed, plan=plan)["imported"] == 17
    assert {
        i["item_key"][2] for i in by_id(folder).values() if i["kind"] == "task"
    } == {"ceri", "rhea", "wren"}


def test_the_imported_event_carries_the_receipts_hash_and_its_own_entry(tmp_path, plan):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    importing(folder, receipt, plan=plan)
    events = journal.events(folder)
    assert [e["ev"] for e in events] == ["imported"] * 17
    assert {e["receipt_sha256"] for e in events} == {receipt["sha256"]}
    assert {e["action"] for e in events} == {"import:" + receipt["sha256"][:12]}
    assert [e["entry"] for e in events] == [e["raw"] for e in receipt["entries"]]
    assert all(e["live"] == "ok" and e["receipt_path"] == str(FOUR) for e in events)
    assert not any("repo_sources" in e or "unresolved_issues" in e for e in events)


def mutate_task(index, change):
    """Change the ``index``-th subtask of the Iteration 4 receipt."""

    def apply(data):
        change([e for e in data["created"] if e["type"] == "subtask"][index], data)

    return apply


@pytest.mark.parametrize(
    "why, change",
    [
        (
            "an issue set that matches nothing",
            mutate_task(2, lambda e, d: e["issues"].__setitem__(0, f"{WEB}#999")),
        ),
        (
            "one issue more than the planned task",
            mutate_task(2, lambda e, d: e["issues"].append(f"{WEB}#999")),
        ),
        (
            "one issue fewer than the planned task",
            mutate_task(2, lambda e, d: e["issues"].pop()),
        ),
        ("no issue at all", mutate_task(2, lambda e, d: e.update(issues=[]))),
        (
            "the person of another planned task",
            mutate_task(0, lambda e, d: e.update(assignees=["Wren"])),
        ),
        (
            "a person who is in no team file",
            mutate_task(0, lambda e, d: e.update(assignees=["Zed Stranger"])),
        ),
        (
            "a second person who is in no team file",
            mutate_task(0, lambda e, d: e["assignees"].append("Zed Stranger")),
        ),
        (
            "a bare number with no repository",
            mutate_task(1, lambda e, d: e["issues"].__setitem__(1, 18)),
        ),
        (
            "a twin of a task",
            mutate_task(
                3,
                lambda e, d: d["created"].append(
                    dict(e, clickup_id="task0499", name="A twin")
                ),
            ),
        ),
        (
            "a task under a feature of another planned feature",
            mutate_task(
                0,
                lambda e, d: e.update(
                    parent=[x for x in d["created"] if x["type"] == "story"][1][
                        "clickup_id"
                    ]
                ),
            ),
        ),
        (
            "a feature with no task items",
            lambda d: d["created"].append(
                {
                    "clickup_id": "task0498",
                    "name": "A lone feature",
                    "type": "story",
                    "parent": None,
                    "assignees": [],
                    "issues": [],
                }
            ),
        ),
        (
            "a second feature item for one planned feature",
            mutate_task(
                0,
                lambda e, d: (
                    d["created"].append(
                        dict(
                            d["created"][0],
                            clickup_id="task0497",
                            name="Another feature item",
                        )
                    ),
                    e.update(parent="task0497"),
                ),
            ),
        ),
    ],
)
def test_an_item_that_matches_nothing_gives_import_unmatched_and_writes_nothing(
    tmp_path, plan, why, change
):
    receipt = edited(tmp_path, FOUR, change)
    folder = iteration_dir(make_root(tmp_path))
    with pytest.raises(state.StateError) as caught:
        importing(folder, receipt, plan=plan)
    assert (caught.value.code, caught.value.exit_code, caught.value.iteration) == (
        UNMATCHED,
        4,
        KEY,
    ), why
    assert caught.value.detail["problems"]
    assert (
        not (folder / "journal.jsonl").exists()
        and not (folder / "mapping.json").exists()
    )


def test_a_person_whose_live_task_is_not_assigned_to_them_fails_the_own_iteration(
    tmp_path, plan
):
    receipt = load(FOUR)
    other = {"assignees": [{"id": LEFT_USER}]}
    folder = iteration_dir(make_root(tmp_path))
    with pytest.raises(state.StateError) as caught:
        importing(folder, receipt, Live(receipt, {"task0402": other}), plan=plan)
    assert caught.value.code == UNMATCHED and not (folder / "journal.jsonl").exists()


def test_the_unmatched_message_names_the_items_that_match_nothing(tmp_path, plan):
    receipt = edited(tmp_path, FOUR, mutate_task(2, lambda e, d: e.update(issues=[])))
    victim = [e for e in receipt["entries"] if e["type"] == "subtask"][2]["clickup_id"]
    with pytest.raises(state.StateError) as caught:
        importing(iteration_dir(make_root(tmp_path)), receipt, plan=plan)
    assert victim in caught.value.message


# ---------------------------------------------------------------- an earlier iteration
def test_the_same_receipt_as_an_earlier_iteration_imports_as_legacy_items_keyed_by_id(
    tmp_path,
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    assert importing(folder, receipt)["imported"] == 17
    items = by_id(folder)
    assert len(items) == 17
    for entry in receipt["entries"]:
        item = items[entry["clickup_id"]]
        parent = entry["type"] == "story"
        assert item["item_key"] == ["legacy", entry["clickup_id"]]
        assert item["kind"] == ("legacy-parent" if parent else "legacy-task")
        assert item["parent_key"] == (None if parent else ["legacy", entry["parent"]])
        assert item["parent_clickup_id"] == entry["parent"]
        assert item["issues"] == [i["ref"] for i in entry["issues"]]
        assert item["state"] == "verified" and (
            item["sent_sha256"],
            item["recovery_line"],
        ) == (None, None)
    assert {i["person_id"] for i in items.values() if i["kind"] == "legacy-task"} == {
        "ceri",
        "rhea",
        "wren",
    }
    assert sum(len(i["issues"]) for i in items.values()) == 129


def test_an_earlier_iteration_needs_no_plan_so_an_unmatched_looking_receipt_still_imports(
    tmp_path,
):
    receipt = edited(
        tmp_path, FOUR, mutate_task(2, lambda e, d: e.update(issues=[f"{WEB}#998"]))
    )
    assert (
        importing(iteration_dir(make_root(tmp_path), EARLIER), receipt)["imported"]
        == 17
    )


def test_a_person_who_left_keeps_a_null_person_id_and_the_name_in_the_imported_event(
    tmp_path,
):
    receipt = load(THREE, WEB)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(
        folder,
        receipt,
        bare=inputs.previous_projection(HANDOFF / "iteration-3")["bare_files"],
    )
    items = by_id(folder)
    left, alias = items["task0302"], items["task0303"]
    assert left["person_id"] is None and left["assignee_ids"] == [LEFT_USER]
    assert alias["person_id"] == "omar"  # "Omar Tolliver" is an alias of the person
    event = next(e for e in journal.events(folder) if e["clickup_id"] == "task0302")
    assert event["entry"]["assignees"] == ["Wes Harlan"]


def test_a_person_who_left_fails_the_import_of_the_runs_own_iteration(tmp_path, plan):
    receipt = edited(
        tmp_path, FOUR, mutate_task(0, lambda e, d: e.update(assignees=["Wes Harlan"]))
    )
    with pytest.raises(state.StateError) as caught:
        importing(iteration_dir(make_root(tmp_path)), receipt, plan=plan)
    assert caught.value.code == UNMATCHED


def test_a_matched_name_whose_live_task_does_not_hold_that_user_gets_no_person_for_an_earlier_iteration(
    tmp_path,
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(
        folder, receipt, Live(receipt, {"task0402": {"assignees": [{"id": LEFT_USER}]}})
    )
    items = by_id(folder)
    assert (
        items["task0402"]["person_id"] is None
        and items["task0403"]["person_id"] == "ceri"
    )
    assert items["task0402"]["assignee_ids"] == [LEFT_USER]


# ---------------------------------------------------------------- bare issue numbers
def test_a_bare_number_becomes_default_repo_hash_number_and_never_another_repository(
    tmp_path,
):
    receipt = load(THREE, WEB)
    handoff = inputs.previous_projection(HANDOFF / "iteration-3")
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(folder, receipt, bare=handoff["bare_files"])
    items = by_id(folder)
    wes, omar, parent = items["task0302"], items["task0303"], items["task0301"]
    assert wes["issues"] == [
        f"{WEB}#{n}"
        for n in (301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 552)
    ]
    assert omar["issues"] == [f"{WEB}#321", f"{WEB}#322"]
    assert wes["repo_sources"] == {ref: "default-repo" for ref in wes["issues"]}
    assert "unresolved_issues" not in wes and parent["issues"] == []
    assert (parent["kind"], wes["kind"]) == ("legacy-parent", "legacy-task")
    assert not any("tools" in ref for i in items.values() for ref in i["issues"])
    # the previous handoff of that iteration now joins its two 552 files to two different repositories
    rows = {
        s["file"]: s
        for s in inputs.previous_projection(
            HANDOFF / "iteration-3", journal.rebuild(folder)
        )["stories"]
    }
    assert (
        rows["552.md"]["ref"] == f"{WEB}#552"
        and rows["552.md"]["repo_source"] == "default-repo"
    )
    assert (rows["552.md"]["clickup_id"], rows["552.md"]["item_key"]) == (
        "task0302",
        ["legacy", "task0302"],
    )
    assert (
        rows["tools-552.md"]["ref"] == "sample-org/tools#552"
        and rows["tools-552.md"]["clickup_id"] is None
    )
    assert rows["301.md"]["ref"] == f"{WEB}#301" and rows["301.md"]["owner"] == "Wes"
    assert (
        rows["701.md"]["ref"] is None
    )  # no item holds that number: nothing resolves it
    assert (
        rows["322.md"]["clickup_id"] == "task0303"
        and rows["322.md"]["person_id"] == "omar"
    )


def test_without_default_repo_a_bare_number_stays_unknown_and_is_in_no_repository(
    tmp_path,
):
    receipt = load(THREE)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(
        folder,
        receipt,
        bare=inputs.previous_projection(HANDOFF / "iteration-3")["bare_files"],
    )
    items = by_id(folder)
    assert items["task0302"]["issues"] == [] and items["task0303"]["issues"] == []
    assert items["task0302"]["unresolved_issues"] == [
        301,
        302,
        303,
        304,
        305,
        306,
        307,
        308,
        309,
        310,
        311,
        552,
    ]
    assert "repo_sources" not in items["task0302"]
    rows = inputs.previous_projection(HANDOFF / "iteration-3", journal.rebuild(folder))[
        "stories"
    ]
    bare = next(s for s in rows if s["file"] == "552.md")
    assert (bare["ref"], bare["clickup_id"]) == (None, None)


def test_default_repo_needs_an_unprefixed_story_file_of_that_number_in_the_handoff(
    tmp_path,
):
    receipt = load(THREE, WEB)
    handoff = inputs.previous_projection(HANDOFF / "iteration-3")
    without = [n for n in handoff["bare_files"] if n != 552]
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(folder, receipt, bare=without)
    wes = by_id(folder)["task0302"]
    assert f"{WEB}#552" not in wes["issues"] and len(wes["issues"]) == 11
    assert wes["unresolved_issues"] == [552] and f"{WEB}#552" not in wes["repo_sources"]


def test_a_bare_number_of_the_runs_own_iteration_with_no_repository_is_unmatched(
    tmp_path, plan
):
    receipt = edited(
        tmp_path, FOUR, mutate_task(1, lambda e, d: e["issues"].__setitem__(1, 18))
    )
    with pytest.raises(state.StateError) as caught:
        importing(iteration_dir(make_root(tmp_path)), receipt, plan=plan)
    assert caught.value.code == UNMATCHED


def test_a_bare_number_matches_a_planned_story_through_default_repo_and_its_bare_file(
    tmp_path, plan
):
    receipt = edited(
        tmp_path, FOUR, mutate_task(1, lambda e, d: e["issues"].__setitem__(1, 18)), WEB
    )
    folder = iteration_dir(make_root(tmp_path))
    with pytest.raises(
        state.StateError
    ):  # no unprefixed file of 18 in the handoff: still unknown
        importing(folder, receipt, plan=plan, bare=[1, 17])
    importing(folder, receipt, plan=plan, bare=[18])
    item = next(
        i
        for i in by_id(folder).values()
        if i["kind"] == "task"
        and i["item_key"][2] == "ceri"
        and i["item_key"][1] == "coordinators"
    )
    assert item["repo_sources"] == {f"{WEB}#18": "default-repo"}


# ---------------------------------------------------------------- repeating an import
def test_an_unchanged_receipt_is_not_imported_twice(tmp_path, plan):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    importing(folder, receipt, plan=plan)
    before, mapping = stored(folder), (folder / "mapping.json").read_bytes()
    live = Live(receipt)
    again = importing(folder, receipt, live, plan=plan)
    assert (again["imported"], again["skipped"], again["recorded"]) == (0, 17, True)
    assert live.calls == []  # nothing was read either
    assert (
        stored(folder) == before and (folder / "mapping.json").read_bytes() == mapping
    )


def test_a_receipt_with_new_content_is_a_new_import(tmp_path):
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(folder, load(FOUR))
    renamed = edited(
        tmp_path, FOUR, lambda d: d["created"][0].update(name="A new name")
    )
    assert renamed["sha256"] != load(FOUR)["sha256"]
    assert importing(folder, renamed)["imported"] == 17
    assert len(journal.events(folder)) == 34


def test_a_half_imported_receipt_finishes_without_repeating_events(
    tmp_path, plan, monkeypatch
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    real, count = journal.append, {"n": 0}

    def crashing(target, event):
        count["n"] += 1
        if count["n"] == 8:
            raise RuntimeError("the host stopped")
        return real(target, event)

    monkeypatch.setattr(journal, "append", crashing)
    with pytest.raises(RuntimeError):
        importing(folder, receipt, plan=plan)
    monkeypatch.setattr(journal, "append", real)
    first = [e["clickup_id"] for e in journal.events(folder)]
    assert (
        len(first) == 7
    )  # not every listed id has its event yet, so the import is not recorded
    done = importing(folder, receipt, plan=plan)
    assert (done["imported"], done["skipped"], done["recorded"]) == (10, 7, True)
    ids = [e["clickup_id"] for e in journal.events(folder)]
    assert ids[:7] == first and sorted(ids) == sorted(
        {e["clickup_id"] for e in receipt["entries"]}
    )
    assert len(ids) == 17
    written = (folder / "mapping.json").read_bytes()
    journal.rebuild(folder)
    assert (folder / "mapping.json").read_bytes() == written


def test_a_crash_between_an_imported_event_and_its_missing_event_leaves_one_event_to_write(
    tmp_path, plan, monkeypatch
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    answers = {"task0403": "not_found"}
    real, count = journal.append, {"n": 0}

    def crashing(target, event):
        count["n"] += 1
        if count["n"] == 4:  # the missing event of the third item
            raise RuntimeError("the host stopped")
        return real(target, event)

    monkeypatch.setattr(journal, "append", crashing)
    with pytest.raises(RuntimeError):
        importing(folder, receipt, Live(receipt, answers), plan=plan)
    monkeypatch.setattr(journal, "append", real)
    assert [e["ev"] for e in journal.events(folder)] == ["imported"] * 3
    done = importing(folder, receipt, Live(receipt, answers), plan=plan)
    assert (done["imported"], done["missing"]) == (14, ["task0403"])
    kinds = [e["ev"] for e in journal.events(folder)]
    assert kinds.count("imported") == 17 and kinds.count("missing") == 1
    assert by_id(folder)["task0403"]["state"] == "missing"


# ---------------------------------------------------------------- a task that cannot be read
def test_a_task_read_as_not_found_or_refused_is_journaled_after_its_imported_event_and_the_import_goes_on(
    tmp_path, plan
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    answers = {"task0402": "not_found", "task0405": "inaccessible"}
    done = importing(folder, receipt, Live(receipt, answers), plan=plan)
    assert (done["imported"], done["recorded"]) == (17, True)
    assert (done["missing"], done["inaccessible"]) == (["task0402"], ["task0405"])
    events = journal.events(folder)
    names = [(e["ev"], e["clickup_id"]) for e in events if e["clickup_id"] in answers]
    assert names == [
        ("imported", "task0402"),
        ("missing", "task0402"),
        ("imported", "task0405"),
        ("inaccessible", "task0405"),
    ]
    assert {e["answer"] for e in events if e["ev"] in ("missing", "inaccessible")} == {
        "not_found",
        "inaccessible",
    }
    items = by_id(folder)
    assert (items["task0402"]["state"], items["task0405"]["state"]) == (
        "missing",
        "inaccessible",
    )
    gone = items["task0402"]
    assert (
        gone["live_name_sha256"],
        gone["live_desc_sha256"],
        gone["assignee_ids"],
    ) == (None, None, [])
    assert (
        gone["person_id"] == "rhea" and gone["issues"]
    )  # the receipt's own entry still places it
    assert sum(1 for i in items.values() if i["state"] == "verified") == 15
    before = stored(folder)
    again = importing(
        folder, receipt, Live(receipt, answers), plan=plan
    )  # a repeat adds nothing, not even a missing line
    assert again["imported"] == 0 and stored(folder) == before


def test_an_answer_that_is_neither_a_task_nor_a_known_word_is_refused_before_anything_is_written(
    tmp_path,
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    for answer in ("gone", 42, None):
        with pytest.raises(ValueError):
            importing(folder, receipt, lambda task_id, answer=answer: answer)
    assert not (folder / "journal.jsonl").exists()


def test_an_unreadable_journal_stops_the_import_for_that_iteration(tmp_path):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    (folder / "journal.jsonl").write_bytes(b"{not json\n")
    with pytest.raises(state.StateError) as caught:
        importing(folder, receipt)
    assert (
        caught.value.code == "E-CLK-STATE-INVALID" and caught.value.iteration == EARLIER
    )


def test_the_import_changes_nothing_but_its_iteration_folder(tmp_path, plan):
    root = make_root(tmp_path)
    other = iteration_dir(root, "teamone-other")
    importing(iteration_dir(root), load(FOUR), plan=plan)
    assert list(other.iterdir()) == []
    assert sorted(p.name for p in root.iterdir()) == [
        "teamone-iteration-4",
        "teamone-other",
    ]
    assert sorted(p.name for p in (root / KEY).iterdir()) == [
        "journal.jsonl",
        "mapping.json",
    ]


# ---------------------------------------------------------------- the fixtures
def test_every_new_fixture_passes_the_id_scan_of_idrules():
    receipts = sorted(RECEIPTS.glob("*.json"))
    assert [p.name for p in receipts] == [
        "iteration3-shape.json",
        "iteration4-shape.json",
    ]
    for path in receipts:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert problems(data, strict=False) == [], (
            path.name
        )  # a receipt holds a due date, so it is scanned non-strict
        assert problems({k: v for k, v in data.items() if k != "due"}) == [], (
            path.name
        )  # every other value is strict
        assert not re.search(r"\b(19|20)[0-9]{2}\b", data["_provenance"])
    for path in sorted(HANDOFF.rglob("*.json")):
        assert problems(json.loads(path.read_text(encoding="utf-8"))) == [], path
    texts = sorted(HANDOFF.rglob("*.md"))
    assert len(texts) == 28
    for path in texts:
        assert string_problems(path.read_text(encoding="utf-8")) == [], path


def test_the_fixture_receipts_keep_the_layout_of_the_hand_made_files():
    four = json.loads(FOUR.read_text(encoding="utf-8"))
    three = json.loads(THREE.read_text(encoding="utf-8"))
    assert (
        set(four) - {"_provenance"}
        == set(three) - {"_provenance"}
        == {"list_id", "source", "status", "due", "created"}
    )
    assert isinstance(four["source"], dict) and isinstance(three["source"], str)
    assert {tuple(sorted(e)) for e in four["created"] if e["type"] == "subtask"} == {
        ("assignees", "clickup_id", "issues", "name", "parent", "type", "url")
    }
    assert {tuple(sorted(e)) for e in three["created"] if e["type"] == "subtask"} == {
        (
            "assignees",
            "clickup_id",
            "issues",
            "name",
            "parent_clickup_id",
            "type",
            "url",
        )
    }
    assert {tuple(sorted(e)) for e in three["created"] if e["type"] == "story"} == {
        ("assignees", "clickup_id", "name", "type", "url")
    }
    assert all(isinstance(i, int) for e in three["created"][1:] for i in e["issues"])
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
