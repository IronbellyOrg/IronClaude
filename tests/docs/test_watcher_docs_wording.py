"""Pin the watcher wording of issue 774: no stale "watcher always passes none", no "never run live",
the rollout evidence in the status header and cadence, and the Full Submit exception in HOW-WE-WORK.md
(its plugin copy is pinned by test_routing_plugin_parity)."""

from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_WATCHER_NONE_DOCS = [
    "docs/designs/sc-issue-claim-pipeline-flag.md",
    "docs/designs/sc-issue-command.md",
    "docs/user-guide/commands.md",
]


def _text(rel: str) -> str:
    return (_REPO / rel).read_text(encoding="utf-8")


@pytest.mark.parametrize("rel", _WATCHER_NONE_DOCS)
def test_no_unqualified_watcher_always_none(rel):
    assert "watcher always passes `--pipeline none`" not in _text(rel)


def test_watcher_design_no_longer_says_never_run_live():
    assert "never run live" not in _text("docs/designs/issue-watcher.md")


def test_how_we_work_qualifies_outward_actions_with_full_submit():
    text = _text("src/superclaude/core/HOW-WE-WORK.md")
    assert (
        "The one exception is the governed Full Submit agent's own scoped commit, push and pull request"
        in text
    )
    assert "the coordinator cannot reuse that go for its own push or merge" in text


def test_watcher_design_status_header_states_rollout_evidence():
    header = _text("docs/designs/issue-watcher.md").split("\n", 3)[2]
    assert "no schedule is installed" not in _text("docs/designs/issue-watcher.md")
    assert "`enabled` ships as `false`" in header
    assert "`* * * * *` run-all schedule was read on one host on 2026-12-03" in header
    assert "successful cycles were not verified" in header


def test_watcher_cadence_is_every_minute_as_one_host_fact():
    design = _text("docs/designs/issue-watcher.md")
    assert (
        "a `* * * * *` run-all entry, every minute, was read on one host on 2026-12-03"
        in design
    )
    handoff = _text("docs/designs/issue-watcher-zero-setup-coder-handoff.md")
    assert "Read 2026-12-03 with `crontab -l` on one host" in handoff
    assert "\n* * * * * /usr/bin/flock -n" in handoff
    assert "\n*/5 * * * * /usr/bin/flock" not in handoff
    for stale in ("no schedule is installed", "never run live"):
        assert stale not in handoff.lower()
