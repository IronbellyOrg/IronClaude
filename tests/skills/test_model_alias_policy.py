"""Model selection boundaries (issues #384 and #915).

Skills and commands retain alias-only frontmatter. Ordinary agents may also
select a ccsession tier picker ID or the picker ID of any gateway model, whether
or not that model is in a tier (owner decision of 2026-11-30, issue #915); exact
owner pins take precedence.
The data/text exceptions below do not widen skill or command frontmatter.
See ``docs/reference/model-aliases.md``.

Enforcement type: STATIC (file text and ast). The allow-lists below are the
documented exceptions; every entry carries its reason.
"""

import ast
import json
import re
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src" / "superclaude"
ALIASES = {"opus", "sonnet", "haiku", "inherit"}

# Allow-list 1: agents that pin a ccsession picker id on purpose. They stop with
# E-TIER-UNAVAILABLE outside a ccsession tier workspace (see
# src/superclaude/skills/sc-issue-protocol/refs/tiers.md).
ISSUE_WORKER_PINS = {
    "src/superclaude/agents/issue-worker-t3.md": "claude-gw-tier2b",
    "src/superclaude/agents/issue-worker-t2.md": "claude-gw-tier2",
    "src/superclaude/agents/issue-worker-t1.md": "claude-gw-tier1b",
    "src/superclaude/agents/issue-estimator.md": "claude-gw-tier2",
    # The Bash-free judging agent of /sc:issue --create (issue 963): one tier at
    # every depth, chosen by the 2026-12-01 measurement on all three tiers.
    "src/superclaude/agents/issue-judge-t2.md": "claude-gw-tier2",
    # The claim-time finder of /sc:issue (issue 1616): chosen by the frozen rule of
    # the eval of eight candidate models in that issue's plan package.
    "src/superclaude/agents/issue-allowed-files.md": "claude-gw-qwen4-max",
}

# Owner exceptions are separate from issue workers and override generic allowance.
OWNER_MODEL_PINS = {
    "src/superclaude/agents/auggie-reviewer.md": "opus",
    "src/superclaude/agents/eval-suite-author.md": "opus",
}

MODEL_ID_LOCATIONS = (
    "src/superclaude/agents/",
    "src/superclaude/cli/review/data/",
    # UNVERIFIED reserve, only if data ships here later; no existence requirement.
    "src/superclaude/cli/eval/slots/",
)
# Existing launcher/protocol text exceptions, not frontmatter permissions.
TIER_TEXT_ALLOWED = (
    "src/superclaude/skills/sc-issue-protocol/",
    "src/superclaude/skills/ccsession-tag/",
    # Issue 917: the Decide eval is eval code and names the gateway and native ids of the models it measures.
    "src/superclaude/cli/review/decide/eval/",
)

# Curated gateway tiers in packaged order, not review seats, display metadata or
# image-picker entries. Reuse the launcher's collision-sensitive ID generator.
_MODEL_HELPERS = runpy.run_path(str(SRC / "skills/ccsession-tag/models.py"))
_REVIEW_TIERS = json.loads(
    (SRC / "cli/review/data/review-tiers.default.json").read_text(encoding="utf-8")
)["aliases"]
_TIER_DATA = [
    row for row in _REVIEW_TIERS.values() if row["alias"].startswith("claude-gw-tier")
]
_DATA = json.loads(
    (SRC / "skills/ccsession-tag/ccsession-models.json").read_text(encoding="utf-8")
)
TIER_IDS = {f"claude-gw-{tier}" for tier in _DATA["tiers"]}
NAMED_IDS = set(
    _MODEL_HELPERS["assign_aliases"](
        model for row in _TIER_DATA for model in row["models"]
    ).values()
)

# Any gateway model may be named by an ordinary agent, in a tier or not. The
# repository cannot list every model the gateway serves, so the rule is the shape
# of the picker id (``gateway_alias`` in models.py: ``claude-gw-`` plus a lowercase
# slug of ``[a-z0-9.-]``), minus two reserved families: tier-shaped names that are
# not a known tier, and image-generation entries, which are not chat models.
GATEWAY_NAMED_ID = re.compile(r"claude-gw-[a-z0-9]+(?:[.-][a-z0-9]+)*")
IMAGE_MODEL_ID = re.compile(r"claude-gw-(?:.*-)?image(?:-.*)?")

# Effort levels a named gateway model refuses, from the live test of 2026-12-01
# (issue #915: 30 agent-file calls at low, medium, high, xhigh and max; evidence in
# .dev/research/915-effort-limits-20261201/). glm-5.4 answers "medium" with HTTP
# 400; every other tested model served all five. An agent naming such a model must
# set an accepted ``effort:``, because with no line it inherits the caller's effort.
REFUSED_EFFORTS = {"claude-gw-glm-5.4": {"medium"}}


# Stand-in names (issue 1716): the newest model of a family, or whatever a slot
# holds. Both rules come from the data files, never from a list of names.
_FAMILY_NAME = _MODEL_HELPERS["FAMILY_NAME"]
_SLOT_NAME = _MODEL_HELPERS["SLOT_NAME"]
_model_family = _MODEL_HELPERS["model_family"]
STAND_IN_FAMILIES = {
    _model_family(model) for row in _TIER_DATA for model in row["models"]
} | {
    _model_family(model)
    for model in _DATA["picker"]["show"]
    if not IMAGE_MODEL_ID.fullmatch(_MODEL_HELPERS["gateway_alias"](model))
}
LISTED_SLOTS = {
    slot.lower() for tier in _DATA["tiers"].values() for slot in tier["models_env"]
}


def _gateway_id_allowed(bare: str) -> bool:
    """True for a known tier id, a stand-in name, or the picker id of any
    non-image gateway model."""
    if bare.startswith(("claude-gw-claude-", "claude-gw-anthropic-")):
        return False  # the proxy gives Claude models no such name
    if _MODEL_HELPERS["STAND_IN_LIKE"].match(bare):
        if family := _FAMILY_NAME.fullmatch(bare):
            return family[1] in STAND_IN_FAMILIES
        slot = _SLOT_NAME.fullmatch(bare)
        return slot is not None and slot[1] in LISTED_SLOTS
    if bare in TIER_IDS:
        return True
    if bare.startswith("claude-gw-tier"):
        return False  # a tier-shaped name that is not a known tier
    if IMAGE_MODEL_ID.fullmatch(bare):
        return False
    return GATEWAY_NAMED_ID.fullmatch(bare) is not None


# Residual allow-list for full model ids in Python string constants:
# path -> reason. The only hit when this test was written was fixed; the Decide eval
# (issue 917) is eval code and names the native id of a model it runs.
RESIDUAL_FULL_IDS: dict[str, str] = {
    "src/superclaude/cli/review/decide/eval/case_audit.py": "Decide eval (issue 917) names the native id of its case-audit reader",
}

TIER_TEXT_DIRS = ("agents", "commands", "skills", "cli", "hooks", "core")
TEXT_SUFFIXES = {".md", ".py", ".json", ".yaml", ".yml", ".sh", ".txt", ".toml"}
FULL_ID = re.compile(r"^claude-(opus|sonnet|haiku|fable)-\d")
MODEL_FLAG_WITH_FULL_ID = re.compile(
    r"--models?[ =]+`?claude-(opus|sonnet|haiku|fable)-\d"
)


def _rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def _frontmatter_value(path: Path, name: str) -> str | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    head = text[4:].split("\n---\n", 1)[0]
    for line in head.splitlines():
        key, _, value = line.partition(":")
        if key.strip() == name:
            return value.strip().strip("\"'")
    return None


def _frontmatter_model(path: Path) -> str | None:
    return _frontmatter_value(path, "model")


def _effort_allowed(model: str, effort: str | None) -> bool:
    bare = model.removesuffix("[1m]")
    refused = set(REFUSED_EFFORTS.get(bare, ()))
    # A family name may reach any model of the family, so all their limits apply.
    # A bare slot gets no check: what it holds is the owner's to change.
    if family := _FAMILY_NAME.fullmatch(bare):
        for key, levels in REFUSED_EFFORTS.items():
            if _model_family(key.removeprefix("claude-gw-")) == family[1]:
                refused |= levels
    return not refused or (effort is not None and effort not in refused)


def _agent_name_allowed(model: str, stem: str, name: str | None) -> bool:
    """An agent on a stand-in has no digit in its name: the model behind it
    changes, so a version number there would go stale."""
    bare = model.removesuffix("[1m]")
    if not (_FAMILY_NAME.fullmatch(bare) or _SLOT_NAME.fullmatch(bare)):
        return True
    return re.search(r"[0-9]", f"{stem} {name or ''}") is None


def _markdown_under(*dirs: str) -> list[Path]:
    found = []
    for name in dirs:
        for path in sorted((SRC / name).rglob("*.md")):
            if "skills/ccsession-tag/" not in path.as_posix():
                found.append(path)
    return found


def _model_allowed(rel: str, model: str) -> bool:
    if rel in ISSUE_WORKER_PINS:
        return model == ISSUE_WORKER_PINS[rel]
    if rel in OWNER_MODEL_PINS:
        return model == OWNER_MODEL_PINS[rel]
    if model in ALIASES:
        return True
    return rel.startswith(MODEL_ID_LOCATIONS[0]) and _gateway_id_allowed(
        model.removesuffix("[1m]")
    )


def _gateway_text_allowed(rel: str) -> bool:
    return rel.startswith(MODEL_ID_LOCATIONS + TIER_TEXT_ALLOWED)


def test_frontmatter_model_is_an_alias_when_present() -> None:
    """Skills/commands use aliases; agents also accept maintained IDs after pins."""
    files = [
        *sorted((SRC / "agents").glob("*.md")),
        *sorted((SRC / "skills").glob("*/SKILL.md")),
        *sorted((SRC / "commands").glob("*.md")),
    ]
    bad = []
    for path in files:
        model = _frontmatter_model(path)
        if model is None:
            continue
        if not _model_allowed(_rel(path), model):
            bad.append(f"{_rel(path)}: {model!r}")
    assert bad == []


# D3 (issue 915): the owner requires one explicit model outcome per agent file.
def test_every_agent_has_an_explicit_model_outcome() -> None:
    """Every agent file states one ``model:`` value (owner decision D3, issue #915).

    A file with no line silently inherits the caller's model. An explicit ``inherit``
    (or an alias, tier id or pin) makes the choice visible, so an eval can tell a
    deliberate inherit from a forgotten line. ``README.md`` is an index, not an agent.
    """
    missing = [
        _rel(path)
        for path in sorted((SRC / "agents").glob("*.md"))
        if path.name != "README.md" and not _frontmatter_model(path)
    ]
    assert missing == [], f"agent files with no model line: {missing}"


# Issue 916: the plugin agent copies mirror their source's model line.
def test_plugin_agent_copies_carry_their_sources_model_line() -> None:
    """Every plugin agent copy states the same ``model:`` value as its source (issue #916).

    The plugin ships these copies on their own, so a copy that drifts from its source
    would run on another model. ``README.md`` is an index, not an agent.
    """
    folder = ROOT / "plugins" / "superclaude" / "agents"
    copies = [path for path in sorted(folder.glob("*.md")) if path.name != "README.md"]
    assert copies, f"no plugin agent copies found under {_rel(folder)}"
    bad = []
    for path in copies:
        source = SRC / "agents" / path.name
        if not source.is_file():
            bad.append(f"{_rel(path)}: no source file {_rel(source)}")
        elif _frontmatter_model(path) != _frontmatter_model(source):
            bad.append(
                f"{_rel(path)}: model {_frontmatter_model(path)!r}, "
                f"source says {_frontmatter_model(source)!r}"
            )
    assert bad == [], f"plugin agent copies that differ from their source: {bad}"


def test_agent_effort_is_one_its_named_model_accepts() -> None:
    """An agent naming a model in REFUSED_EFFORTS sets an effort that model serves."""
    bad = []
    for path in sorted((SRC / "agents").glob("*.md")):
        model = _frontmatter_model(path)
        effort = _frontmatter_value(path, "effort")
        if model is not None and not _effort_allowed(model, effort):
            bad.append(f"{_rel(path)}: {model} with effort {effort!r}")
    assert bad == []


@pytest.mark.parametrize(
    ("model", "effort", "allowed"),
    [
        ("claude-gw-glm-5.4", None, False),
        ("claude-gw-glm-5.4", "medium", False),
        ("claude-gw-glm-5.4[1m]", "medium", False),
        ("claude-gw-glm-5.4", "low", True),
        ("claude-gw-glm-5.4", "max", True),
        ("claude-gw-gpt-6.1-sol", None, True),
        ("claude-gw-gpt-6.1-sol", "medium", True),
    ],
)
def test_refused_effort_rule(model: str, effort: str | None, allowed: bool) -> None:
    assert _effort_allowed(model, effort) is allowed


def test_tier_ids_appear_only_in_allowed_paths() -> None:
    """Tier and named gateway text stays inside component-bounded locations."""
    bad = []
    for name in TIER_TEXT_DIRS:
        base = SRC / name
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
                continue
            rel = _rel(path)
            if _gateway_text_allowed(rel):
                continue
            if "claude-gw-" in path.read_text(encoding="utf-8", errors="ignore"):
                bad.append(rel)
    assert bad == []


def _docstring_ids(tree: ast.AST) -> set[int]:
    ids = set()
    for node in ast.walk(tree):
        if isinstance(
            node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
        ):
            body = node.body
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                ids.add(id(body[0].value))
    return ids


def test_python_selection_constants_are_not_full_model_ids() -> None:
    """No Python string constant selects a model by a full (dated) model id."""
    bad = []
    for path in sorted(SRC.rglob("*.py")):
        rel = _rel(path)
        if rel.startswith("src/superclaude/skills/ccsession-tag/"):
            continue
        if rel in RESIDUAL_FULL_IDS:
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError:
            continue
        docstrings = _docstring_ids(tree)
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and id(node) not in docstrings
                and FULL_ID.match(node.value)
            ):
                bad.append(f"{rel}:{node.lineno}: {node.value!r}")
    assert bad == []


def test_markdown_does_not_pass_full_model_ids_to_model_flags() -> None:
    """No agent, command or skill text hands a full model id to --model/--models."""
    bad = []
    for path in _markdown_under("agents", "commands", "skills"):
        for number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            if MODEL_FLAG_WITH_FULL_ID.search(line):
                bad.append(f"{_rel(path)}:{number}")
    assert bad == []


def test_reflect_default_model_is_an_alias() -> None:
    """The reflect CLI falls back to the plain alias, not a dated model id."""
    from superclaude.cli.reflect import commands

    assert commands._DEFAULT_MODEL in ALIASES


def test_d12_manual_test_does_not_pin_the_old_reflect_model() -> None:
    """The D12 validation script expects the alias default, not claude-opus-4-8."""
    for path in (
        "docs/testing/v5.0.0/user/D12-reflect.md",
        "docs/testing/release/guides/D12-reflect.md",
    ):
        assert "claude-opus-4-8" not in (ROOT / path).read_text(encoding="utf-8")


def test_issue_chains_use_the_default_brainstorm_models() -> None:
    """The /sc:issue chains pass no --models flag to /sc:brainstorm."""
    text = (SRC / "skills/sc-issue-protocol/refs/chains.md").read_text(encoding="utf-8")
    steps = re.findall(r"`(/sc:brainstorm[^`]*)`", text)
    assert len(steps) >= 2
    assert [step for step in steps if "--models" in step] == []


def test_cleanup_audit_docs_match_the_audit_scanner_pin() -> None:
    """audit-scanner names tier 1b, so the cleanup-audit docs name neither Haiku nor Sonnet.

    The audit agents' model is set in their agent files, so the docs do not repeat it.
    """
    assert _frontmatter_model(SRC / "agents/audit-scanner.md") == "claude-gw-tier1b"
    files = [
        *sorted((SRC / "skills/sc-cleanup-audit-protocol").rglob("*.md")),
        SRC / "commands/cleanup-audit.md",
    ]
    named = [
        _rel(p)
        for p in files
        if any(model in p.read_text(encoding="utf-8") for model in ("Haiku", "Sonnet"))
    ]
    assert named == [], f"cleanup-audit docs that name a model: {named}"


RETRY_REFS = (
    "src/superclaude/skills/sc-implement-protocol/refs/retry.md",
    "src/superclaude/skills/sc-implement-protocol/refs/ledger.md",
    "plugins/superclaude/skills/sc-implement-protocol/refs/retry.md",
    "plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md",
)


def test_retry_ladder_uses_the_variable_names_the_workspace_exports() -> None:
    """The retry ladder names exported slot variables, not underscore spellings."""
    retired = re.compile(r"T[0-4]_Model")
    bad = [
        rel
        for rel in RETRY_REFS
        if retired.search((ROOT / rel).read_text(encoding="utf-8"))
    ]
    assert bad == []
    retry = (ROOT / RETRY_REFS[0]).read_text(encoding="utf-8")
    for name in ("T2bModel01", "T2Model02", "T1Model02", "T1Model01"):
        assert name in retry


def test_mapping_document_states_the_exports_and_tiers_exist() -> None:
    """The reference page spells the three exports; the tiers are real."""
    doc = (ROOT / "docs/reference/model-aliases.md").read_text(encoding="utf-8")
    for line in (
        "ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a",
        "ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b",
        "ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2",
    ):
        assert line in doc
    models = json.loads(
        (SRC / "skills/ccsession-tag/ccsession-models.json").read_text(encoding="utf-8")
    )
    assert {"tier1a", "tier1b", "tier2"} <= set(models["tiers"])


@pytest.mark.parametrize("pin", sorted(ISSUE_WORKER_PINS))
def test_issue_worker_allow_list_entries_exist(pin: str) -> None:
    """Every allow-listed issue worker file exists (the list cannot go stale)."""
    assert (ROOT / pin).is_file()


@pytest.mark.parametrize("pin", sorted(OWNER_MODEL_PINS))
def test_owner_pin_entries_exist(pin: str) -> None:
    """Delete the matching map entry when an owner-pinned agent is removed."""
    assert (ROOT / pin).is_file()


@pytest.mark.parametrize("model", sorted(ALIASES | TIER_IDS | NAMED_IDS))
@pytest.mark.parametrize("suffix", ["", "[1m]"])
def test_ordinary_agent_model_boundary(model: str, suffix: str) -> None:
    value = model + suffix
    expected = not suffix or model not in ALIASES
    assert _model_allowed("src/superclaude/agents/example.md", value) == expected


@pytest.mark.parametrize(
    "model",
    [
        "claude-gw-tier99",  # tier-shaped but not a known tier
        "claude-gw-tier5a",
        "claude-gw-tier2c",
        "claude-gw-tier2-extra",
        "claude-opus-5-5",  # native ids are not picker ids
        "gpt-6.1-sol",
        "muse-ember-1.0",
        "fable",  # not in this repository's alias set
        "claude-gw-gpt-image-2.5",  # image-generation entries are not chat models
        "claude-gw-image",
        "claude-gw-gpt-6.1-sol[1m][1m]",  # one suffix only
        "claude-gw-gpt-6.1-sol[2m]",
        "claude-gw-",  # no model name
        "claude-gw--x",
        "claude-gw-x-",
        "claude-gw-.x",
        "claude-gw-Muse-Ember-1.0",  # picker ids are lowercase
        "claude-gw-has space",
        "claude-gw-a_b",  # the launcher turns "_" into "-"
        "gw-muse-ember-1.0",
        "",
    ],
)
def test_unknown_or_native_agent_models_fail(model: str) -> None:
    assert not _model_allowed("src/superclaude/agents/example.md", model)


@pytest.mark.parametrize(
    "model",
    [
        "claude-gw-muse-ember-1.0",  # in no tier; served on 2026-11-30 (issue #915)
        "claude-gw-muse-spark-2.0",
        "claude-gw-some-future-model-9",
    ],
)
@pytest.mark.parametrize("suffix", ["", "[1m]"])
def test_agent_may_name_a_gateway_model_in_no_tier(model: str, suffix: str) -> None:
    """Owner decision of 2026-11-30: a model outside every tier is allowed in agent files."""
    assert model not in NAMED_IDS  # the point: it is not one of the tier models
    assert _model_allowed("src/superclaude/agents/example.md", model + suffix)


@pytest.mark.parametrize(
    "rel",
    [
        "src/superclaude/skills/example/SKILL.md",
        "src/superclaude/commands/example.md",
    ],
)
@pytest.mark.parametrize("model", ["claude-gw-muse-ember-1.0", "claude-gw-glm-5.4"])
def test_skill_command_still_reject_a_model_in_no_tier(rel: str, model: str) -> None:
    assert not _model_allowed(rel, model)
    assert not _model_allowed(rel, model + "[1m]")


@pytest.mark.parametrize(
    "rel,pin", sorted((ISSUE_WORKER_PINS | OWNER_MODEL_PINS).items())
)
def test_pinned_agents_do_not_gain_the_new_allowance(rel: str, pin: str) -> None:
    assert not _model_allowed(rel, "claude-gw-muse-ember-1.0")
    assert _model_allowed(rel, pin)


@pytest.mark.parametrize(
    "rel",
    [
        "src/superclaude/skills/example/SKILL.md",
        "src/superclaude/commands/example.md",
    ],
)
@pytest.mark.parametrize("model", sorted(TIER_IDS | NAMED_IDS))
def test_skill_command_frontmatter_stays_alias_only(rel: str, model: str) -> None:
    assert not _model_allowed(rel, model)
    assert not _model_allowed(rel, model + "[1m]")
    assert all(_model_allowed(rel, alias) for alias in ALIASES)


@pytest.mark.parametrize(
    "rel,pin", sorted((ISSUE_WORKER_PINS | OWNER_MODEL_PINS).items())
)
def test_exact_pins_precede_generic_allowance(rel: str, pin: str) -> None:
    assert _model_allowed(rel, pin)
    for value in ALIASES | TIER_IDS | NAMED_IDS | {pin + "[1m]"}:
        assert _model_allowed(rel, value) == (value == pin)


@pytest.mark.parametrize(
    "rel,allowed",
    [
        ("agents/example.md", True),
        ("cli/review/data/tiers.json", True),
        ("cli/eval/slots/example.yaml", True),  # conditional reserve, not a real folder
        ("skills/sc-issue-protocol/refs/tiers.md", True),
        ("skills/ccsession-tag/models.py", True),
        ("agents-extra/example.md", False),
        ("agents.md", False),
        ("cli/review/database/tiers.json", False),
        ("cli/review/data.json", False),
        ("cli/eval/slots-extra/example.yaml", False),
        ("cli/eval/slots.yaml", False),
        ("skills/sc-issue-protocol-extra/tiers.md", False),
        ("skills/ccsession-tag-extra/models.py", False),
        ("commands/example.md", False),
        ("hooks/example.py", False),
    ],
)
@pytest.mark.parametrize("model", ["claude-gw-tier2", "claude-gw-gpt-6.1-sol"])
def test_gateway_text_location_boundaries(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, rel: str, allowed: bool, model: str
) -> None:
    """Exercise the scanner too, so fixtures cannot pass through an unused helper."""
    monkeypatch.setitem(globals(), "ROOT", tmp_path)
    monkeypatch.setitem(globals(), "SRC", tmp_path / "src/superclaude")
    target = SRC / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(model, encoding="utf-8")
    assert _gateway_text_allowed(_rel(target)) == allowed
    if Path(rel).parts[0] not in TIER_TEXT_DIRS:
        return  # These prefix fixtures test the helper, outside the scanner's roots.
    if allowed:
        test_tier_ids_appear_only_in_allowed_paths()
    else:
        with pytest.raises(AssertionError):
            test_tier_ids_appear_only_in_allowed_paths()


def test_named_id_authority_uses_curated_tiers_and_launcher_spelling() -> None:
    assert {
        "claude-gw-gpt-6.1-sol",
        "claude-gw-gpt-6.1-terra",
        "claude-gw-gpt-6-luna",
        "claude-gw-muse-wonder-1.0",
        "claude-gw-muse-wonder-full-1.0",
        "claude-gw-muse-ember-1.1",  # in Tier 4 since issue 523
    } <= NAMED_IDS
    # NAMED_IDS is the curated tier models only. A model outside every tier is not
    # in it, yet an agent file may name it (test_agent_may_name_a_gateway_model_in_no_tier).
    assert "claude-gw-muse-ember-1.0" not in NAMED_IDS
    assert not any("image" in model for model in NAMED_IDS)
    assert all(_gateway_id_allowed(model) for model in NAMED_IDS | TIER_IDS)
    assert _MODEL_HELPERS["assign_aliases"](["a_b", "a-b", "a_b"]) == {
        "a_b": "claude-gw-a-b",
        "a-b": "claude-gw-a-b-2",
    }


# --- stand-in names (issue 1716) --------------------------------------------

STAND_INS = ["claude-gw-current-claude-haiku", "claude-gw-t3model02"]


@pytest.mark.parametrize("suffix", ["", "[1m]"])
@pytest.mark.parametrize(
    "model",
    # claude-gw-current-gpt-astra: a family that only the picker lists.
    [*STAND_INS, "claude-gw-current-gpt-astra"],
)
def test_agent_may_name_a_stand_in(model: str, suffix: str) -> None:
    assert _model_allowed("src/superclaude/agents/example.md", model + suffix)


@pytest.mark.parametrize("suffix", ["", "[1m]"])
@pytest.mark.parametrize(
    "model",
    [
        "claude-gw-current-gpt-image",  # image models are not chat models
        "claude-gw-current-nosuch",
        "claude-gw-t9model77",  # no tier lists this slot
        "claude-gw-t4model2",
        "claude-gw-t4model02-claude-haiku",
        "claude-gw-claude-haiku-5-5",
        "claude-gw-anthropic-claude-haiku",
    ],
)
def test_agent_may_not_name_a_broken_stand_in(model: str, suffix: str) -> None:
    assert not _model_allowed("src/superclaude/agents/example.md", model + suffix)


@pytest.mark.parametrize(
    "rel",
    [
        "src/superclaude/skills/example/SKILL.md",
        "src/superclaude/commands/example.md",
        *sorted(ISSUE_WORKER_PINS | OWNER_MODEL_PINS),
    ],
)
@pytest.mark.parametrize("model", STAND_INS)
def test_only_ordinary_agents_may_name_a_stand_in(rel: str, model: str) -> None:
    assert not _model_allowed(rel, model)
    assert not _model_allowed(rel, model + "[1m]")


def test_a_family_name_takes_the_effort_limits_of_its_family(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    name = "claude-gw-current-grok"
    assert _effort_allowed(name, "medium") and _effort_allowed(name, None)
    # A made-up entry, keyed like the real one.
    monkeypatch.setitem(REFUSED_EFFORTS, "claude-gw-grok-4.7", {"medium"})
    assert not _effort_allowed(name, "medium")
    assert not _effort_allowed(name + "[1m]", None)
    assert _effort_allowed(name, "low")
    assert _effort_allowed("claude-gw-t3model02", None)


def test_agents_on_a_stand_in_have_no_version_in_their_name() -> None:
    bad = []
    for path in sorted((SRC / "agents").glob("*.md")):
        model = _frontmatter_model(path)
        name = _frontmatter_value(path, "name")
        if model is not None and not _agent_name_allowed(model, path.stem, name):
            bad.append(f"{_rel(path)}: {model} on an agent named with a digit")
    assert bad == []


@pytest.mark.parametrize(
    ("model", "stem", "name", "allowed"),
    [
        ("claude-gw-current-claude-haiku", "scout", "scout", True),
        ("claude-gw-current-claude-haiku", "scout-55", "scout", False),
        ("claude-gw-t3model02[1m]", "judge", "judge-t3", False),
        ("claude-gw-t3model02", "judge", None, True),
        # Other models keep their names, digits and all.
        ("claude-gw-gpt-6.1-sol", "judge-t2", "judge-t2", True),
    ],
)
def test_stand_in_agent_name_rule(
    model: str, stem: str, name: str | None, allowed: bool
) -> None:
    assert _agent_name_allowed(model, stem, name) is allowed
