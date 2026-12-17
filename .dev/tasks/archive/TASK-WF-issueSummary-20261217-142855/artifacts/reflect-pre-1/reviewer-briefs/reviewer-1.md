# Reviewer 1 brief (persona: analyzer)

You are auditing a PLAN (mode pre) against its source. The plan is .dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md; its source is .dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/source.md. Report only defects with evidence; a zero-finding result is valid if you state what you checked. You are read-only: never edit, write or run anything.

## T1 card excerpt

```yaml
findings:
  - id: F1
    severity: note
    claim: "Full suite, lint and sync checks (source.md:16) are not named in any task; the plan relies on the executor's final verification and the launch prompt's regression gate."
    citation: tasklist:17-22 (Constraints do not name them); source.md:16
  - id: F2
    severity: note
    claim: "Task 4 depends on reading vendor source at the pinned commit; if it is unreachable the evidence file records not-checked and Tasks 5 and 6 word the claim as unverified. That is a stated, honest fallback, not a gap."
    citation: tasklist:65-77
domains_touched: [config, tests, docs]
S_scope: 6
S_domains: 3
S_dev_density: 0.09
```

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-17T14:29Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1252 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1252

### .dev/tasks/to-do/TASK-WF-issueSummary-20261217-142855/TASK-WF-issueSummary-20261217-142855.md:1-117

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261217-142855
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Turn Ponytail off by default, keep it available for manual use

Source: ./source.md
Goal: A new install ships Ponytail's default mode as `off` with the `ponytail@ironclaude` plugin still enabled, existing users keep the mode they chose (including `lite`), and the installer tests, installation guide and Unreleased changelog describe that behavior.

## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.

## Phase 1: Shipped default and installer tests

## Task 1: Set the shipped Ponytail default mode to off

Covers: REQ-1252001

In `src/superclaude/cli/user_settings_defaults.json`, change `env.PONYTAIL_DEFAULT_MODE` from `"lite"` to `"off"` (line 15 at the time of planning). Leave `enabledPlugins."ponytail@ironclaude": true`, the `ironclaudeMarketplace` pin and every other key untouched. The merge in `apply_settings_defaults` (`src/superclaude/cli/install_user_setup.py`) reads this file, so no other source file changes.

Acceptance criteria:
- `src/superclaude/cli/user_settings_defaults.json` is valid JSON with `env.PONYTAIL_DEFAULT_MODE` equal to `"off"` and `enabledPlugins."ponytail@ironclaude"` still `true`.
- The Ponytail pin entry (`ref` v5.4.0, `sha` 4b36f09c2754e7663f93afe1ee8b79b684e59356) is byte-for-byte unchanged in `git diff`.
- `git diff` of this task touches only the one mode line of that file.

## Task 2: Update the two default-mode test expectations

Covers: REQ-1252002

Depends on: Task 1

In `tests/cli/test_install_user_setup.py`, change the two assertions that still expect `lite`: in `test_defaults_ship_ponytail_pinned` (`defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"`, line 138) and in `test_settings_defaults_add_ponytail_for_existing_users` (`settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"`, line 205) so both expect `"off"`. Keep `test_settings_defaults_keep_user_ponytail_choices` (existing `full` mode and `false` plugin value) and the pin and opt-out tests as they are.

Acceptance criteria:
- Both assertions expect `"off"`; no other assertion in the file changes.
- `uv run pytest tests/cli/test_install_user_setup.py -v` passes, including `test_defaults_ship_ponytail_pinned`, `test_settings_defaults_add_ponytail_for_existing_users` and `test_settings_defaults_keep_user_ponytail_choices`, which still preserve the user's choices.
- `uv run pytest tests/unit/test_cli_install.py -v` passes, because it exercises the same installer through the install command.

## Task 3: Add a test that an existing lite choice is kept

Covers: REQ-1252002, REQ-1252006

Depends on: Task 2

In `tests/cli/test_install_user_setup.py`, next to `test_settings_defaults_keep_user_ponytail_choices`, add `test_settings_defaults_keep_existing_ponytail_lite`. It writes a `~/.claude/settings.json` under `tmp_path` whose `env` holds `"PONYTAIL_DEFAULT_MODE": "lite"` (the value earlier releases wrote) and whose `enabledPlugins` holds `"ponytail@ironclaude": true`, runs `setup.apply_settings_defaults(home=tmp_path)`, and reads the result with the file's `_settings` helper. Use the same helpers and style as the neighbouring test.

Acceptance criteria:
- After the run `settings["env"]["PONYTAIL_DEFAULT_MODE"]` is still `"lite"` and `settings["enabledPlugins"]["ponytail@ironclaude"]` is still `True`: installing over an existing user's `lite` value does not overwrite it.
- The test fails when the merge is changed to overwrite an existing `env.PONYTAIL_DEFAULT_MODE` (it cannot pass by reading the shipped default alone).
- `uv run pytest tests/cli/test_install_user_setup.py -v` passes with the new test included.

## Phase 2: Pinned-hook evidence

## Task 4: Record what the pinned Ponytail hooks do when the mode is off

Covers: REQ-1252004, REQ-1252005

Depends on: Task 1

Write `./artifacts/t4-pinned-hooks.md`, the evidence that Task 5's documentation text may rely on. Read, without running them, the Ponytail hook files at the pinned commit `4b36f09c2754e7663f93afe1ee8b79b684e59356` (the session-start activation hook, the subagent hook and the mode-tracker hook that the pinned plugin's hooks manifest registers; the older cached v5.3.3 copy under `~/.claude/plugins/cache/ironclaude/ponytail/` names them `hooks/ponytail-activate.js`, `hooks/ponytail-subagent.js` and `hooks/ponytail-mode-tracker.js` and is only a lead, not evidence for v5.4.0). Read the files from the pinned commit's source tree with a read-only fetch; do not install, update or execute any vendor code. Cite each finding as file and line range at that commit.

Acceptance criteria:
- The artifact has one section per behavior: a session start with `PONYTAIL_DEFAULT_MODE` set to `off` emits no `PONYTAIL MODE ACTIVE` context; a subagent start with that default injects no Ponytail rules; typing `/ponytail lite` turns Ponytail on for the session.
- Each section quotes the deciding lines with file and line range at the pinned commit, or states `not checked` with the reason (for example the source was unreachable) when it could not read that file.
- The artifact says plainly that no fresh Claude session was started, so the fresh-session behavior is read from source only, and it lists any behavior that differs from the 5.3.3 lead.
- No file outside `./artifacts/` is written by this task.

## Phase 3: Installation guide

## Task 5: Rewrite the Ponytail section of the installation guide

Covers: REQ-1252003

Depends on: Task 4

In `docs/getting-started/installation.md`, update the Ponytail text (about lines 448 to 565) and the defaults table row for `env.PONYTAIL_DEFAULT_MODE` (about line 609, value `lite` becomes `off`). Say only what `./artifacts/t4-pinned-hooks.md` supports; where that file says `not checked`, word the sentence as not verified instead of asserting it. The changes:

- The opening paragraph (about lines 451 to 453): replace "runs in its always-on `lite` mode" with: the plugin stays installed and enabled, and the installer sets `PONYTAIL_DEFAULT_MODE` to `off` under `env` unless the user already set it.
- The "In `lite`, every session start" list and the "Every subagent gets the same rules" paragraph (about lines 504 to 515): make clear they describe a session whose mode is `lite`, `full` or `ultra`; with the default `off` a session start and a subagent start get no Ponytail rules.
- The mode paragraph (about lines 537 to 547): add manual activation (`/ponytail lite`, `/ponytail full`, `/ponytail ultra` turn it on for the session; bare `/ponytail` switches on at `full` when the default is `off`), and keep the `PONYTAIL_DEFAULT_MODE` override text.
- Add a short paragraph on existing users: the installer adds the key only when it is absent, so a workspace that already has `lite` (or any other value) keeps it; to move to the new default the user edits `PONYTAIL_DEFAULT_MODE` to `off` in `~/.claude/settings.json` after copying that file to a backup. No script does this for them.
- Add one or two sentences separating the two switches: `PONYTAIL_DEFAULT_MODE` only sets what a new session starts in, while `"ponytail@ironclaude": false` (the existing opt-out paragraph, unchanged) disables the whole plugin including its skills and `/ponytail` command.
- Keep the band and ledger paragraph (about lines 526 to 535) as it is, since the band module runs in every mode, and state in this task's wording that the band and ledger are not part of the default change.

Acceptance criteria:
- The guide no longer calls Ponytail "always-on" or says the installer sets `PONYTAIL_DEFAULT_MODE` to `lite`; a search of the file for those phrases finds none.
- The defaults table row for `env.PONYTAIL_DEFAULT_MODE` shows `off` and still points at the Ponytail paragraph.
- The guide states the new default, manual activation with `/ponytail lite`, that an existing user's value (including `lite`) is kept, the optional backed-up edit to move to `off`, and the difference between the default mode and disabling the plugin.
- No sentence about session or subagent behavior is stronger than the evidence in `./artifacts/t4-pinned-hooks.md`.
- The opt-out, pin-moving, unpinned-migration and band/ledger paragraphs are otherwise unchanged in `git diff`.

## Phase 4: Changelog

## Task 6: Add the Unreleased changelog entry

Covers: REQ-1252003

Depends on: Task 5

In `CHANGELOG.md`, under the existing empty `## [Unreleased]` heading (line 5), add a `### Changed: Ponytail is off by default (issue 1252)` entry with plain bullets. Do not touch the historical Ponytail installation entry further down, which records the old `lite` default as history.

Acceptance criteria:
- The entry sits under `## [Unreleased]` and before `## [6.4.1] - 2026-12-16`.
- It states the new default (`PONYTAIL_DEFAULT_MODE` is `off`, plugin still enabled), manual activation (`/ponytail lite`) and that existing users keep their current value, naming the guide section for the optional move to `off`.
- The old entry that mentions `PONYTAIL_DEFAULT_MODE=lite` is unchanged in `git diff`.
- The entry's wording on session and subagent behavior is no stronger than `./artifacts/t4-pinned-hooks.md`.
```

### src/superclaude/cli/user_settings_defaults.json:1-20

```json
{
  "outputStyle": "Pragmatic",
  "model": "opus[1m]",
  "effortLevel": "high",
  "alwaysThinkingEnabled": true,
  "verbose": false,
  "teammateMode": "auto",
  "agentPushNotifEnabled": true,
  "skipDangerousModePermissionPrompt": true,
  "skillListingBudgetFraction": 0.006,
  "enableArtifact": false,
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1",
    "CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION": "5000",
    "PONYTAIL_DEFAULT_MODE": "lite"
  },
  "modelSettings": {
    "gpt-6-astra": {
      "effortLevel": "xhigh"
    },
```

### tests/cli/test_install_user_setup.py:122-139

```python
def test_defaults_ship_ponytail_pinned() -> None:
    defaults = _defaults()
    catalog = defaults[setup._CATALOG_KEY]
    assert catalog["name"] == "ironclaude"
    assert catalog["owner"]["name"]
    assert defaults["enabledPlugins"]["ponytail@ironclaude"] is True
    entry = next(e for e in catalog["plugins"] if e["name"] == "ponytail")
    assert entry["source"] == {
        "source": "github",
        "repo": "DietrichGebert/ponytail",
        "ref": "v5.4.0",
        "sha": PONYTAIL_SHA,
    }
    # Every catalog entry is pinned to a full commit, never a branch or tag alone.
    for item in catalog["plugins"]:
        assert re.fullmatch(r"[0-9a-f]{40}", item["source"]["sha"]), item["name"]
    assert defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"
    assert "pluginConfigs" not in defaults
```

### tests/cli/test_install_user_setup.py:179-215

```python
def test_settings_defaults_add_ponytail_for_existing_users(tmp_path: Path) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    defaults = _defaults()
    catalog_plugins = ("ponytail@ironclaude", "typesafe@ironclaude")
    old_plugins = {
        p: True for p in defaults["enabledPlugins"] if p not in catalog_plugins
    }
    old_markets = dict(defaults["extraKnownMarketplaces"])
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"},
                "enabledPlugins": old_plugins,
                "extraKnownMarketplaces": old_markets,
            }
        )
    )
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    settings = _settings(tmp_path)
    assert settings["enabledPlugins"]["ponytail@ironclaude"] is True
    assert settings["enabledPlugins"]["typesafe@ironclaude"] is True
    # The catalog stays in the package; Claude Code declares the marketplace
    # itself when install_plugins adds it.
    assert setup._CATALOG_KEY not in settings
    assert "ironclaude" not in settings["extraKnownMarketplaces"]
    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"
    for plugin, value in old_plugins.items():
        # Earlier defaults turned Playwright on; it is now turned off once.
        expected = False if plugin == "playwright@claude-plugins-official" else value
        assert settings["enabledPlugins"][plugin] is expected, plugin
    for market, value in old_markets.items():
        assert settings["extraKnownMarketplaces"][market] == value
    assert setup.apply_settings_defaults(home=tmp_path) == (
        True,
        "✅ Settings defaults: already present",
    )
```

### tests/cli/test_install_user_setup.py:247-261

```python
def test_settings_defaults_keep_user_ponytail_choices(tmp_path: Path) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "env": {"PONYTAIL_DEFAULT_MODE": "full"},
                "enabledPlugins": {"ponytail@ironclaude": False},
            }
        )
    )
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    settings = _settings(tmp_path)
    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "full"
    assert settings["enabledPlugins"]["ponytail@ironclaude"] is False
```

### docs/getting-started/installation.md:448-453

```markdown
**Ponytail.** `ponytail@ironclaude` is Ponytail v5.4.0 from
`DietrichGebert/ponytail`, pinned to commit
`4b36f09c2754e7663f93afe1ee8b79b684e59356`. It adds the `ponytail-*` skills and
the `/ponytail` command, and runs in its always-on `lite` mode: the installer
sets `PONYTAIL_DEFAULT_MODE` to `lite` under `env` in `~/.claude/settings.json`
unless you already set it. The behaviour below is that of v5.4.0.
```

### docs/getting-started/installation.md:504-515

```markdown
In `lite`, every session start:

- injects Ponytail's rules at the lite level ("Build what was asked. Name the
  smaller option in one line and let the user pick."). The rules include the
  rest of Ponytail's guidance too, for example ending each reply with one or two
  lines on what was skipped and any risk;
- appends a short map of the codebase (set `PONYTAIL_MAP=0` to turn the map off);
- records the mode in `~/.claude/.ponytail-active`.

Every subagent gets the same rules. `PONYTAIL_SUBAGENT_MATCHER`, a
case-insensitive regular expression on the agent type, limits which subagents
get them; it is best-effort and injects anyway when the expression is invalid.
```

### docs/getting-started/installation.md:537-547

```markdown
To change the mode for the rest of the session, type `/ponytail off`,
`/ponytail lite`, `/ponytail full` or `/ponytail ultra`; a message that is
exactly "stop ponytail" or "normal mode" also turns it off. The level is stored
per project directory, so each worktree has its own, and any new session,
`/clear` or resume in that directory sets it back to the default. Bare
`/ponytail` reports the level when Ponytail is on, and switches it on at the
default level when it is off (`full` when the default is `off`). To change the
default, set `PONYTAIL_DEFAULT_MODE` under `env` in `~/.claude/settings.json` to
`off`, `lite`, `full` or `ultra`. The variable overrides Ponytail's own
`/ponytail default <mode>`, which prints "PONYTAIL DEFAULT SET" but has no
effect while the variable is set.
```

### docs/getting-started/installation.md:603-612

```markdown
| `agentPushNotifEnabled` | `true` | |
| `skipDangerousModePermissionPrompt` | `true` | |
| `skillListingBudgetFraction` | `0.006` | See "Startup size settings" above |
| `enableArtifact` | `false` | See "Startup size settings" above |
| `env.CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `1` | |
| `env.CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` | `5000` | |
| `env.PONYTAIL_DEFAULT_MODE` | `lite` | See the Ponytail paragraph above |
| `modelSettings.gpt-6-astra`, `.gpt-6.1-sol`, `.gpt-6-sol`, `.gpt-5.6-sol` | `{"effortLevel": "xhigh"}` for each model | |
| `enabledPlugins.frontend-design@claude-plugins-official` | `true` | |
| `enabledPlugins.playwright@claude-plugins-official` | `false` | Off by default; see the Playwright paragraph above |
```

### CHANGELOG.md:5-8

```markdown
## [Unreleased]

## [6.4.1] - 2026-12-16

```

### src/superclaude/cli/install_user_setup.py:230-290

```python
def apply_settings_defaults(home: Path | None = None) -> Tuple[bool, str]:
    home = Path.home() if home is None else Path(home)
    defaults_path = Path(__file__).resolve().parent / "user_settings_defaults.json"
    try:
        defaults = json.loads(defaults_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return False, f"❌ Settings defaults unreadable at {defaults_path}: {exc}"

    settings_path = home / ".claude" / "settings.json"
    settings, error = _load_settings(settings_path)
    if settings is None:
        return False, error

    added: List[str] = []
    for key, value in defaults.items():
        if key == _CATALOG_KEY:
            continue
        current = settings.get(key)
        if key in _NESTED_KEYS and isinstance(value, dict):
            if current is None:
                current = settings[key] = {}
            if not isinstance(current, dict):
                continue  # A user value of another shape is theirs; keep it.
            for name, entry in value.items():
                if name not in current:
                    old_id = (
                        _RENAMED_PLUGINS.get(name) if key == "enabledPlugins" else None
                    )
                    current[name] = False if current.get(old_id) is False else entry
                    added.append(f"{key}.{name}")
        elif key not in settings:
            settings[key] = value
            added.append(key)
    marker = home / _PLAYWRIGHT_OFF_MARKER
    plugins = settings.get("enabledPlugins")
    turn_off = (
        not marker.exists()
        and isinstance(plugins, dict)
        and plugins.get(_PLAYWRIGHT_PLUGIN) is True
    )
    if turn_off:
        plugins[_PLAYWRIGHT_PLUGIN] = False

    if not added and not turn_off:
        _mark(marker)
        return True, "✅ Settings defaults: already present"
    backup = _write_settings(settings_path, settings)
    _mark(marker)
    message = "✅ Settings defaults:"
    if added:
        message += f" added {len(added)} ({', '.join(added)})"
    if turn_off:
        message += (
            f"{';' if added else ''} turned {_PLAYWRIGHT_PLUGIN} off (now off by "
            f"default; {_PLAYWRIGHT_ON_HINT})"
        )
    if backup:
        message += f"\n💾 Backup: {backup}"
    return True, message


```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| REQ-1252001 | Task 1 | covered | tasklist:26-35 |
| REQ-1252002 | Task 2, Task 3 | covered | tasklist:37-61 |
| REQ-1252003 | Task 5, Task 6 | covered | tasklist:81-120 |
| REQ-1252004 | Task 4 | covered | tasklist:65-77 |
| REQ-1252005 | Task 4 | covered | tasklist:65-77 |
| REQ-1252006 | Task 3 | covered | tasklist:50-61 |
| INF-001 | Task 5 | covered | tasklist:81-100 |
| INF-002 | Task 1 and Constraints | covered | tasklist:19-22, 32-35 |
| INF-003 | Task 4 | covered | tasklist:65-77 |
| INF-004 | Task 2, Task 3 | covered | tasklist:37-61 |
| INF-005 | none | unmapped | source.md:16 |
