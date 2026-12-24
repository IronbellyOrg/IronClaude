"""Coder tier env change (2026-10): pools, window lines, vendor diversity.

The Coder workspace env now carries context windows next to each tier model
(``T2Model01_WINDOW``) and per tier (``T2_WINDOW``). Every reader builds exact
slot names, so these must never be taken as models; the pools themselves
change to the new tier contents.
"""

from __future__ import annotations

import pytest

from superclaude.cli.reflect._diversity import (
    _vendor_from_model_id,
    compute_vendor_diversity,
)
from superclaude.cli.reflect.fallback import evaluate_quorum
from superclaude.cli.reflect.runner import count_model_aliases
from superclaude.cli.swarm.commands import (
    ModelPoolTooSmallError,
    _resolve_run_transport_factory,
)
from superclaude.cli.swarm.config import SwarmConfig
from superclaude.cli.swarm.models import WorkerResult
from superclaude.cli.swarm.transports.openai_compat import (
    TransportEnvError,
    read_env_for_pool,
)

CODER_ENV = {
    "T2ProxyUrl": "https://gateway.invalid/cli/v1",
    "T2ProxyKey": "test-key",
    "T1ProxyUrl": "https://gateway.invalid/cli/v1",
    "T1ProxyKey": "test-key",
    "T1_WINDOW": "850000",
    "T1Model01": "claude-opus-5-5",
    "T1Model01_WINDOW": "1000000",
    "T1Model02": "gpt-6.1-sol",
    "T1Model02_WINDOW": "850000",
    "T1Model03": "claude-sonnet-5-5",
    "T1Model03_WINDOW": "1000000",
    "T2_WINDOW": "500000",
    "T2Model01": "muse-spark-1.3",
    "T2Model01_WINDOW": "950000",
    "T2Model02": "grok-4.7",
    "T2Model02_WINDOW": "500000",
    "T2Model03": "Qwen3.8-max",
    "T2Model03_WINDOW": "1000000",
    "T2Model04": "glm-5.3",
    "T2Model04_WINDOW": "1000000",
    "CCSESSION_DEFAULT_TIER": "tier2",
}
T2_POOL = ("muse-spark-1.3", "grok-4.7", "Qwen3.8-max", "glm-5.3")
T1_POOL = ("claude-opus-5-5", "gpt-6.1-sol", "claude-sonnet-5-5")


@pytest.mark.unit
def test_swarm_pools_ignore_window_lines() -> None:
    config = SwarmConfig.from_env(env=CODER_ENV)
    assert config.t2_models == T2_POOL
    assert config.t1_models == T1_POOL


@pytest.mark.unit
def test_transport_pools_ignore_window_lines() -> None:
    t2 = read_env_for_pool(
        model_prefix="T2Model0",
        max_slots=9,
        proxy_url_env="T2ProxyUrl",
        proxy_key_env="T2ProxyKey",
        env=CODER_ENV,
    )
    t1 = read_env_for_pool(
        model_prefix="T1Model0",
        max_slots=9,
        proxy_url_env="T1ProxyUrl",
        proxy_key_env="T1ProxyKey",
        env=CODER_ENV,
    )
    # the fourth slot holds GLM, which the transport pool never takes
    assert t2.models == T2_POOL[:3]
    # reflect's fallback ladder (T1Model01 -> T1Model02): Opus 5.5, then GPT 6.1 Sol.
    assert t1.models[:2] == ("claude-opus-5-5", "gpt-6.1-sol")


@pytest.mark.unit
@pytest.mark.parametrize(
    ("model_id", "vendor"),
    [
        ("muse-spark-1.3", "meta"),
        ("grok-4.7", "xai"),
        ("Qwen3.8-max", "qwen"),
        ("glm-5.3", "zhipu"),
        ("glm-5-turbo", "zhipu"),
        ("kimi-k3", "moonshot"),
        ("claude-opus-5-5", "anthropic"),
        ("gpt-6.1-sol", "openai"),
    ],
)
def test_tier_models_map_to_their_vendor(model_id: str, vendor: str) -> None:
    assert _vendor_from_model_id(model_id) == vendor


@pytest.mark.unit
def test_new_tier_mix_is_multi_vendor_and_glm_versions_are_one_vendor() -> None:
    def ok(model_id: str) -> WorkerResult:
        return WorkerResult(model_id=model_id, status="success")

    workers = [ok(m) for m in T2_POOL + T1_POOL[:2]]
    assert compute_vendor_diversity(workers) == "multi"
    # The reflect quorum gate itself (SPEC 12.7) passes on the new mix
    # without the single-vendor allowance.
    quorum = evaluate_quorum(workers, allow_single_vendor=False)
    assert quorum.satisfies_tier2
    assert quorum.model_class_diversity == "full"
    assert quorum.vendor_diversity == "multi"
    assert compute_vendor_diversity([ok("glm-5.3"), ok("glm-5-turbo")]) == "single"


@pytest.mark.unit
def test_alias_count_survives_removal_of_the_anthropic_default_vars() -> None:
    """Coder #270 removes ANTHROPIC_DEFAULT_*; Claude Code's own aliases remain."""
    assert count_model_aliases({}) == 3
    assert count_model_aliases(CODER_ENV) == 3
    today = {
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": "muse-spark-1.3[1m]",
        "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
        "ANTHROPIC_DEFAULT_SONNET_MODEL": "gpt-6-sol",
    }
    assert count_model_aliases(today) == 3
    same = dict.fromkeys(today, "claude-opus-5-5")
    assert count_model_aliases(same) == 1


@pytest.mark.unit
def test_alias_count_with_tier_ids_in_the_anthropic_slots_is_three() -> None:
    """Records current behaviour (issue #384); see "Known consequences" of
    docs/reference/model-aliases.md."""
    tier_ids = {
        "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-gw-tier1a",
        "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-gw-tier1b",
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-gw-tier2",
    }
    assert count_model_aliases(tier_ids) == 3


@pytest.mark.unit
def test_reflect_fallback_ladder_binds_opus_then_gpt() -> None:
    """The reflect T1 fallback ladder (SPEC 12.7) resolves to the new T1 models."""
    from superclaude.cli.reflect.ensemble import resolve_t1_fallback_factory
    from superclaude.cli.reflect.models import ReflectConfig

    ladder = ReflectConfig.__dataclass_fields__["tier2_fallback_ladder"].default
    assert ladder == ("T1Model01", "T1Model02")
    factory = resolve_t1_fallback_factory("openai_compat", ladder=ladder, env=CODER_ENV)
    assert [factory(slot).model for slot in ladder] == [
        "claude-opus-5-5",
        "gpt-6.1-sol",
    ]


_PROXY = {"T2ProxyUrl": "http://127.0.0.1:9", "T2ProxyKey": "placeholder"}


@pytest.mark.unit
def test_a_glm_slot_is_left_out_of_the_transport_pool() -> None:
    env = {
        **_PROXY,
        "T2Model01": "grok-4.7",
        "T2Model02": "GLM-5.3",
        "T2Model03": "Qwen3.8-max",
        "T2Model04": "muse-spark-1.3",
    }
    transport = _resolve_run_transport_factory(
        "openai_compat", env=env, workers_requested=3
    )
    assert transport is not None
    pool = read_env_for_pool(
        model_prefix="T2Model0",
        max_slots=9,
        proxy_url_env="T2ProxyUrl",
        proxy_key_env="T2ProxyKey",
        env=env,
    )
    assert pool.models == ("grok-4.7", "Qwen3.8-max", "muse-spark-1.3")
    with pytest.raises(ModelPoolTooSmallError, match="GLM slots are not counted"):
        _resolve_run_transport_factory("openai_compat", env=env, workers_requested=4)


@pytest.mark.unit
def test_a_pool_of_glm_slots_only_is_refused() -> None:
    env = {**_PROXY, "T2Model01": "glm-5.3", "T2Model02": "glm-5.4"}
    with pytest.raises(TransportEnvError, match="GLM slots are not used"):
        read_env_for_pool(
            model_prefix="T2Model0",
            max_slots=9,
            proxy_url_env="T2ProxyUrl",
            proxy_key_env="T2ProxyKey",
            env=env,
        )
