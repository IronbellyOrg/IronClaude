"""T01.27 -- DM-016 ``Manifest`` field set + round-trip + INV-016 immutability.

Covers roadmap row R-026 / DM-016. The Manifest dataclass is the
**durable source-of-truth artifact** persisted to ``manifest.json`` at
Wave 0 preflight (FR-016). INV-001 guarantees M6 resume reads
``manifest.resolved_lens_entry`` verbatim rather than re-resolving the
lens; INV-016 reinforces this by requiring the manifest to round-trip
byte-identically so a manifest written once and read back is bit-identical.

This suite pins:

1. Every field listed in the roadmap DM-016 row is present on Manifest,
   in declaration order (field-count assertion: 4 top-level keys after
   the ``preflight.*`` block collapses into nested
   :class:`PreflightSummary`).
2. The nested :class:`PreflightSummary` carries exactly the three
   ``preflight.*`` sub-fields named on the DM-016 row.
3. ``resolved_lens_entry`` is typed as :class:`ResolvedLensEntry` so the
   INV-001 / INV-016 source-of-truth contract holds: the snapshot stored
   on the manifest is the same shape M6 resume rehydrates from.
4. JSON round-trip is lossless for the default-stub instance and a
   populated instance.
5. ``resolved_lens_entry`` is preserved verbatim through the round-trip
   (T01.27 acceptance: "resolved_lens_entry preserved verbatim") --
   constructing a manifest from a :class:`ResolvedLensEntry.from_lens`
   snapshot and round-tripping it yields the same snapshot bytes.
6. INV-016 immutability: ``to_json`` is byte-identical across two
   encodings of the same Manifest (T01.27 acceptance: "Bytes-identical
   round-trip").
7. A Manifest carrying a populated ResolvedLensEntry rehydrates the
   snapshot via ``from_dict`` recursion (the M6 resume path).

STRICT-tier task per §4.11 (INV-001 / INV-016 source-of-truth anchor).
"""

from __future__ import annotations

import dataclasses
import typing

import pytest

from superclaude.cli.swarm.models import (
    LensEntry,
    Manifest,
    PreflightSummary,
    ResolvedLensEntry,
    from_dict,
    from_json,
    to_dict,
    to_json,
)

# Roadmap DM-016 row (.dev/releases/Current/MultiModelSwarm/roadmap.md L103)
# names ``contract_version``, ``job_id``, ``resolved_lens_entry``, and three
# dotted ``preflight.*`` sub-fields. The three sub-fields collapse into a
# single nested :class:`PreflightSummary` dataclass (same pattern as
# ``RetryPolicy`` on WorkerSpec and ``ContractTarget`` on ResultContract).
#
# F-P2-2 adds a fifth top-level field, ``caller_metadata`` (DM-020), so a
# caller-supplied OQ-009 override (suspect / tier) provided at Wave 0 persists
# in ``manifest.json`` and survives executor restart / resume rather than
# living only in-memory on PreflightResult. The field is versioned by the
# manifest's ``contract_version`` and defaulted (backward-compatible). See
# ``src/superclaude/cli/swarm/models.py::Manifest`` and the F-P2-2 remediation.
EXPECTED_TOP_LEVEL_FIELDS: tuple[str, ...] = (
    "contract_version",
    "job_id",
    "resolved_lens_entry",
    "preflight",
    "caller_metadata",
    "caller",
    "target",
    "lens_source",
    "recommended_next_command_template",
    "recommended_next_command_substitutions",
    "retain_raw",
    "output_filename_template",
    "output_lens_name",
    "accepted_workers",
    "accepted_prompt",
    "accepted_recipe_args",
    "accepted_delimiters",
    "accepted_amalgamation_mode",
    "accepted_status_policy",
    "accepted_recipe",
    "accepted_schema_version",
    "accepted_salvage",
    "accepted_base_url_env",
    "accepted_api_key_env",
)


EXPECTED_PREFLIGHT_FIELDS: tuple[str, ...] = (
    "target_checksum",
    "workers_requested",
    "transport_kind",
)


# ---------------------------------------------------------------------------
# Field-completeness.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("lens_name", [None, "", "saved-review"])
@pytest.mark.parametrize("retain_raw", [True, False])
def test_manifest_round_trips_retention_and_naming(lens_name, retain_raw) -> None:
    manifest = Manifest(
        retain_raw=retain_raw,
        output_filename_template="{lens}-{index:02d}-saved-{model_slug}.md",
        output_lens_name=lens_name,
    )
    assert from_json(Manifest, to_json(manifest)) == manifest
    historical = from_dict(Manifest, {})
    assert historical.retain_raw is True
    assert historical.output_filename_template == "{lens}-{index:02d}-{model_slug}.md"
    assert historical.output_lens_name is None


def test_manifest_is_a_dataclass() -> None:
    assert dataclasses.is_dataclass(Manifest)


def test_preflight_summary_is_a_dataclass() -> None:
    assert dataclasses.is_dataclass(PreflightSummary)


def test_manifest_declares_every_dm016_field() -> None:
    """No field drift vs roadmap DM-016 row (post-nested-collapse)."""
    declared = tuple(f.name for f in dataclasses.fields(Manifest))
    assert declared == EXPECTED_TOP_LEVEL_FIELDS, (
        f"Manifest field set diverged from DM-016 row.\n"
        f"  declared: {declared}\n"
        f"  expected: {EXPECTED_TOP_LEVEL_FIELDS}"
    )


def test_preflight_summary_declares_every_dm016_subfield() -> None:
    """The three ``preflight.*`` sub-fields on the DM-016 row collapse into
    PreflightSummary; no drift in either direction."""
    declared = tuple(f.name for f in dataclasses.fields(PreflightSummary))
    assert declared == EXPECTED_PREFLIGHT_FIELDS, (
        f"PreflightSummary field set diverged from DM-016 row.\n"
        f"  declared: {declared}\n"
        f"  expected: {EXPECTED_PREFLIGHT_FIELDS}"
    )


def test_resolved_lens_entry_field_is_typed_resolvedlens() -> None:
    """The ``resolved_lens_entry`` field MUST be typed as
    :class:`ResolvedLensEntry` so the INV-001 / INV-016 source-of-truth
    contract holds: the snapshot the manifest carries is the same shape M6
    resume rehydrates from. Drifting to a raw dict / Any would break the
    snapshot guarantee."""
    hints = typing.get_type_hints(Manifest)
    assert hints["resolved_lens_entry"] is ResolvedLensEntry


def test_preflight_field_is_typed_preflight_summary() -> None:
    hints = typing.get_type_hints(Manifest)
    assert hints["preflight"] is PreflightSummary


@pytest.mark.parametrize(
    "field_name,expected_type",
    [
        ("contract_version", str),
        ("job_id", str),
    ],
)
def test_manifest_scalar_field_types(field_name: str, expected_type: type) -> None:
    hints = typing.get_type_hints(Manifest)
    assert hints[field_name] is expected_type, (
        f"Manifest.{field_name} should be typed as "
        f"{expected_type.__name__}, got {hints[field_name]!r}"
    )


@pytest.mark.parametrize(
    "field_name,expected_type",
    [
        ("target_checksum", str),
        ("workers_requested", int),
        ("transport_kind", str),
    ],
)
def test_preflight_scalar_field_types(field_name: str, expected_type: type) -> None:
    hints = typing.get_type_hints(PreflightSummary)
    assert hints[field_name] is expected_type, (
        f"PreflightSummary.{field_name} should be typed as "
        f"{expected_type.__name__}, got {hints[field_name]!r}"
    )


# ---------------------------------------------------------------------------
# Defaults.
# ---------------------------------------------------------------------------


def test_contract_version_default_mirrors_result_contract() -> None:
    """Manifest and its terminal ResultContract carry the same schema
    version so the schema layer (M2) can validate them under one rule."""
    assert Manifest().contract_version == "1.0"


def test_resolved_lens_entry_default_is_stub_instance() -> None:
    """The default exists so the aggregator's no-arg round-trip suite keeps
    passing; real instances come from ``ResolvedLensEntry.from_lens`` at
    preflight."""
    assert isinstance(Manifest().resolved_lens_entry, ResolvedLensEntry)


def test_preflight_default_is_stub_instance() -> None:
    assert isinstance(Manifest().preflight, PreflightSummary)


def test_preflight_summary_defaults_are_empty_sentinels() -> None:
    """PreflightSummary defaults are empty/zero sentinels stamped at Wave 0
    preflight emit (COMP-006)."""
    p = PreflightSummary()
    assert p.target_checksum == ""
    assert p.workers_requested == 0
    assert p.transport_kind == ""


# ---------------------------------------------------------------------------
# Round-trip contracts.
# ---------------------------------------------------------------------------


def test_default_instance_round_trips_via_dict() -> None:
    instance = Manifest()
    restored = from_dict(Manifest, to_dict(instance))
    assert restored == instance


def test_default_instance_round_trips_via_json() -> None:
    instance = Manifest()
    restored = from_json(Manifest, to_json(instance))
    assert restored == instance


def test_preflight_summary_round_trips_via_json() -> None:
    instance = PreflightSummary(
        target_checksum="deadbeefcafe",
        workers_requested=4,
        transport_kind="openai_compat",
    )
    restored = from_json(PreflightSummary, to_json(instance))
    assert restored == instance


def _populated_lens() -> LensEntry:
    """Same shape as the populated LensEntry used in the DM-011 suite so
    behaviour is consistent across the snapshot's tests."""
    return LensEntry(
        name="bare_review",
        description="Unscaffolded native-instinct review",
        system_prompt_fragment=(
            "You are reviewing the block between <<<TARGET>>> and <<<END TARGET>>>."
        ),
        user_template="Review the target block.\n\nTarget:\n{target}\n",
        output_template_path="templates/bare_review.md",
        recipe_name="bare_review",
        default_workers=3,
        default_target_line_cap=4000,
        suspect=True,
        tier="T2",
        recommended_next_command_template="/sc:foo {suspect_files}",
        acceptance_notes="entry passes validator",
        stability="stable",
    )


def _populated_manifest() -> Manifest:
    return Manifest(
        contract_version="1.0",
        job_id="00000000-0000-0000-0000-000000000000",
        resolved_lens_entry=ResolvedLensEntry.from_lens(_populated_lens()),
        preflight=PreflightSummary(
            target_checksum="deadbeefcafe",
            workers_requested=3,
            transport_kind="openai_compat",
        ),
    )


def test_populated_instance_round_trips_via_json() -> None:
    """Populating every field still round-trips losslessly through the
    nested-dataclass-recursing helpers."""
    instance = _populated_manifest()
    restored = from_json(Manifest, to_json(instance))
    assert restored == instance


def test_round_trip_diff_is_empty() -> None:
    """Acceptance criterion: round-trip diff is empty."""
    instance = _populated_manifest()
    payload_before = to_dict(instance)
    restored = from_dict(Manifest, payload_before)
    payload_after = to_dict(restored)
    assert payload_before == payload_after


def test_resolved_lens_entry_preserved_verbatim_through_round_trip() -> None:
    """T01.27 acceptance: ``resolved_lens_entry`` preserved verbatim. The
    snapshot bytes that go into the manifest are the same bytes M6 resume
    reads back -- the INV-001 anchor."""
    snapshot = ResolvedLensEntry.from_lens(_populated_lens())
    instance = Manifest(
        contract_version="1.0",
        job_id="job-1",
        resolved_lens_entry=snapshot,
        preflight=PreflightSummary(
            target_checksum="deadbeef",
            workers_requested=3,
            transport_kind="openai_compat",
        ),
    )
    restored = from_json(Manifest, to_json(instance))
    assert restored.resolved_lens_entry == snapshot
    # Verbatim strings (whitespace-sensitive fields) survive intact.
    assert (
        restored.resolved_lens_entry.system_prompt_fragment
        == snapshot.system_prompt_fragment
    )
    assert restored.resolved_lens_entry.user_template == snapshot.user_template


def test_resolved_lens_entry_rehydrated_as_dataclass_not_dict() -> None:
    """The M6 resume path reads ``manifest.resolved_lens_entry`` and treats
    it as a :class:`ResolvedLensEntry`. The round-trip helpers must rebuild
    the snapshot as a dataclass instance, not leave it as a raw dict."""
    instance = _populated_manifest()
    restored = from_json(Manifest, to_json(instance))
    assert isinstance(restored.resolved_lens_entry, ResolvedLensEntry)
    assert isinstance(restored.preflight, PreflightSummary)


# ---------------------------------------------------------------------------
# INV-016 byte-identical round-trip (T01.27 validation: "Bytes-identical
# round-trip").
# ---------------------------------------------------------------------------


def test_byte_identical_round_trip_for_default_instance() -> None:
    """INV-016: two encodings of the same default Manifest must be
    byte-identical (``to_json`` uses ``sort_keys=True``)."""
    instance = Manifest()
    encoded_once = to_json(instance)
    restored = from_json(Manifest, encoded_once)
    encoded_twice = to_json(restored)
    assert encoded_once == encoded_twice


def test_byte_identical_round_trip_for_populated_instance() -> None:
    """INV-016 source-of-truth contract: a populated manifest written once
    and read back must re-serialize bit-identical."""
    instance = _populated_manifest()
    encoded_once = to_json(instance)
    restored = from_json(Manifest, encoded_once)
    encoded_twice = to_json(restored)
    assert encoded_once == encoded_twice


def test_byte_identical_round_trip_across_multiple_cycles() -> None:
    """Round-trip stability across more than one cycle -- a manifest that
    flows through executor -> attach -> resume must remain byte-identical
    regardless of how many read/write cycles intervene."""
    instance = _populated_manifest()
    encoded = to_json(instance)
    for _ in range(5):
        restored = from_json(Manifest, encoded)
        re_encoded = to_json(restored)
        assert re_encoded == encoded
        encoded = re_encoded


# ---------------------------------------------------------------------------
# Snapshot independence (INV-001 reinforcement at the Manifest level).
# ---------------------------------------------------------------------------


def test_round_trip_decouples_manifest_from_originating_lens_entry() -> None:
    """INV-001 anchor at the Manifest level: once a Manifest carries a
    :class:`ResolvedLensEntry` snapshot, editing the originating LensEntry
    must not affect the manifest's snapshot. The round-trip path further
    decouples the rebuilt instance from any in-memory aliasing."""
    entry = _populated_lens()
    snapshot = ResolvedLensEntry.from_lens(entry)
    instance = Manifest(
        resolved_lens_entry=snapshot,
        preflight=PreflightSummary(transport_kind="openai_compat"),
    )
    encoded = to_json(instance)
    # Mutate the LensEntry post-encode.
    entry.system_prompt_fragment = "MUTATED"
    entry.recommended_next_command_template = "MUTATED"
    # Restored manifest still carries the snapshot's original values.
    restored = from_json(Manifest, encoded)
    assert restored.resolved_lens_entry.system_prompt_fragment != "MUTATED"
    assert restored.resolved_lens_entry.recommended_next_command_template != "MUTATED"


def test_manifest_round_trips_accepted_nonsecret_request_settings() -> None:
    from superclaude.cli.swarm.models import PromptSpec, RetryPolicy, WorkerSpec

    manifest = Manifest(
        accepted_workers=WorkerSpec(
            count=2,
            models=["captured-one", "captured-two"],
            timeout_sec=17,
            temperature=0.7,
            retry=RetryPolicy(on_5xx=False, on_timeout=True),
        ),
        accepted_prompt=PromptSpec(
            system="Accepted instruction.", user_template="{target_content}"
        ),
        accepted_recipe_args={"caller_label": "", "target_truncated": False},
    )
    restored = from_json(Manifest, to_json(manifest))
    assert restored == manifest
    assert isinstance(restored.accepted_workers, WorkerSpec)
    assert isinstance(restored.accepted_prompt, PromptSpec)
    historical = from_dict(Manifest, {})
    assert historical.accepted_workers is None
    assert historical.accepted_prompt is None
    assert historical.accepted_recipe_args is None
    assert restored.accepted_recipe_args == {
        "caller_label": "",
        "target_truncated": False,
    }
    # No transport/environment credentials or raw target body are added.
    assert set(to_dict(manifest)) - set(to_dict(historical)) == set()
    assert to_json(restored) == to_json(manifest)


def test_manifest_round_trips_accepted_delimiters() -> None:
    from superclaude.cli.swarm.models import Delimiters

    manifest = Manifest(accepted_delimiters=Delimiters(open="[[T]]", close="[[END T]]"))
    restored = from_json(Manifest, to_json(manifest))
    assert restored == manifest
    assert isinstance(restored.accepted_delimiters, Delimiters)
    assert restored.accepted_delimiters.close == "[[END T]]"


def test_manifest_without_accepted_delimiters_key_loads_none() -> None:
    import json

    payload = json.loads(to_json(Manifest()))
    payload.pop("accepted_delimiters", None)
    assert "accepted_recipe_args" in payload
    assert from_json(Manifest, json.dumps(payload)).accepted_delimiters is None


# The seven job settings saved for resume (sub-issue 1812).
_SAVED_SETTING_KEYS = (
    "accepted_amalgamation_mode",
    "accepted_status_policy",
    "accepted_recipe",
    "accepted_schema_version",
    "accepted_salvage",
    "accepted_base_url_env",
    "accepted_api_key_env",
)


def test_manifest_round_trips_saved_job_settings() -> None:
    from superclaude.cli.swarm.models import StatusPolicy

    manifest = Manifest(
        accepted_amalgamation_mode="normalize",
        accepted_status_policy=StatusPolicy(
            floor=3, success_first=False, partial_threshold=3
        ),
        accepted_recipe="passthrough",
        accepted_schema_version="2.0",
        accepted_salvage=False,
        accepted_base_url_env="MyUrl",
        accepted_api_key_env="MyKey",
    )
    restored = from_json(Manifest, to_json(manifest))
    assert restored == manifest
    assert isinstance(restored.accepted_status_policy, StatusPolicy)
    assert restored.accepted_salvage is False
    assert restored.accepted_base_url_env == "MyUrl"


def test_manifest_without_saved_job_settings_loads_none() -> None:
    import json

    payload = json.loads(to_json(Manifest()))
    for key in _SAVED_SETTING_KEYS:
        payload.pop(key, None)
    assert "accepted_delimiters" in payload
    restored = from_json(Manifest, json.dumps(payload))
    assert [getattr(restored, key) for key in _SAVED_SETTING_KEYS] == [None] * 7


def _preflight_record(tmp_path, change) -> dict:
    import json

    from superclaude.cli.swarm.commands import _build_spec_from_lens
    from superclaude.cli.swarm.preflight import run_preflight

    target = tmp_path / "target.py"
    target.write_text("# target with sufficient non-whitespace content\n" * 5)
    spec = _build_spec_from_lens("bare-review")
    spec["target"]["path"] = str(target)
    change(spec)
    result = run_preflight(spec, output_dir=tmp_path / "out")
    assert result.manifest_path is not None
    return json.loads((tmp_path / "out" / "manifest.json").read_text())


def test_preflight_writes_the_job_settings_into_the_record(tmp_path) -> None:
    def change(spec: dict) -> None:
        spec["amalgamation_mode"] = "normalize"
        spec["status_policy"] = dict(floor=3, success_first=False, partial_threshold=3)
        spec["normalization"]["recipe"] = "passthrough"
        spec["normalization"]["schema_version"] = "2.0"
        spec["normalization"]["on_parse_error"]["salvage"] = False
        spec["transport"]["base_url_env"] = "MyUrl"
        spec["transport"]["api_key_env"] = "MyKey"

    record = _preflight_record(tmp_path, change)
    assert record["contract_version"] == "1.0"
    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
        "normalize",
        dict(floor=3, success_first=False, partial_threshold=3),
        "passthrough",
        "2.0",
        False,
        "MyUrl",
        "MyKey",
    ]


def test_preflight_record_of_a_default_job_holds_the_default_settings(tmp_path) -> None:
    from superclaude.cli.swarm.commands import _build_spec_from_lens

    record = _preflight_record(tmp_path, lambda spec: None)
    assert [record[key] for key in _SAVED_SETTING_KEYS] == [
        "normalize+merge",
        dict(floor=2, success_first=True, partial_threshold=2),
        _build_spec_from_lens("bare-review")["normalization"]["recipe"],
        "1.0",
        True,
        "T2ProxyUrl",
        "T2ProxyKey",
    ]
