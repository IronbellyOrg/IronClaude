# Updating a model in IronClaude and Coder: `/sc:model-update`

`/sc:model-update` applies one already-decided model change to IronClaude and to Coder, tests and reviews both together, and opens two monitored pull requests: IronClaude first, Coder second. A person merges both.

> **Status, 2026-12-27: not ready for real use.** Several parts it calls are not on the main branches yet (see below), and no run with the real updaters has submitted both pull requests, even to a local stand-in.

## Use

Run it from an IronClaude checkout, in your own session or the coordinator's.

```text
/sc:model-update --issue <IronClaude issue number> [--decision <record.json>] [--coder <Coder checkout>]
/sc:model-update --model <exact upstream ID> [--decision <record.json>] [--coder <Coder checkout>]
```

- `--issue` takes the IronClaude issue of an update pair, also when you start from the Coder issue. One run does both repositories; do not run it once per issue.
- `--model` is a manual update of one exact model id.
- `--decision` applies a saved decision record instead of looking one up.

## The five stages

| Stage | What happens |
|---|---|
| 1. Decision | Reads the issue's pair markers and the decision record. Without a record for a manual update, asks the scoring command once. A model is never scored twice. |
| 2. Edit | Runs the IronClaude updater, then the Coder updater on the same decision. For a new model it first asks you for the display name, provider, class and picker position. Claude then makes the test and text edits the updater listed and has the updater check them; it asks you only for edits that need your approval or that it cannot settle. |
| 3. Test | Runs each repository's tests. |
| 4. Joint review | Both diffs are read together. |
| 5. Submit | `/sc:pr-submit --monitor 3` for IronClaude, then for Coder. |

## What it does not do

- It does not watch for new models, file or claim issues, start workers or write plans.
- It does not merge, release or deploy.
- It does not reorder models. A replacement keeps its predecessor's position, and GLM stays last in the fallback order.
- It does not distribute Coder ahead of the matching IronClaude release.
- It does not work inside a dispatched worker session.

## When it stops, and running it again

| You see | What it means | What to do |
|---|---|---|
| `held`, `retry` or `ignore` in the record | The decision is not ready. | Nothing is edited. Resolve the decision first. |
| `handoff_listed` | A replaced model holds a handoff-review seat and needs a route proof, which the updater cannot take yet. | Stop. Run no probe and write no proof by hand. |
| `ic_held` or `coder_refused` | An updater refused. Nothing was kept. | Read the detail, fix the cause, run again. |
| `unowned_changes` or `undo_incomplete` | A file changed that no updater patch explains. | Check it yourself. The command will not undo it. |
| `items_open` | Rows are still open, or a named test was skipped. | Claude finishes the listed rows and checks them again. It asks you only for approvals or what it cannot settle. A skipped test keeps rows open. |
| `stale_submit` | The saved submission no longer matches the decision or the checkouts. | Read the detail before doing anything. |

Running it again reuses the saved record, finished edits, branches and open pull requests. It never opens a second pull request. Its private state is under `~/.claude/state/model-update/` and is never put in an issue, pull request or commit.

## Checking it locally

No command here calls a model, GitHub or a remote.

```bash
CODER=/path/to/your/Coder/checkout   # set this to your own checkout first
uv run pytest tests/skills/test_model_update_command.py tests/skills/test_model_update_script.py
MODEL_UPDATE_CODER_CHECKOUT="$CODER" uv run pytest tests/skills/test_model_update_e2e.py -rs
uv run pytest tests/skills/test_model_update_handoff.py -rs
```

**A skipped test is not a pass.** `-rs` prints what each skip is missing. The end-to-end file works on disposable copies and takes hours when the real updaters run their tests.

Until the IronClaude updater in this repository applies decisions, the cases that need it skip, and the replay of past updates runs the Coder updater only.

## Parts not yet in this repository

| Part | Where it comes from |
|---|---|
| Scoring command `superclaude model-policy` | issue 1704 |
| IronClaude updater `ccsession-tag/update_models.py` | issue 1707 |
| Update-issue filing and `model-pair-show` | issue 1708 |
| Coder updater, stored decision reader and contract test 93 | the Coder repository's own changes, not on its `main` |

The skill's creator has not produced its final draft, so the skill has not been checked against it.

## Reviewed delivery

Both pull requests are reviewed and monitored. Merge IronClaude first and release it. Merge Coder only after that release holds the change: merging Coder's defaults distributes them to workspaces.

## Rolling back

Both repositories go back through their normal reviewed pull requests. Roll back Coder's model values first, so Coder is never ahead of IronClaude.

- **Coder:** restore the previous `defaults.sh`, regenerate `defaults.sha256` and publish a new, **higher** `VERSION`. Never reuse an older release identifier.
- **IronClaude:** revert the change and give the model list a **newer** version than any released. A machine that already saved the newer list ignores an older one.
- **Added slots:** keep a new Coder slot while any supported IronClaude model list still names it. A required slot that is unset stops all tier requests.
