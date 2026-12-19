130c5d0862deb45ad28268dffc850df715caebd7
Review one task for spec compliance.

Task brief: ## Task 6: Decode escapes and cover `dev/` and `probes/` in the staged-content guard

Change `guard_staged` (called by `leak_guard_main`) and `_ESCAPE_RE` in `src/superclaude/cli/review/decide/eval/leak.py` and add tests to `tests/review/decide/eval/test_leak.py`. Before the 6-word sequences of the staged diff are built, the diff text is also decoded as JSON string content so `\uXXXX` escapes (including surrogate pairs), `\"` and `\\` become their characters, in addition to the `\n`, `\t` and `\r` handling that exists. The private root now includes the `dev/` and `probes/` folders that sit beside the study folder in the same parent folder: a staged file whose real path lies under either fails with `E-PRIVATE-STAGED` by the path test, and the 6-word sequences of the excerpts and probe texts in them are searched as the study's excerpts are. [R2-F6] `guard_staged` also searches the excerpts and keys of dropped cases (`dropped/<id>/excerpts` and `dropped/<id>/keys` under the study root, and `dev/dropped/<id>/...` for development cases) when those folders exist (Task 13 creates them). A staged summary that only names those folders in its text still passes (the M08 rule), and a clean non-empty staged diff exits 0.

Acceptance criteria:
- Tests show a key quote with an em dash staged inside a file written with `json.dumps` defaults (escaped as `\u2014`) being caught, a staged symlink into `dev/` and into `probes/` failing with `E-PRIVATE-STAGED`, a probe text sentence staged in a file being caught, a summary that only names `dev/` passing, a synthetic dropped case whose key quote, staged in another file, is caught [R2-F6], and all the existing guard tests passing.
- `uv run pytest tests/review/decide/eval/test_leak.py -v` passes; `leak.py` imports no `subprocess` and runs `git` only through `_proc.py` with read-only subcommands.

AC ids (in the order of the Acceptance criteria list): T6.AC1, T6.AC2
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 130c5d0862deb45ad28268dffc850df715caebd7
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/leak.py b/src/superclaude/cli/review/decide/eval/leak.py
index fe0374110..dee9d5d3b 100644
--- a/src/superclaude/cli/review/decide/eval/leak.py
+++ b/src/superclaude/cli/review/decide/eval/leak.py
@@ -10,8 +10,10 @@ Requirements: FR-A-028 (h), FR-A-030, FR-A-035, FR-A-036, RV-7 (M07), M08.
   of every key's `owner_words`; one hit exits 1 (`E-AUDIT-HIT`). The reader prompts of the
   LR-1 audits live in `preflight/` and are never searched.
 - `eval leak-guard --study <dir> [--repo <dir>]` scans `git diff --cached` for every 6-word
-  sequence of every excerpt and key quote, and checks where each staged file IS (its real
-  path), never the diff text, so a summary that only names the private root passes.
+  sequence of every excerpt and key quote (also those of `dropped/<id>/`, of the `dev/` folder
+  and of the probe texts in `probes/` beside the study), also after decoding JSON string
+  escapes, and checks where each staged file IS (its real path, under the study, `dev/` or
+  `probes/`), never the diff text, so a summary that only names the private root passes.
   `E-PRIVATE-STAGED` on a hit, `E-NOTHING-STAGED` when nothing is staged (RV-7).
 - `assert_private_root(path)` exits 1 with `E-PRIVATE-ROOT` when the root or any ancestor
   holds a `.git` entry (FR-A-035). Every eval command calls it first with its study folder.
@@ -35,6 +37,7 @@ from superclaude.cli.review.decide.eval import _proc, cases
 
 CASES_DIRNAME = "cases"
 EXCERPTS_DIRNAME = "excerpts"
+DROPPED_DIRNAME = "dropped"  # `dropped/<id>/excerpts` and `dropped/<id>/keys` (R2-F6)
 # Where arm and judge prompts live (layout of requirements section 6.3). Reader prompts of
 # the LR-1 audits are private and sit in `preflight/`, which is not listed here.
 PROMPT_GLOBS = (
@@ -61,6 +64,12 @@ _NUMBER_RE = re.compile(
     r"(?i)(?:#|\bissues?\s+#?|\bpull\s+request\s+#?|\bPRs?\s+#?|/(?:issues|pull)/)(\d{1,5})\b"
 )
 _ESCAPE_RE = re.compile(r"\\[ntr]")
+# One JSON string escape: a surrogate pair, a single \uXXXX, or a one-character escape.
+_JSON_ESCAPE_RE = re.compile(
+    r"\\(?:u([dD][89abAB][0-9a-fA-F]{2})\\u([dD][c-fC-F][0-9a-fA-F]{2})"
+    r"|u([0-9a-fA-F]{4})|([\"\\/bfnrt]))"
+)
+_JSON_SIMPLE = {'"': '"', "\\": "\\", "/": "/", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}
 _CASE_ID_RE = re.compile(r"c[0-9]{2}")
 
 Finding = tuple[str, int, str]  # (FAIL or FLAG, check number, detail)
@@ -417,11 +426,66 @@ def _git(repo: Path, *args: str) -> str:
     return result.stdout
 
 
+def _json_unescape(text: str) -> str:
+    """Decode JSON string escapes (`\\uXXXX` with surrogate pairs, `\\"`, `\\\\`, `\\/`, `\\b`,
+    `\\f`, `\\n`, `\\r`, `\\t`) in free text. A malformed or lone-surrogate escape stays as it
+    is, so a decoding problem never stops the guard. One left-to-right pass, so `\\\\u2014`
+    (an escaped backslash, then the letters u2014) is not read as an em dash."""
+
+    def one(m: re.Match[str]) -> str:
+        high, low, single, simple = m.groups()
+        if high:
+            return chr(0x10000 + ((int(high, 16) - 0xD800) << 10) + (int(low, 16) - 0xDC00))
+        if single:
+            code = int(single, 16)
+            return m[0] if 0xD800 <= code <= 0xDFFF else chr(code)
+        return _JSON_SIMPLE[simple]
+
+    return _JSON_ESCAPE_RE.sub(one, text)
+
+
+def _file_grams(path: Path) -> set[tuple[str, ...]]:
+    """6-word sequences of a private file; for JSON, of each decoded string on its own."""
+    raw = _read(path)
+    if path.suffix != ".json":
+        return six_grams(raw)
+    try:
+        obj = json.loads(raw)
+    except ValueError:
+        return six_grams(raw)
+    return set().union(*(six_grams(s) for s in _strings(obj)))
+
+
+def _private_sources(root: Path, prefix: str) -> dict[str, set[tuple[str, ...]]]:
+    """Grams of what one study-shaped root (a study or `dev/`) holds: its excerpts, key
+    quotes, and the excerpts and keys of its dropped cases (`dropped/<id>/...`, if present).
+
+    The study's own keys are loaded and validated as before. Keys under `dev/` and
+    `dropped/` are read as plain files, so an odd case id there cannot stop the guard."""
+    out: dict[str, set[tuple[str, ...]]] = {
+        f"excerpt {prefix}{p.relative_to(root)}": six_grams(_read(p))
+        for p in sorted((root / EXCERPTS_DIRNAME).glob("**/*.txt"))
+    }
+    if prefix:
+        for p in sorted((root / cases.KEYS_DIRNAME).glob("*.key.json")):
+            out[f"key quote {prefix}{p.name}"] = _file_grams(p)
+    else:
+        for cid, key in load_study_keys(root).items():
+            out[f"key quote {cid}"] = six_grams(key["owner_words"])
+    for sub in (EXCERPTS_DIRNAME, cases.KEYS_DIRNAME):
+        for p in sorted((root / DROPPED_DIRNAME).glob(f"*/{sub}/**/*")):
+            if p.is_file():
+                out[f"dropped {prefix}{p.relative_to(root)}"] = _file_grams(p)
+    return out
+
+
 def guard_staged(study: Path, repo: Path) -> tuple[list[str], int, int]:
     """(hit labels, staged file count, private sources scanned) for the staged diff of `repo`.
 
-    Key opener (supervisor only). Raises `E-NOTHING-STAGED` for an empty staged diff and
-    `E-NOTHING-AUDITED` when the study holds no excerpt or key quote to look for.
+    The private root is the study folder plus the `dev/` and `probes/` folders beside it
+    (the data root holds `<study>/`, `dev/`, `probes/`). Key opener (supervisor only). Raises
+    `E-NOTHING-STAGED` for an empty staged diff and `E-NOTHING-AUDITED` when nothing holds an
+    excerpt, probe text or key quote to look for.
     """
     names = [
         n for n in _git(repo, "diff", "--cached", "--name-only", "-z").split("\0") if n
@@ -434,23 +498,28 @@ def guard_staged(study: Path, repo: Path) -> tuple[list[str], int, int]:
     hits: list[str] = []
     top = _git(repo, "rev-parse", "--show-toplevel").strip()
     root = os.path.realpath(study)
+    base = Path(root).parent
+    dev, probes = base / "dev", base / "probes"
+    roots = [root, os.path.realpath(dev), os.path.realpath(probes)]
     for rel in names:  # where the file IS, never what the diff says
         where = os.path.realpath(os.path.join(top, rel))
-        if where == root or where.startswith(root + os.sep):
+        if any(where == r or where.startswith(r + os.sep) for r in roots):
             hits.append(f"staged file under the private root: {rel}")
-    private: dict[str, set[tuple[str, ...]]] = {
-        f"excerpt {p.relative_to(study)}": six_grams(_read(p))
-        for p in sorted((study / EXCERPTS_DIRNAME).glob("**/*.txt"))
-    }
-    for cid, key in load_study_keys(study).items():
-        private[f"key quote {cid}"] = six_grams(key["owner_words"])
+    private = _private_sources(study, "")
+    if os.path.realpath(dev) != root:
+        private.update(_private_sources(dev, "dev/"))
+    for p in sorted(probes.glob("**/*.json")):
+        private[f"probe probes/{p.relative_to(probes)}"] = _file_grams(p)
     private = {label: g for label, g in private.items() if g}
     if not private:
         raise cases.CaseError(
-            "no excerpt or key quote of 6 words or more to look for",
+            "no excerpt, probe text or key quote of 6 words or more to look for",
             "E-NOTHING-AUDITED",
         )
-    staged = six_grams(diff) | six_grams(_ESCAPE_RE.sub(" ", diff))
+    decoded = _json_unescape(diff)
+    staged = set().union(
+        *(six_grams(t) for t in (diff, _ESCAPE_RE.sub(" ", diff), decoded, _ESCAPE_RE.sub(" ", decoded)))
+    )
     hits += [
         f"staged text holds a {SEQ_LEN}-word sequence of {label}"
         for label, g in private.items()
diff --git a/tests/review/decide/eval/test_leak.py b/tests/review/decide/eval/test_leak.py
index 8366d6212..a3e00e704 100644
--- a/tests/review/decide/eval/test_leak.py
+++ b/tests/review/decide/eval/test_leak.py
@@ -532,6 +532,136 @@ def test_guard_never_passes_when_the_study_holds_nothing_to_look_for(study, repo
     assert code == 1 and "E-NOTHING-AUDITED" in err
 
 
+DASH_OWNER = "We settle on the second approach \u2014 because the migration path stays reversible and cheap"
+EMOJI_OWNER = "We settle on the second approach \U0001f642 because the migration path stays reversible and cheap"
+DROPPED_QUOTE = "Park the retry rewrite until the queue drains completely and the dashboards stay green"
+DEV_QUOTE = "Keep the sandbox flag off while the harness replays every recorded session twice"
+PROBE_SENTENCE = "Which of the two rollout orders leaves the fewest services unreachable during the switch"
+
+
+@pytest.mark.parametrize("owner", [DASH_OWNER, EMOJI_OWNER], ids=["em-dash", "surrogate-pair"])
+def test_guard_blocks_a_key_quote_staged_with_u_escapes(study, repo, capsys, owner):
+    write_bundle(study, owner=owner)
+    staged = json.dumps({"note": owner})  # json.dumps defaults write non-ASCII as \uXXXX
+    assert "\\u" in staged and owner not in staged
+    (repo / "scores.json").write_text(staged, encoding="utf-8")
+    git(repo, "add", "scores.json")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err and "key quote c07" in out
+
+
+def test_guard_survives_malformed_escapes_in_the_staged_diff(study, repo, capsys):
+    write_bundle(study)
+    (repo / "odd.txt").write_text('bad \\u12 and lone \\ud83d and \\q and trailing \\\n', encoding="utf-8")
+    git(repo, "add", "odd.txt")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 0, err
+    assert "0 hit(s)" in out
+
+
+def test_json_unescape_decodes_the_json_escapes_and_leaves_malformed_ones():
+    f = leak._json_unescape
+    assert f("a\\u2014b") == "a\u2014b"
+    assert f("\\ud83d\\ude42") == "\U0001f642"
+    assert f('say \\"hi\\" \\\\ \\/ \\n\\t') == 'say "hi" \\ / \n\t'
+    assert f("\\\\u2014") == "\\u2014"  # an escaped backslash, then the letters u2014
+    assert f("\\ud83d\\u0041") == "\\ud83dA"  # a lone high surrogate stays, the next escape decodes
+    for odd in ("\\u12", "\\ud83d", "\\ude42", "\\q", "tail\\"):
+        assert f(odd) == odd
+
+
+@pytest.mark.parametrize("folder", ["dev", "probes"])
+def test_guard_blocks_a_staged_symlink_into_dev_and_probes(study, repo, capsys, folder):
+    write_bundle(study)
+    target = study.parent / folder / "item.txt"
+    target.parent.mkdir()
+    target.write_text("anything at all\n", encoding="utf-8")
+    os.symlink(target, repo / "link.txt")
+    git(repo, "add", "link.txt")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err
+    assert "staged file under the private root: link.txt" in out
+
+
+def write_probe_file(study: Path, text: str) -> None:
+    probes = study.parent / "probes"
+    probes.mkdir(exist_ok=True)
+    (probes / "p01.json").write_text(
+        json.dumps({"probe_id": "p01", "question": "Q?", "options": [{"id": "o1", "text": "A"}], "context": text}),
+        encoding="utf-8",
+    )
+
+
+def test_guard_blocks_a_staged_probe_text_sentence(study, repo, capsys):
+    write_bundle(study)
+    write_probe_file(study, f"Background. {PROBE_SENTENCE}.")
+    (repo / "notes.md").write_text(f"Pasted by mistake: {PROBE_SENTENCE}\n", encoding="utf-8")
+    git(repo, "add", "notes.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err and "probe probes/p01.json" in out
+    assert "rollout" not in out + err
+
+
+def test_guard_blocks_a_staged_dev_excerpt_and_dev_key_quote(study, repo, capsys):
+    write_bundle(study)
+    dev = study.parent / "dev"
+    (dev / "excerpts" / "d01").mkdir(parents=True)
+    (dev / "excerpts" / "d01" / "x01.txt").write_text(f"Dev note. {BASE_TEXT} Done.", encoding="utf-8")
+    (dev / "keys").mkdir()
+    (dev / "keys" / "d01.key.json").write_text(json.dumps({"case_id": "d01", "owner_words": DEV_QUOTE}), encoding="utf-8")
+    (repo / "a.md").write_text(f"{BASE_TEXT}\n", encoding="utf-8")
+    (repo / "b.md").write_text(f"{DEV_QUOTE}\n", encoding="utf-8")
+    git(repo, "add", "a.md", "b.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err
+    assert "excerpt dev/excerpts/d01/x01.txt" in out and "key quote dev/d01.key.json" in out
+
+
+def test_guard_passes_a_summary_that_only_names_dev_and_probes(study, repo, capsys):
+    write_bundle(study)
+    write_probe_file(study, PROBE_SENTENCE)
+    (study.parent / "dev").mkdir()
+    (repo / "summary.md").write_text(
+        f"Development cases live in {study.parent / 'dev'} and probe items in {study.parent / 'probes'}; "
+        "dev/ and probes/ hold nothing that is committed.\n",
+        encoding="utf-8",
+    )
+    git(repo, "add", "summary.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 0, err
+    assert "0 hit(s)" in out
+
+
+def test_guard_blocks_a_staged_key_quote_of_a_dropped_case(study, repo, capsys):
+    write_bundle(study)
+    dropped = study / "dropped" / "c05"
+    (dropped / "keys").mkdir(parents=True)
+    (dropped / "excerpts").mkdir()
+    (dropped / "keys" / "c05.key.json").write_text(
+        json.dumps({"case_id": "c05", "owner_words": DROPPED_QUOTE}), encoding="utf-8"
+    )
+    (dropped / "excerpts" / "x01.txt").write_text(f"Old excerpt. {PROBE_SENTENCE}.", encoding="utf-8")
+    (repo / "scores.json").write_text(json.dumps({"note": f"x\n{DROPPED_QUOTE}\ny"}), encoding="utf-8")
+    (repo / "other.md").write_text(f"{PROBE_SENTENCE}\n", encoding="utf-8")
+    git(repo, "add", "scores.json", "other.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "E-PRIVATE-STAGED" in err
+    assert "dropped dropped/c05/keys/c05.key.json" in out
+    assert "dropped dropped/c05/excerpts/x01.txt" in out
+    assert "migration" not in out + err and "queue" not in out + err
+
+
+def test_guard_blocks_a_staged_key_quote_of_a_dropped_dev_case(study, repo, capsys):
+    write_bundle(study)
+    keys = study.parent / "dev" / "dropped" / "d02" / "keys"
+    keys.mkdir(parents=True)
+    (keys / "d02.key.json").write_text(json.dumps({"case_id": "d02", "owner_words": DEV_QUOTE}), encoding="utf-8")
+    (repo / "b.md").write_text(f"{DEV_QUOTE}\n", encoding="utf-8")
+    git(repo, "add", "b.md")
+    code, out, err = guard(study, repo, capsys)
+    assert code == 1 and "dropped dev/dropped/d02/keys/d02.key.json" in out
+
+
 def test_guard_outside_a_repository_exits_1(study, tmp_path, capsys):
     write_bundle(study)
     plain = tmp_path / "plain"

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
