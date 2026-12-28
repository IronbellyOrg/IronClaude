"""Detection-contract tests (spec FR-2.1/FR-2.2, §7).

Covers the three-state classifier (T-201 polling / T-202 clean / T-203 findings),
the shipped baked-identity load path (no lock required), T-211 (a
different bot login → review not detected), and T-212 (interleaved Augment+human
reviews → only the Augment author parsed).
"""

from __future__ import annotations

import logging
import os
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.reflect.commands import _contract_status_next_command
from superclaude.pr_submit import (
    DetectionContract,
    DetectionContractLocked,
    classify,
    is_decline,
    poll_augment_review,
)
from superclaude.pr_submit.contract_setup import ContractState
from superclaude.pr_submit.contract_setup.diagnosis import _next_command
from superclaude.pr_submit.detection import untracked_by_git

AUGMENT = "augment-code[bot]"
SHIPPED = "augmentcode[bot]"
LOCAL = "custom-bot[bot]"
REL = Path(".dev/pr-monitor/detection-contract.locked.md")


def _git(cwd: Path, *args: str) -> None:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "-c",
            "protocol.file.allow=always",
            "-C",
            str(cwd),
            *args,
        ],
        check=True,
        capture_output=True,
        env=env,
    )


def _repo(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    _git(path, "init", "-q")
    return path


def _put(path: Path, login: str = LOCAL) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'```yaml\naugment_bot_login: "{login}"\n```\n', encoding="utf-8")
    return path


def _track(repo: Path, *paths: str) -> None:
    _git(repo, "add", "-f", "--", *paths)


def _armed_in(folder: Path, monkeypatch) -> str:
    """The reviewer identity that arming picks when run from ``folder``."""
    monkeypatch.chdir(folder)
    return DetectionContract.for_arming().augment_bot_login


@pytest.fixture
def contract() -> DetectionContract:
    """A synthetic, locked contract for pure classifier tests (bypasses load())."""
    return DetectionContract(
        augment_bot_login=AUGMENT,
        augment_author_association=["NONE", "CONTRIBUTOR"],
        augment_app_slug="augment-code",
        emission_shape="review",
        findings_locus="comments[]",
        locked=True,
    )


def test_t201_empty_reviews_polling(contract, load_fixture):
    """T-201: empty reviews → state = polling."""
    payload = {**load_fixture("review-clean.json"), "reviews": [], "comments": []}
    assert classify(payload, contract) == "polling"
    assert poll_augment_review(42, payload=payload, contract=contract) == "polling"


def test_t202_augment_clean(contract, load_fixture):
    """T-202: Augment review, empty findings → state = clean."""
    assert classify(load_fixture("review-clean.json"), contract) == "clean"


def test_t203_augment_findings(contract, load_fixture):
    """T-203: Augment review with findings → state = findings."""
    payload = load_fixture("review-with-findings.json")
    assert classify(payload, contract) == "findings"
    # The review's findings flag is enough on its own.
    assert classify({**payload, "comments": []}, contract) == "findings"


def test_contract_setup_next_commands_are_current_and_actionable():
    """Contract readiness next steps use the Phase-3 CLI surface and PR context."""
    missing = _next_command(ContractState.MISSING, None, None)
    validation = _next_command(
        ContractState.VALIDATION_MISSING, "IronbellyOrg/IronClaude", 42
    )
    ready = _next_command(ContractState.READY, "IronbellyOrg/IronClaude", 42)
    ready_placeholder = _next_command(ContractState.READY, None, None)

    assert (
        missing
        == "superclaude reflect contract-status --repo <owner/repo> --pr <number>"
    )
    assert (
        validation
        == "superclaude reflect contract-status --validate --repo IronbellyOrg/IronClaude --pr 42"
    )
    assert ready == "/sc:pr-submit --monitor 3 --pr 42"
    assert ready_placeholder == "/sc:pr-submit --monitor 3 --pr <number>"
    assert (
        _contract_status_next_command(
            SimpleNamespace(
                state=ContractState.READY, repo="IronbellyOrg/IronClaude", pr_number=42
            )
        )
        == "/sc:pr-submit --monitor 3 --pr 42"
    )
    assert "not yet implemented" not in missing
    assert "not yet implemented" not in validation


def test_t210_shipped_contract_arms_without_lock(tmp_path):
    """Shipped contract loads and arms without a local lock or R1 probe."""
    shipped = DetectionContract.load()
    assert shipped.augment_bot_login == "augmentcode[bot]"
    assert shipped.augment_app_slug == "augmentcode"

    unlocked = tmp_path / "detection-contract.md"
    unlocked.write_text(
        '# c\n\n```yaml\naugment_bot_login: "augmentcode[bot]"\nlocked: false\n```\n',
        encoding="utf-8",
    )
    loaded = DetectionContract.load(unlocked)
    assert loaded.locked is False
    assert loaded.augment_bot_login == "augmentcode[bot]"

    # Absent file still raises (unreadable, not a lock gate).
    with pytest.raises(DetectionContractLocked):
        DetectionContract.load(tmp_path / "does-not-exist.md")


def test_for_arming_without_override_uses_shipped_identity(tmp_path, monkeypatch):
    """for_arming() with no local override returns shipped identity and does not raise."""
    from superclaude.pr_submit import detection

    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", tmp_path / "absent.md")
    armed = DetectionContract.for_arming()
    assert armed.augment_bot_login == "augmentcode[bot]"
    assert armed.augment_app_slug == "augmentcode"


def test_unusable_override_falls_back_to_shipped(tmp_path, monkeypatch):
    """Placeholder / empty-identity override does not hide shipped baked identity."""
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text(
        '# stale\n\n```yaml\naugment_bot_login: "<PROBE-LOCKED>"\nlocked: false\n```\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)
    armed = DetectionContract.for_arming()
    assert armed.augment_bot_login == "augmentcode[bot]"
    assert armed.augment_app_slug == "augmentcode"


def test_whitespace_identity_override_falls_back_to_shipped(tmp_path, monkeypatch):
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text(
        '# stale\n\n```yaml\naugment_bot_login: " "\naugment_app_slug: "   "\n```\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)
    armed = DetectionContract.for_arming()
    assert armed.augment_bot_login == "augmentcode[bot]"
    assert armed.augment_app_slug == "augmentcode"


@pytest.mark.parametrize(
    "field, identity, author_key",
    [
        ("augment_bot_login", "augmentcode[bot]", "user"),
        ("augment_app_slug", "augmentcode", "author"),
        ("augment_bot_login", "custom-bot[bot]", "user"),
        ("augment_app_slug", "custom-bot", "author"),
    ],
)
def test_padded_identity_override_matches_author(
    tmp_path, monkeypatch, field, identity, author_key
):
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text(f'# local\n\n```yaml\n{field}: " {identity} "\n```\n')
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)
    payload = {"reviews": [{author_key: {"login": identity}, "state": "COMMENTED"}]}
    for loaded in (DetectionContract.for_arming(), DetectionContract.load(override)):
        assert classify(payload, loaded) == "clean"
        assert getattr(loaded, field) == identity
        other_field = (
            "augment_app_slug" if field == "augment_bot_login" else "augment_bot_login"
        )
        assert getattr(loaded, other_field) is None


def test_malformed_yaml_override_falls_back_to_shipped(tmp_path, monkeypatch):
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text("# stale\n\n```yaml\n{\ninvalid\n```\n", encoding="utf-8")
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)
    armed = DetectionContract.for_arming()
    assert armed.augment_bot_login == "augmentcode[bot]"
    assert armed.augment_app_slug == "augmentcode"


def test_explicit_load_malformed_yaml_raises_locked(tmp_path):
    override = tmp_path / "detection-contract.locked.md"
    override.write_text("# stale\n\n```yaml\n{\ninvalid\n```\n", encoding="utf-8")
    with pytest.raises(DetectionContractLocked, match="has malformed YAML"):
        DetectionContract.load(path=override)


def test_local_override_arms_without_touching_shipped_source(tmp_path, monkeypatch):
    """Local override wins when present; shipped baked identity arms when it is not."""
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text(
        '# local\n\n```yaml\naugment_bot_login: "custom-bot[bot]"\nlocked: true\n```\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)

    # Default load() ignores the override → shipped baked identity.
    shipped = DetectionContract.load()
    assert shipped.augment_bot_login == "augmentcode[bot]"

    # The arm path prefers the override.
    armed = DetectionContract.for_arming()
    assert armed.augment_bot_login == "custom-bot[bot]"
    assert DetectionContract.load(prefer_local_override=True).augment_bot_login == (
        "custom-bot[bot]"
    )

    # With no override present, the arm path falls back to the shipped contract.
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", tmp_path / "absent.md")
    fallback = DetectionContract.for_arming()
    assert fallback.augment_bot_login == "augmentcode[bot]"


def test_shipped_contract_carries_codex_identity_and_direct_construction_is_empty():
    """The shipped ref supplies the Codex identity and re-trigger phrase; a directly
    constructed contract keeps the Codex identities empty (fail-safe)."""
    shipped = DetectionContract.load()
    assert shipped.codex_bot_login == "chatgpt-codex-connector[bot]"
    assert shipped.codex_app_slug == "chatgpt-codex-connector"
    assert shipped.codex_retrigger_phrase == "@codex review"
    bare = DetectionContract()
    assert bare.codex_bot_login is None and bare.codex_app_slug is None


def test_override_without_codex_keys_keeps_shipped_codex_identity(
    tmp_path, monkeypatch
):
    """An override with no Codex keys (what contract setup writes) keeps Codex on."""
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text(
        '# local\n\n```yaml\naugment_bot_login: "custom-bot[bot]"\nlocked: true\n```\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)
    armed = DetectionContract.for_arming()
    assert armed.augment_bot_login == "custom-bot[bot]"
    assert armed.codex_bot_login == "chatgpt-codex-connector[bot]"
    assert armed.codex_app_slug == "chatgpt-codex-connector"
    assert armed.codex_retrigger_phrase == "@codex review"


def test_override_with_empty_codex_values_disables_codex(tmp_path, monkeypatch):
    """Explicitly empty (or null) Codex identities disable Codex for that override."""
    from superclaude.pr_submit import detection

    _git(tmp_path, "init", "-q")
    override = tmp_path / "detection-contract.locked.md"
    override.write_text(
        '# local\n\n```yaml\naugment_bot_login: "custom-bot[bot]"\n'
        'codex_bot_login: ""\ncodex_app_slug: null\nlocked: true\n```\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(detection, "_LOCAL_OVERRIDE_PATH", override)
    armed = DetectionContract.for_arming()
    assert armed.codex_bot_login is None
    assert armed.codex_app_slug is None


def test_t211_different_bot_not_detected(contract, load_fixture):
    """T-211: a comment/review from a different bot login → review not detected."""
    assert classify(load_fixture("review-non-augment.json"), contract) == "polling"


def test_tn31_known_non_augment_bot_polling():
    """T-N31 (NFR-4 fail-safe): a known non-Augment bot review stays "polling".

    The complement to T-N30: a `github-actions[bot]` review (a real, common CI bot,
    NOT the Augment reviewer) must NOT be detected as a findings/clean review — the
    fail-safe default is to keep polling (the review is "not detected"). This pins
    the unresolvable T-N31 ID from spec §6.2 (NFR-4) to a concrete assertion;
    behavior is adjacent to FM-4 / EC-10 but the named bot is the explicit subject.
    """
    locked_contract = DetectionContract(augment_bot_login=AUGMENT, locked=True)
    payload = {
        "reviews": [{"author": {"login": "github-actions[bot]"}, "has_findings": True}],
        "comments": [],
    }
    assert classify(payload, locked_contract) == "polling"


def test_t212_interleaved_only_augment_parsed(contract, load_fixture):
    """T-212: two reviews, one Augment one human → only the Augment author parsed."""
    payload = load_fixture("review-interleaved.json")
    # The Augment review carries findings; the human "APPROVED" is ignored.
    assert classify(payload, contract) == "findings"

    # With only the human review, even one flagged with findings, it stays
    # "polling": the human review never drives the state.
    human_only = {
        **payload,
        "reviews": [
            {**review, "has_findings": True}
            for review in payload["reviews"]
            if review["author"]["login"] != AUGMENT
        ],
    }
    assert len(human_only["reviews"]) == 1
    assert classify(human_only, contract) == "polling"


# --- V1.1 decline classification (FR-9.1, addendum §6.2) ---------------------
# A decline is an Augment-authored comment whose body matches BOTH the
# decline-phrase regex AND the decline-retrigger regex. It is classified FIRST so
# it is never miscounted as "findings". A stale pre-watermark decline is ignored
# (EC-23). The `contract` fixture carries the baked-default decline regexes.


@pytest.mark.inv
def test_t1110_decline_both_regexes_match(contract, load_fixture):
    """T-1110: an Augment "abnormally large" + re-trigger comment → "declined"."""
    payload = load_fixture("decline-comment.json")
    assert payload["expected"]["state"] == "declined"
    assert classify(payload, contract) == "declined"
    # The decline comment alone is a decline via the pure predicate.
    assert is_decline(payload["comments"][0], contract) is True


@pytest.mark.inv
def test_t1110b_decline_from_initial_poll(contract, load_fixture):
    """T-1110b: a decline surfaced at the INITIAL S2 poll → "declined" (FR-9.1)."""
    payload = load_fixture("decline-initial-poll.json")
    assert classify(payload, contract) == "declined"


@pytest.mark.inv
def test_t1110_decline_backtick_wrapped_trigger(contract, load_fixture):
    """T-1110 (real-shape): the REAL Augment decline renders the trigger with markdown
    backticks — ``Comment `augment review` `` — and must still classify as "declined".

    Guards the Phase-3 QA finding F1: the spec-literal ``["']?`` char class would miss
    the most common real decline shape; the default regex includes the backtick.
    """
    payload = load_fixture("decline-backtick.json")
    assert "`augment review`" in payload["comments"][0]["body"]
    assert is_decline(payload["comments"][0], contract) is True
    assert classify(payload, contract) == "declined"


@pytest.mark.inv
def test_live_markdown_decline_graphql_app_slug_classifies_declined():
    """Live PR #188 shape: GraphQL author.login uses app slug, REST bot login differs."""
    live_contract = DetectionContract(
        augment_bot_login="augmentcode[bot]",
        augment_app_slug="augmentcode",
        locked=True,
    )
    comment = {
        "author": {"login": "augmentcode"},
        "body": 'This PR is abnormally large; comment "**_augment review_**" to continue.',
        "id": 18801,
    }
    assert is_decline(comment, live_contract) is True
    assert classify({"reviews": [], "comments": [comment]}, live_contract) == "declined"


@pytest.mark.inv
def test_live_markdown_decline_rest_bot_login_classifies_declined():
    """Live PR #188 REST issue-comment shape: user.login is augmentcode[bot]."""
    live_contract = DetectionContract(
        augment_bot_login="augmentcode[bot]",
        augment_app_slug="augmentcode",
        locked=True,
    )
    comment = {
        "user": {"login": "augmentcode[bot]"},
        "body": 'This PR is abnormally large; comment "**_augment review_**" to continue.',
        "id": 18802,
    }
    assert is_decline(comment, live_contract) is True
    assert classify({"reviews": [], "comments": [comment]}, live_contract) == "declined"


@pytest.mark.inv
def test_opt_in_241_live_comment_classifies_declined(load_fixture):
    """Live PR #241 large-PR opt-in comment → declined (not silence)."""
    live_contract = DetectionContract(
        augment_bot_login="augmentcode[bot]",
        augment_app_slug="augmentcode",
        locked=True,
    )
    payload = load_fixture("opt-in-241.json")
    assert payload["expected"]["state"] == "declined"
    assert classify(payload, live_contract) == "declined"
    assert is_decline(payload["comments"][0], live_contract) is True


@pytest.mark.inv
def test_live_markdown_decline_empty_identity_set_fail_safe():
    """Empty contract identities do not accept matching decline text."""
    empty_contract = DetectionContract(locked=True)
    comment = {
        "user": {"login": "augmentcode[bot]"},
        "body": 'This PR is abnormally large; comment "**_augment review_**" to continue.',
        "id": 18803,
    }
    assert is_decline(comment, empty_contract) is False
    assert classify({"reviews": [], "comments": [comment]}, empty_contract) == "polling"


@pytest.mark.inv
def test_t1110c_decline_wins_over_cooccurring_findings(contract):
    """Decline-FIRST ordering (FR-9.1): when a findings-bearing Augment review AND a
    decline comment co-occur, the state is "declined" — a decline is NEVER miscounted
    as "findings". Guards QA finding F2 (decline-first ordering was previously untested
    against co-occurrence; every other decline fixture has reviews=[]).
    """
    payload = {
        "reviews": [
            {
                "author": {"login": AUGMENT},
                "state": "COMMENTED",
                "has_findings": True,
            }
        ],
        "comments": [
            {
                "user": {"login": AUGMENT},
                "body": 'This PR is abnormally large; comment "augment review" to proceed.',
                "id": 4104,
            }
        ],
    }
    # Sanity: the review alone WOULD be "findings" — proving the decline must win.
    findings_only = {"reviews": payload["reviews"], "comments": []}
    assert classify(findings_only, contract) == "findings"
    # With the co-occurring decline, decline-first ordering yields "declined".
    assert classify(payload, contract) == "declined"


@pytest.mark.inv
def test_t1111_abnormally_large_without_retrigger_is_not_decline(contract):
    """T-1111: a body mentioning ONLY "abnormally large" (no re-trigger) is NOT a decline.

    Both regexes must match. With no formal review present, the state stays
    "polling" — the phrase alone never flips to "declined".
    """
    payload = {
        "reviews": [],
        "comments": [
            {
                "user": {"login": AUGMENT},
                "body": "Heads up: this diff is abnormally large.",
                "id": 4101,
            }
        ],
    }
    assert is_decline(payload["comments"][0], contract) is False
    assert classify(payload, contract) == "polling"


@pytest.mark.inv
def test_t1112_retrigger_instruction_without_phrase_is_not_decline(contract):
    """T-1112: a re-trigger instruction WITHOUT the "abnormally large" phrase is NOT a decline.

    Guards the AND requirement from the other side — a benign comment that merely
    says 'comment "augment review"' (e.g. an operator echo) must not be a decline.
    """
    payload = {
        "reviews": [],
        "comments": [
            {
                "user": {"login": AUGMENT},
                "body": 'To re-run, comment "augment review" on the PR.',
                "id": 4102,
            }
        ],
    }
    assert is_decline(payload["comments"][0], contract) is False
    assert classify(payload, contract) == "polling"


@pytest.mark.inv
def test_t1112b_decline_from_non_augment_author_ignored(contract):
    """T-1112b: a decline-shaped comment from a NON-Augment author is NOT a decline (T-211 sibling)."""
    payload = {
        "reviews": [],
        "comments": [
            {
                "user": {"login": "octocat"},
                "body": 'This PR is abnormally large; comment "augment review".',
                "id": 4103,
            }
        ],
    }
    assert is_decline(payload["comments"][0], contract) is False
    assert classify(payload, contract) == "polling"


@pytest.mark.inv
def test_ec23_t1118_stale_pre_watermark_decline_ignored(contract, load_fixture):
    """EC-23 / T-1118: a decline OLDER than the watermark is ignored; the same decline
    with no watermark (None) is accepted."""
    payload = load_fixture("stale-decline-pre-watermark.json")
    comment = payload["comments"][0]
    watermark = payload["watermark"]
    # With the watermark, the stale decline is ignored.
    assert is_decline(comment, contract, watermark=watermark) is False
    assert classify(payload, contract, watermark=watermark) != "declined"
    # With no watermark (None), the same decline IS accepted.
    assert is_decline(comment, contract, watermark=None) is True
    assert classify(payload, contract) == "declined"


@pytest.mark.inv
def test_t1117_ec22_attributed_rereview_wins_over_decline(contract):
    """T-1117 / EC-22 / FR-9.5: at the S5 re-trigger poll, a GENUINE attributed re-review
    (a real review newer than the watermark) WINS over a co-occurring decline (review >
    decline — the App actually reviewed). The decline-first rule (FR-9.1) is overridden
    ONLY here (a watermark is set); the initial poll keeps decline-first.
    """
    watermark = "2026-06-12T09:30:00Z"
    decline = {
        "user": {"login": AUGMENT},
        "createdAt": "2026-06-12T10:00:00Z",
        "body": 'abnormally large; comment "augment review"',
        "id": 4201,
    }
    # A genuine attributed re-review needs submission time and the expected commit.
    head = "a" * 40
    rereview_findings = {
        "author": {"login": AUGMENT},
        "submittedAt": "2026-06-12T10:05:00Z",
        "commit_id": head,
        "state": "COMMENTED",
        "has_findings": True,
    }
    payload = {"head_sha": head, "reviews": [rereview_findings], "comments": [decline]}
    # Review wins → "findings" (NOT "declined"), proceed as an attributed re-review.
    assert classify(payload, contract, watermark=watermark) == "findings"
    # A clean attributed re-review + the same decline → "clean" (review still wins).
    clean_rereview = {**rereview_findings, "has_findings": False}
    assert (
        classify(
            {"head_sha": head, "reviews": [clean_rereview], "comments": [decline]},
            contract,
            watermark=watermark,
        )
        == "clean"
    )
    # Contrast — at the INITIAL poll (watermark=None), decline-first (FR-9.1) holds.
    assert classify(payload, contract, watermark=None) == "declined"
    # Contrast — a decline with NO attributed re-review at S5 stays "declined".
    assert (
        classify({"reviews": [], "comments": [decline]}, contract, watermark=watermark)
        == "declined"
    )


# --- The local override counts only when git says nothing tracks it ----------


@pytest.fixture
def repo(tmp_path) -> Path:
    path = _repo(tmp_path / "repo")
    (path / ".gitignore").write_text(".dev/pr-monitor/\n", encoding="utf-8")
    return path


def test_untracked_ignored_override_is_used(repo, monkeypatch):
    _put(repo / REL)
    assert _armed_in(repo, monkeypatch) == LOCAL


def test_tracked_override_is_ignored_and_logged(repo, monkeypatch, caplog):
    _put(repo / REL)
    _track(repo, str(REL))
    with caplog.at_level(logging.WARNING):
        assert _armed_in(repo, monkeypatch) == SHIPPED
    assert "detection-contract.locked.md" in caplog.text


def test_no_override_logs_nothing(repo, monkeypatch, caplog):
    with caplog.at_level(logging.WARNING):
        assert _armed_in(repo, monkeypatch) == SHIPPED
    assert caplog.text == ""


def test_tracked_folder_link_is_ignored(repo, monkeypatch):
    _put(repo / "other" / REL.name)
    (repo / ".dev").mkdir()
    (repo / ".dev/pr-monitor").symlink_to("../other")
    _track(repo, ".dev/pr-monitor")
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_link_to_a_tracked_file_is_ignored(repo, monkeypatch):
    _put(repo / "other.md")
    _track(repo, "other.md")
    (repo / REL).parent.mkdir(parents=True)
    (repo / REL).symlink_to("../../other.md")
    assert _armed_in(repo, monkeypatch) == SHIPPED


@pytest.mark.parametrize(
    "tracked",
    [
        ".dev/pr-monitor/Detection-Contract.locked.md",
        ".dev/PR-Monitor/detection-contract.locked.md",
    ],
)
def test_other_letter_case_in_the_index_is_ignored(repo, monkeypatch, tracked):
    _put(repo / tracked, "tracked[bot]")
    _track(repo, tracked)
    _put(repo / REL)
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_look_alike_character_in_a_tracked_name_is_ignored(repo, monkeypatch):
    tracked = str(REL).replace("locked", "loc\u212aed")
    _put(repo / tracked)
    _track(repo, tracked)
    _put(repo / REL)
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_tracked_by_the_outer_repository_over_a_nested_one(repo, monkeypatch):
    _put(repo / REL)
    _track(repo, str(REL))
    _git(repo / ".dev", "init", "-q")
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_tracked_by_a_nested_repository_is_ignored(repo, monkeypatch):
    nested = _repo(repo / ".dev")
    _put(repo / REL)
    _track(nested, "pr-monitor/detection-contract.locked.md")
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_tracked_bare_layout_at_the_folder_is_ignored(repo, monkeypatch):
    folder = (repo / REL).parent
    _put(repo / REL)
    for name in ("HEAD", "config", "objects/keep", "refs/keep"):
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text("x\n", encoding="utf-8")
    _track(repo, ".dev/pr-monitor")
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_tracked_link_far_above_a_folder_is_seen(repo):
    """The probe folder sits three levels under ``.dev``."""
    (repo / "store/pr-monitor/probes/p1").mkdir(parents=True)
    (repo / ".dev").symlink_to("store")
    probe = repo / ".dev/pr-monitor/probes/p1"
    assert untracked_by_git(probe)
    _track(repo, ".dev")
    assert not untracked_by_git(probe)


@pytest.mark.parametrize("hop", ["hop", "sub/../hop"])
def test_tracked_link_in_the_middle_of_a_chain_is_seen(repo, monkeypatch, hop):
    """The person's own link leads through a tracked link to an untracked folder."""
    _put(repo / "store" / REL.name)
    (repo / "sub").mkdir()
    (repo / "hop").symlink_to("store")
    (repo / ".dev").mkdir()
    (repo / ".dev/pr-monitor").symlink_to(f"../{hop}")
    assert _armed_in(repo, monkeypatch) == LOCAL
    _track(repo, "hop")
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_a_loop_of_links_gives_no(repo):
    (repo / "a").symlink_to("b")
    (repo / "b").symlink_to("a")
    assert not untracked_by_git(repo / "a/file")


def _with_submodule(tmp_path: Path, repo: Path) -> Path:
    """``repo/.dev`` as a real submodule that holds one unrelated tracked file."""
    origin = _repo(tmp_path / "origin")
    (origin / "readme").write_text("x", encoding="utf-8")
    _track(origin, "readme")
    _git(origin, "commit", "-qm", "one")
    _git(repo, "submodule", "add", "-q", str(origin), ".dev")
    return repo / ".dev"


def test_tracked_by_a_submodule_is_ignored(tmp_path, repo, monkeypatch):
    nested = _with_submodule(tmp_path, repo)
    _put(repo / REL)
    _track(nested, "pr-monitor/detection-contract.locked.md")
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_untracked_override_in_a_submodule_is_used(tmp_path, repo, monkeypatch):
    _with_submodule(tmp_path, repo)
    _put(repo / REL)
    assert _armed_in(repo, monkeypatch) == LOCAL


def test_untracked_override_in_a_linked_worktree_is_used(tmp_path, repo, monkeypatch):
    _track(repo, ".gitignore")
    _git(repo, "commit", "-qm", "one")
    linked = tmp_path / "linked"
    _git(repo, "worktree", "add", "-q", str(linked))
    _put(linked / REL)
    assert _armed_in(linked, monkeypatch) == LOCAL


def test_own_link_to_an_untracked_folder_is_used(repo, monkeypatch):
    _put(repo / "mine" / REL.name)
    (repo / ".dev").mkdir()
    (repo / ".dev/pr-monitor").symlink_to("../mine")
    assert _armed_in(repo, monkeypatch) == LOCAL


def test_own_link_to_another_repository_is_used(tmp_path, repo, monkeypatch):
    other = _repo(tmp_path / "other")
    (other / "readme").write_text("x", encoding="utf-8")
    _track(other, "readme")
    _put(other / "pr-monitor" / REL.name)
    (repo / ".dev").symlink_to(other)
    assert _armed_in(repo, monkeypatch) == LOCAL


def test_no_repository_gives_the_shipped_contract(tmp_path, monkeypatch):
    _put(tmp_path / REL)
    assert _armed_in(tmp_path, monkeypatch) == SHIPPED


@pytest.mark.parametrize(
    "failure", [FileNotFoundError("git"), subprocess.TimeoutExpired("git", 10)]
)
def test_git_that_cannot_answer_gives_the_shipped_contract(repo, monkeypatch, failure):
    def fail(*_args, **_kwargs):
        raise failure

    _put(repo / REL)
    monkeypatch.setattr(subprocess, "run", fail)
    assert _armed_in(repo, monkeypatch) == SHIPPED


def test_unreadable_git_entry_gives_the_shipped_contract(tmp_path, monkeypatch):
    (tmp_path / ".git").write_text("not a repository pointer\n", encoding="utf-8")
    _put(tmp_path / REL)
    assert _armed_in(tmp_path, monkeypatch) == SHIPPED


@pytest.mark.parametrize("git_entry", [(), ("HEAD",)], ids=["empty", "half-made"])
def test_broken_git_folder_does_not_apply_local_settings(
    tmp_path, monkeypatch, git_entry
):
    """A folder with a broken ``.git`` must not have its own settings obeyed."""
    marker = tmp_path / "marker"
    folder = tmp_path / "folder"
    (folder / ".git").mkdir(parents=True)
    for name in git_entry:
        (folder / ".git" / name).write_text("junk\n", encoding="utf-8")
    (folder / "objects").mkdir()
    (folder / "refs").mkdir()
    (folder / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
    program = tmp_path / "program.sh"
    program.write_text(f"#!/bin/sh\ntouch {marker}\n", encoding="utf-8")
    program.chmod(0o755)
    (folder / "config").write_text(
        "[core]\n\trepositoryformatversion = 0\n\tbare = false\n"
        f"\tworktree = .\n\tfsmonitor = {program}\n",
        encoding="utf-8",
    )
    _put(folder / REL)
    assert _armed_in(folder, monkeypatch) == SHIPPED
    assert not marker.exists()


def test_git_call_carries_both_safety_settings(repo, monkeypatch):
    calls = []
    real = subprocess.run

    def record(argv, *args, **kwargs):
        calls.append(argv)
        return real(argv, *args, **kwargs)

    _put(repo / REL)
    monkeypatch.setattr(subprocess, "run", record)
    assert _armed_in(repo, monkeypatch) == LOCAL
    for argv in calls:
        assert "safe.bareRepository=explicit" in argv
        assert "core.fsmonitor=false" in argv
    assert calls


def test_git_environment_of_the_caller_does_not_change_the_answer(
    tmp_path, repo, monkeypatch
):
    _put(repo / REL)
    _track(repo, str(REL))
    other = _repo(tmp_path / "other")
    monkeypatch.setenv("GIT_DIR", str(other / ".git"))
    assert _armed_in(repo, monkeypatch) == SHIPPED
