d7a2678fe0d9a162d420bd1c5bd863aabac91c52
Review one task for spec compliance.

Task brief: 
## Task 6: One placeholder constant, the `pool_models` keyword, and real names handed to the reader

Depends on: Task 5

Source: section D3, design decision items 6 and 7; part A.2 second and third D3 rows; sub-issue item 4.

- In `src/superclaude/cli/swarm/config.py`, beside the T2 constants (lines 52 to 64), add one constant for the placeholder prefix with the value `lens-default-model-` and add it to `__all__`. In `src/superclaude/cli/swarm/commands.py` replace the two literals in code (lines 890 and 1838) with it. The written model names do not change. The comment at line 1814 and the help text of the scaffold command at line 4298 also hold the text; they are prose, cannot use the constant and stay as they are.
- In `src/superclaude/cli/swarm/transports/openai_compat.py`, add two small functions, so that Task 7 uses the same rules. The first returns the real names of a model list: each name is stripped first, an empty name is dropped, and then a name that starts with the placeholder prefix is dropped (strip before the prefix test, so a name with a leading space before the prefix is still a placeholder). The second applies the skip filter of line 219 to a list of names (a name that holds `glm` in any letter case is left out).
- In the same file, give `read_env_for_pool` (line 184) a new optional keyword `pool_models` with default `None`. When it is `None` the numbered slots are read as today. When it is given, those names form the pool in the given order and the slots are not read; each name is stripped, an empty name is dropped and the skip function above applies. The proxy address and key are read as before. When the given list leaves no usable name, the `TransportEnvError` names `workers.models` in place of the slot range.
- In `_resolve_run_transport_factory` (`src/superclaude/cli/swarm/commands.py` line 643), `openai_compat` branch: take the real names of `models` with the first function. If there is at least one, pass them as `pool_models`; otherwise pass nothing, so the environment slots are used as today. The pool-size check against `workers_requested` (the `ModelPoolTooSmallError` raise) stays and now counts the pool that was chosen. The `stub` branch is unchanged. Reword the passage of the function's documentation text (lines 683 to 687) that says model names are ignored for `openai_compat`. Also reword lines 669 to 677 of that text and the documentation text of `ModelPoolTooSmallError` (lines 620 to 628), which say the pool always comes from the `T2Model0N` slots (F7).
- Resume path, call at line 2860: when the record is old (`manifest_obj.accepted_base_url_env is None`) and the transport kind in use for this resume is `openai_compat` (`resolved_transport_kind`, lines 2761 to 2765, which is the record's kind unless `--transport` overrides it), pass no model names, so an old record keeps the environment pool and a resumed slot keeps its model (design decision item 9, sub-issue item 6). A record with the new fields passes `rehydrated_spec.workers.models` as today.
- Stated and intended: a record with the new fields that was written with the `stub` transport keeps its worker count as given (Task 7 does not reduce it for `stub`). When it is resumed with `--transport openai_compat`, the builder takes the real names of the record; if fewer usable names than workers remain, the resume is refused with the existing pool-size error. The refusal comes before the old completion marker is removed (lines 2866 to 2872 against 2892 to 2897), so nothing is lost. The record's names were never checked for the proxy, so a refusal is the right answer; Task 8 puts it in the pull request notes.

Write the tests first. No request is sent: the builder is called directly and the model bound to each slot is read from the built transport, as `test_factory_forwards_temperature_to_transport` (`tests/swarm/test_model_pool_guard.py` line 82) does. Environment slots hold at least two other model names in every builder test.

- In `tests/swarm/test_openai_compat.py`: `read_env_for_pool(..., pool_models=["b-model", " a-model ", ""])` returns the models `b-model`, `a-model` in that order with slot variables set to other names; with `pool_models=["glm-x"]` it raises `TransportEnvError` whose text names `workers.models`. As its own test (passes today; the log says so): without the keyword the result equals today's.
- In `tests/swarm/test_model_pool_guard.py`: the builder with `models=["real-b", "real-a"]` binds slot 0 to `real-b` and slot 1 to `real-a`; with `["lens-default-model-0", "real-a", "GLM-5"]` the pool is `real-a` only and neither the placeholder nor the skipped name is bound; with `models=["real-a"]` and `workers_requested=2` it raises `ModelPoolTooSmallError`; with `[" lens-default-model-0", "real-a"]` the pool is `real-a` only. As their own tests (pass today; the log says so): with only placeholder names the builder binds the environment's models, and with `["lens-default-model-0", " "]` it also binds the environment's models.
- In `tests/swarm/test_resume_context.py`: a resume of an old `openai_compat` record with the builder patched records no real model names in `models`; a resume of an old `stub` record with `--transport openai_compat` and the builder patched also records no real model names (F4: in both old-record tests the record names real models, one worker's files are removed before the resume, and the test asserts that the builder was called); a record with the new fields written with the `stub` transport and three workers whose names are `["real-a", "GLM-5", "real-b"]`, with one worker's files removed, is resumed with `--transport openai_compat`, the proxy variables set and three environment slots holding other model names (so that today the resume builds its transports) and the send step (`superclaude.cli.swarm.dispatch.dispatch_wave1`) patched by a recording stand-in (F2): the command exits with a code other than 0, prints the pool-size error, and `manifest.json` and the remaining worker files are unchanged. `test_partial_resume_preserves_provider_request_and_policy` (line 485) still gets the job's own names for a record written by the new code (its assertion at line 576 is unchanged).

Acceptance criteria:
- [T6.AC1] `./artifacts/t6-fail.log` holds the run of the new tests before the code change: the `pool_models` tests fail because the keyword does not exist, the builder tests with real names fail because the environment's models are bound in place of the named ones, the two old-record resume tests fail because the record's names are passed, and the third resume test fails because today nothing refuses the resume (F2); the three tests marked above pass, and the log says so.
- [T6.AC2] `./artifacts/t6-pass.log` holds the run of `uv run pytest tests/swarm/test_openai_compat.py tests/swarm/test_model_pool_guard.py tests/swarm/test_coder_tier_env_2026_10.py tests/swarm/test_resume_context.py tests/swarm/test_e2e_user_guide.py tests/cli/reflect/test_ensemble_unit.py tests/cli/reflect/test_fallback_slot_factory.py` after the change, with no failure and only the skips the test files declare (F1).
- [T6.AC3] No code under `src/superclaude/cli/swarm/` builds a placeholder name from a literal: a search for `lens-default-model-` there shows the constant in `config.py`, the comment at `commands.py` line 1814 and the help text at line 4298 (line numbers before this work), and nothing else.
- [T6.AC4] The documentation text of `_resolve_run_transport_factory` no longer says that model names are ignored for `openai_compat`.
- [T6.AC5] The other callers of `read_env_for_pool` are not edited and behave as before: `read_env` (`src/superclaude/cli/swarm/transports/openai_compat.py` line 240) and `_lazy_openai_factory` (`src/superclaude/cli/reflect/ensemble.py`, call at line 267).
- [T6.AC6] Any existing test that fails only because it expected the environment's models for a job that names real models is changed and listed in `./artifacts/pr-notes.md` with that reason (rule R4); the plan's reading found none, so the list may be empty and then says so.
- [T6.AC7] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:643

Global constraints: 
## Constraints

- Scope is deliverable D3 of the source only (findings C-0389, C-0463, C-0465). No change for any other deliverable and no new command option.
- Order (the source's "Needs first" and "Parallel" lines): deliverables 01 and 02 are already in the tree (the job record field `accepted_delimiters` at `src/superclaude/cli/swarm/models.py` line 1460, and the moved background branch in `src/superclaude/cli/swarm/commands.py`), so nothing waits on them. This work may run beside deliverable 06 only, because it shares `commands.py` and `preflight.py` with the other deliverables.
- Size: the tasks below add up to about 6 hours, under the source's 8 hour limit, so the plan is not split before the variable names and model list part (Tasks 5 to 7).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch or builder function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. Every case marked "passes today" is written as its own test, so that it does not hide inside a test that fails. The failing output and the passing output are saved under `./artifacts/`.
- Move first (rule R8 of the source): Task 1 is a pure move, followed by one run of `uv run pytest tests/swarm` whose output is saved, before any later task changes behaviour.
- Apart from that one run, run only the test files a task names while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` and `make lint` are the executor's gate before the single commit (rule R3 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`), so that no live test sends a request (F1).
- Old job records (rule R5 of the source): every new field of the job record is optional with default `None`, and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. In this plan an old record is one that holds `accepted_workers` and lacks the seven new fields; a record without `accepted_workers` is already refused on a partial resume (`test_partial_provider_resume_refuses_unrecoverable_inputs`, `tests/swarm/test_resume_context.py` line 606) and that stays.
- The job record holds names of environment variables, never their values. No secret value may reach `manifest.json` or `return-contract.yaml`. Because a job file can now name the variables, Task 5 also makes the transport save a network error by its class name only, so that an error text cannot carry a variable's value into a saved file (finding F5 of the plan review, in the source's regeneration section). This change and the name-shape refusal of Task 5 (finding F3) are the two code changes in this plan that the sub-issue text does not name.
- The reflect command is unchanged: `src/superclaude/cli/reflect/ensemble.py` is not edited, and its calls (`_resolve_run_transport_factory` at line 177 without model names in production, `read_env_for_pool` at line 267 without `pool_models`) behave as before.
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4 of the source). `test_reviewers_does_not_inflate_spec_file_pool` (`tests/swarm/test_e2e_user_guide.py` line 569) must keep passing unchanged.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source).
- Under `docs/swarm` only the two lines Task 8 names are corrected (rule R6 of the source).
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: d7a2678fe0d9a162d420bd1c5bd863aabac91c52
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 014a7a25e..90b7bba03 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -45,6 +45,7 @@ from typing import TYPE_CHECKING, Any, Callable, Mapping, Optional
 
 import click
 
+from superclaude.cli.swarm.config import LENS_PLACEHOLDER_MODEL_PREFIX
 from superclaude.cli.swarm.lenses import LENS_NAMES, LENSES
 from superclaude.cli.swarm.lenses._validate import (
     LensValidationFailure,
@@ -619,13 +620,14 @@ def _resolve_run_transport(
 class ModelPoolTooSmallError(RuntimeError):
     """Raised when the openai_compat model pool is smaller than the worker count.
 
-    The per-slot factory binds worker slot ``i`` to env model ``pool[i % len]``.
-    INV-005 guards ``workers.count`` against ``spec.workers.models`` (lens
-    placeholders), NOT the actual ``T2Model0N`` env pool the factory uses, so a
-    job can pass preflight yet have fewer real models than workers. Without this
-    guard those extra slots would silently wrap and *reuse* a model (D2). We
-    fail loudly instead so the operator either adds ``T2Model0N`` slots or
-    reduces ``workers.count``.
+    The per-slot factory binds worker slot ``i`` to model ``pool[i % len]``.
+    The pool is the job's real model names when ``workers.models`` holds at
+    least one, otherwise the ``T2Model0N`` env slots (a ``--lens`` run names
+    only placeholders). The first checks do not see the env slots, and for a
+    job written for the ``stub`` transport they reduce the worker count only to
+    the number of listed names, not to the usable ones, so a job can pass them
+    yet have fewer usable models than workers. Without this guard those extra
+    slots would silently wrap and *reuse* a model (D2). We fail loudly instead.
     """
 
     def __init__(self, pool_size: int, workers_requested: int) -> None:
@@ -666,13 +668,13 @@ def _resolve_run_transport_factory(
       adds no value here; the single-model behaviour is preserved verbatim.
     * ``openai_compat`` -- reads the T2 proxy env contract (AC-017) **once**
       via :func:`read_env` (raising :class:`TransportEnvError` here, at
-      build time, so the caller surfaces env-missing before dispatch). Slot
-      ``i`` is bound to env model ``T2Model0N`` at index ``i % len(pool)``.
+      build time, so the caller surfaces env-missing before dispatch). The
+      pool is the real names in ``models`` when there is at least one,
+      otherwise the ``T2Model0N`` env slots; slot ``i`` is bound to the pool
+      entry at index ``i % len(pool)``.
       When ``workers_requested`` is supplied, the builder raises
-      :class:`ModelPoolTooSmallError` if the env pool is smaller than the
-      worker count (D2 guard) -- this is the env-pool check INV-005 does NOT
-      perform (it validates against ``spec.workers.models`` placeholders, not
-      the live ``T2Model0N`` pool), so without it extra slots would silently
+      :class:`ModelPoolTooSmallError` if that pool is smaller than the
+      worker count (D2 guard), so extra slots never silently
       wrap and reuse a model. With a sufficient pool each slot gets a
       *distinct* model. One :class:`OpenAICompatTransport` is built per unique
       model and cached, so repeated slots on the same model reuse the client.
@@ -681,22 +683,21 @@ def _resolve_run_transport_factory(
         transport_kind: resolved ``transport.kind`` (one of
             :data:`_TRANSPORT_KINDS`).
         models: model identifiers. For ``stub`` the first non-empty entry
-            becomes the stub ``model_id``. **Ignored for ``openai_compat``**
-            -- the wire models come from the env contract (``T2Model0N``),
-            never from ``spec.workers.models`` (which carries placeholders on
-            the ``--lens`` path).
+            becomes the stub ``model_id``. For ``openai_compat`` the real
+            names (stripped, not empty, not a ``--lens`` placeholder) form the
+            pool in the given order, GLM names left out; when there is no real
+            name the pool comes from the env contract (``T2Model0N``).
         env: optional environment mapping forwarded to :func:`read_env`
             (defaults to ``os.environ``). Exposed for deterministic tests.
         workers_requested: the number of worker slots that will be dispatched.
             When provided (the run/resume paths always do), ``openai_compat``
-            raises :class:`ModelPoolTooSmallError` if the env pool has fewer
+            raises :class:`ModelPoolTooSmallError` if the chosen pool has fewer
             models than this, preventing silent model reuse via wraparound (D2).
             ``None`` skips the check (e.g. direct unit construction).
         model_prefix / max_slots / proxy_url_env / proxy_key_env: optional
             ``openai_compat`` pool parameters (F3). When any is None they
-            default to the T2 constants, reproducing the exact current primary
-            behaviour; they exist purely for parameterization / backward-compat
-            (and are exercised directly by unit tests that pass the T1 names).
+            default to the T2 constants. The run and resume paths pass the
+            job's own proxy variable names; unit tests also pass the T1 names.
             NOTE: this builder serves the SWARM RUN path. The reflect T1 fallback
             resolver (``reflect.ensemble.resolve_t1_fallback_factory``) does NOT
             route through this builder -- it calls :func:`read_env_for_pool` +
@@ -713,9 +714,10 @@ def _resolve_run_transport_factory(
         A callable ``(slot_index: int) -> Transport``.
 
     Raises:
-        TransportEnvError: ``openai_compat`` selected but the T2 env contract
-            is incomplete (raised eagerly, before any slot is dispatched).
-        ModelPoolTooSmallError: ``openai_compat`` env pool smaller than
+        TransportEnvError: ``openai_compat`` selected but the proxy env
+            contract is incomplete (raised eagerly, before any slot is
+            dispatched).
+        ModelPoolTooSmallError: ``openai_compat`` pool smaller than
             ``workers_requested`` (raised eagerly, before any slot is dispatched).
         ValueError: ``transport_kind`` is not a recognised kind.
     """
@@ -733,6 +735,7 @@ def _resolve_run_transport_factory(
         from superclaude.cli.swarm.transports.openai_compat import (
             OpenAICompatTransport,
             read_env_for_pool,
+            real_model_names,
         )
 
         # Default to the T2 pool contract (unchanged primary behaviour). The T1
@@ -751,13 +754,15 @@ def _resolve_run_transport_factory(
                 proxy_key_env if proxy_key_env is not None else T2_PROXY_KEY_ENV
             ),
             env=env,
+            # Real names in the job form the pool; none means the env slots.
+            pool_models=real_model_names(models or []) or None,
         )  # eager: raises TransportEnvError if incomplete
         pool = [m for m in config.models if m]
         if not pool:  # defensive -- read_env raises before reaching here
             raise ValueError("swarm run: openai_compat model pool is empty")
-        # D2 guard: fail loudly when the real env pool is smaller than the
+        # D2 guard: fail loudly when the chosen pool is smaller than the
         # worker count instead of silently wrapping (pool[i % len]) and reusing
-        # models. INV-005 only checks spec placeholders, not this env pool.
+        # models.
         if workers_requested is not None and len(pool) < workers_requested:
             raise ModelPoolTooSmallError(len(pool), workers_requested)
         cache: dict[str, Any] = {}
@@ -887,7 +892,9 @@ def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
             # spec file. The openai_compat transport reads the
             # ``T2Model0N`` env contract at Wave 0 (T03.05 / T03.21)
             # so these placeholder strings never reach the wire.
-            "models": [f"lens-default-model-{i}" for i in range(workers_count)],
+            "models": [
+                f"{LENS_PLACEHOLDER_MODEL_PREFIX}{i}" for i in range(workers_count)
+            ],
             "timeout_sec": 180,
             "temperature": 0.2,
             "retry": {
@@ -1835,7 +1842,7 @@ def run_cmd(
         workers_override["count"] = reviewers
         if mode == "lens":
             workers_override["models"] = [
-                f"lens-default-model-{i}" for i in range(reviewers)
+                f"{LENS_PLACEHOLDER_MODEL_PREFIX}{i}" for i in range(reviewers)
             ]
 
     # B-2 -- --target-line-cap overrides target truncation line_cap (legacy
@@ -1970,8 +1977,9 @@ def run_cmd(
     # ``transport=None`` here is the historical no-op (dispatch returns an
     # empty list, so ``swarm run`` recorded the transport kind but never
     # fanned out a single worker). The resolver builds a deterministic
-    # ``StubTransport`` for ``stub`` and an ``OpenAICompatTransport`` bound
-    # to the T2 env contract for ``openai_compat``.
+    # ``StubTransport`` for ``stub`` and, for ``openai_compat``, transports
+    # bound to the proxy variables the job names and to the job's real model
+    # names (the ``T2Model0N`` env slots when the job names none).
     from superclaude.cli.swarm.transports.openai_compat import TransportEnvError
 
     resolved_transport_kind = preflight_result.manifest.preflight.transport_kind
@@ -1992,7 +2000,7 @@ def run_cmd(
     )
     try:
         # Per-slot factory enables heterogeneous multi-model fan-out: each
-        # worker slot binds to a distinct ``T2Model0N`` model (openai_compat).
+        # worker slot binds to a distinct model of the pool (openai_compat).
         # ``read_env`` runs eagerly inside the factory builder, so an
         # incomplete env contract still surfaces here (before dispatch).
         run_transport_factory = _resolve_run_transport_factory(
@@ -2853,7 +2861,8 @@ def _run_resume_branch(
         # redispatch (previously ``transport=None``, the no-op that made
         # resume re-dispatch zero workers). The transport kind comes from
         # the manifest (or the ``--transport`` override resolved above);
-        # ``stub`` needs no env, ``openai_compat`` reads the T2 contract.
+        # ``stub`` needs no env, ``openai_compat`` reads the proxy variables
+        # the record names (the default names for an old record).
         from superclaude.cli.swarm.transports.openai_compat import (
             TransportEnvError as _TransportEnvError,
         )
@@ -2861,10 +2870,17 @@ def _run_resume_branch(
         try:
             # Guard against the ORIGINAL worker count (not len(remaining_indices)):
             # resume maps each remaining slot back to its original index, so the
-            # env pool must cover pool[original_index] for every remaining slot.
+            # pool must cover pool[original_index] for every remaining slot.
             resume_transport_factory = _resolve_run_transport_factory(
                 resolved_transport_kind,
-                models=list(rehydrated_spec.workers.models),
+                # An old record (no saved proxy names) resumed on the proxy
+                # keeps the env pool, so a resumed slot keeps its model.
+                models=(
+                    None
+                    if manifest_obj.accepted_base_url_env is None
+                    and resolved_transport_kind == "openai_compat"
+                    else list(rehydrated_spec.workers.models)
+                ),
                 workers_requested=workers_requested,
                 temperature=getattr(rehydrated_spec.workers, "temperature", None),
                 # An old record resumes with the default names (resume_mode).
diff --git a/src/superclaude/cli/swarm/config.py b/src/superclaude/cli/swarm/config.py
index f52a3999c..05f1427f0 100644
--- a/src/superclaude/cli/swarm/config.py
+++ b/src/superclaude/cli/swarm/config.py
@@ -36,6 +36,7 @@ __all__ = [
     "T2_PROXY_KEY_ENV",
     "T2_MODEL_ENV_PREFIX",
     "T2_MODEL_MAX_SLOTS",
+    "LENS_PLACEHOLDER_MODEL_PREFIX",
     "T1_MODEL_ENV_PREFIX",
     "T1_MODEL_MAX_SLOTS",
 ]
@@ -63,6 +64,10 @@ T2_MODEL_ENV_PREFIX = "T2Model0"
 # realistic deployments hit this ceiling.
 T2_MODEL_MAX_SLOTS = 9
 
+# Prefix of the stand-in model names a ``--lens`` run writes into
+# ``workers.models``. A name that starts with it is not a real model name.
+LENS_PLACEHOLDER_MODEL_PREFIX = "lens-default-model-"
+
 # T1 fallback model pool (§7.1): the reflect Tier-2 fallback ladder tops up a
 # short primary quorum with reviewers from a dedicated T1 pool
 # (``T1Model01`` .. ``T1Model0N``). Parallel to the T2 constants above; the
diff --git a/src/superclaude/cli/swarm/transports/openai_compat.py b/src/superclaude/cli/swarm/transports/openai_compat.py
index 83bd0ba10..693b5ac8f 100644
--- a/src/superclaude/cli/swarm/transports/openai_compat.py
+++ b/src/superclaude/cli/swarm/transports/openai_compat.py
@@ -92,11 +92,12 @@ import os
 import re
 import time
 from dataclasses import dataclass
-from typing import Any, Mapping, Optional
+from typing import Any, Iterable, Mapping, Optional, Sequence
 
 import httpx
 
 from superclaude.cli.swarm.config import (
+    LENS_PLACEHOLDER_MODEL_PREFIX,
     T2_MODEL_ENV_PREFIX,
     T2_MODEL_MAX_SLOTS,
     T2_PROXY_KEY_ENV,
@@ -110,6 +111,8 @@ __all__ = [
     "TransportEnvError",
     "read_env",
     "read_env_for_pool",
+    "real_model_names",
+    "without_skipped_models",
 ]
 
 
@@ -181,6 +184,25 @@ class TransportConfig:
     models: tuple[str, ...]
 
 
+def real_model_names(models: Iterable[str]) -> list[str]:
+    """Return the real names of a job's model list, in the given order.
+
+    Each name is stripped first; an empty name and a ``--lens`` placeholder
+    name (one that starts with ``LENS_PLACEHOLDER_MODEL_PREFIX``) are dropped.
+    """
+    stripped = [(name or "").strip() for name in models]
+    return [
+        name
+        for name in stripped
+        if name and not name.startswith(LENS_PLACEHOLDER_MODEL_PREFIX)
+    ]
+
+
+def without_skipped_models(models: Iterable[str]) -> list[str]:
+    """Drop every name that holds ``glm`` in any letter case (never handed out)."""
+    return [name for name in models if "glm" not in name.lower()]
+
+
 def read_env_for_pool(
     *,
     model_prefix: str,
@@ -188,6 +210,7 @@ def read_env_for_pool(
     proxy_url_env: str,
     proxy_key_env: str,
     env: Optional[Mapping[str, str]] = None,
+    pool_models: Optional[Sequence[str]] = None,
 ) -> TransportConfig:
     """Read an OpenAI-compatible proxy env contract for a named model pool.
 
@@ -202,22 +225,33 @@ def read_env_for_pool(
         proxy_url_env: env-var NAME carrying the base URL.
         proxy_key_env: env-var NAME carrying the API key.
         env: optional mapping (defaults to ``os.environ``).
+        pool_models: optional model names. When given, they form the pool in
+            the given order (stripped, empty names dropped) and the numbered
+            slots are not read. ``None`` reads the slots.
 
-    A slot holding a GLM model is skipped, so this reader never hands out GLM.
+    A slot or a given name holding a GLM model is skipped, so this reader
+    never hands out GLM.
 
     Raises:
         TransportEnvError: when the url/key is unset/empty, or when no
-            ``f"{model_prefix}{index}"`` slot holds a non-empty, non-GLM value.
+            ``f"{model_prefix}{index}"`` slot holds a non-empty, non-GLM value
+            (with ``pool_models``: when no given name is usable; the error then
+            names ``workers.models``).
     """
     env_map: Mapping[str, str] = env if env is not None else os.environ
     base_url = (env_map.get(proxy_url_env) or "").strip()
     api_key = (env_map.get(proxy_key_env) or "").strip()
 
-    models: list[str] = []
-    for index in range(1, max_slots + 1):
-        value = (env_map.get(f"{model_prefix}{index}") or "").strip()
-        if value and "glm" not in value.lower():
-            models.append(value)
+    if pool_models is None:
+        candidates = [
+            (env_map.get(f"{model_prefix}{index}") or "").strip()
+            for index in range(1, max_slots + 1)
+        ]
+        models_source = f"{model_prefix}1..{max_slots}"
+    else:
+        candidates = [(name or "").strip() for name in pool_models]
+        models_source = "workers.models"
+    models = without_skipped_models(name for name in candidates if name)
 
     missing: list[str] = []
     if not base_url:
@@ -225,7 +259,7 @@ def read_env_for_pool(
     if not api_key:
         missing.append(proxy_key_env)
     if not models:
-        missing.append(f"{model_prefix}1..{max_slots}")
+        missing.append(models_source)
 
     if missing:
         raise TransportEnvError(tuple(missing))
diff --git a/tests/swarm/test_model_pool_guard.py b/tests/swarm/test_model_pool_guard.py
index 76f367c90..94461fe3b 100644
--- a/tests/swarm/test_model_pool_guard.py
+++ b/tests/swarm/test_model_pool_guard.py
@@ -149,3 +149,164 @@ def test_run_cmd_pool_too_small_exits_invalid(tmp_path: Path, monkeypatch):
     assert result.exit_code == EXIT_INVALID, result.output
     assert "cannot construct 'openai_compat' transport" in result.output
     assert "model pool has 1 model(s) but the job requests 3 worker(s)" in result.output
+
+
+# ---------------------------------------------------------------------------
+# Issue 1812 -- real model names in the job form the pool. No request is sent:
+# the model bound to each slot is read from the built transport. The
+# environment slots hold two other names (``_ENV_2``) in every test.
+# ---------------------------------------------------------------------------
+
+
+def _bound_models(models, *, slots, workers_requested=None):
+    factory = _resolve_run_transport_factory(
+        "openai_compat",
+        env=_ENV_2,
+        models=models,
+        workers_requested=workers_requested,
+    )
+    return [factory(index)._model for index in range(slots)]
+
+
+def test_factory_binds_the_job_model_names_in_order():
+    bound = _bound_models(["real-b", "real-a"], slots=2, workers_requested=2)
+    assert bound == ["real-b", "real-a"]
+
+
+def test_factory_drops_placeholder_and_skipped_names():
+    """The pool is ``real-a`` only, so every slot wraps onto it."""
+    bound = _bound_models(["lens-default-model-0", "real-a", "GLM-5"], slots=3)
+    assert bound == ["real-a", "real-a", "real-a"]
+
+
+def test_factory_refuses_fewer_job_names_than_workers():
+    with pytest.raises(ModelPoolTooSmallError) as excinfo:
+        _bound_models(["real-a"], slots=0, workers_requested=2)
+    assert (excinfo.value.pool_size, excinfo.value.workers_requested) == (1, 2)
+
+
+def test_factory_strips_a_name_before_the_placeholder_test():
+    bound = _bound_models([" lens-default-model-0", "real-a"], slots=2)
+    assert bound == ["real-a", "real-a"]
+
+
+def test_factory_with_only_placeholder_names_binds_the_environment_models():
+    """Passes before and after the change: every --lens run is of this kind."""
+    bound = _bound_models(["lens-default-model-0", "lens-default-model-1"], slots=2)
+    assert bound == ["model-a", "model-b"]
+
+
+def test_factory_with_placeholder_and_blank_names_binds_the_environment_models():
+    """Passes before and after the change."""
+    bound = _bound_models(["lens-default-model-0", " "], slots=2)
+    assert bound == ["model-a", "model-b"]
+
+
+# ---------------------------------------------------------------------------
+# Issue 1812 -- the first checks count only the usable names of an
+# ``openai_compat`` job (real names without the skipped ones).
+# ---------------------------------------------------------------------------
+
+_MIXED_NAMES = ["real-a", "lens-default-model-1", "GLM-5", "real-b"]
+_ONLY_SKIPPED_NAMES = ["GLM-5", "glm-6"]
+
+
+def _proxy_job(tmp_path: Path, models: list) -> dict:
+    """A three-worker ``openai_compat`` job with the given model names."""
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+
+    target = tmp_path / "target.py"
+    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "usable-names"
+    spec["target"]["path"] = str(target)
+    spec["output"]["dir"] = str(tmp_path / "out")
+    spec["transport"]["kind"] = "openai_compat"
+    spec["workers"]["count"] = 3
+    spec["workers"]["models"] = list(models)
+    return spec
+
+
+def test_first_checks_reduce_the_workers_to_the_usable_names(tmp_path, caplog):
+    from superclaude.cli.swarm.preflight import run_preflight
+
+    out = tmp_path / "out"
+    with caplog.at_level("WARNING"):
+        result = run_preflight(_proxy_job(tmp_path, _MIXED_NAMES), output_dir=out)
+    assert result.manifest.preflight.workers_requested == 2
+    assert any("clamping workers.count to 2" in r.getMessage() for r in caplog.records)
+    assert (out / "manifest.json").is_file()
+
+
+def test_first_checks_refuse_a_list_with_no_usable_name(tmp_path):
+    from superclaude.cli.swarm.preflight import PreflightError, run_preflight
+
+    out = tmp_path / "out"
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(_proxy_job(tmp_path, _ONLY_SKIPPED_NAMES), output_dir=out)
+    assert "inv007.env_missing" in [f.rule for f in excinfo.value.failures]
+    assert not (out / "manifest.json").exists()
+
+
+def test_first_checks_keep_the_count_of_a_placeholder_list(tmp_path, caplog):
+    """Passes before and after the change: the environment supplies the models."""
+    from superclaude.cli.swarm.preflight import run_preflight
+
+    names = [f"lens-default-model-{i}" for i in range(3)]
+    with caplog.at_level("WARNING"):
+        result = run_preflight(_proxy_job(tmp_path, names), output_dir=tmp_path / "out")
+    assert result.manifest.preflight.workers_requested == 3
+    assert not [r for r in caplog.records if "clamping" in r.getMessage()]
+
+
+def _run_proxy_job(tmp_path, monkeypatch, models):
+    """Run the job through the command; the send step is a recording stand-in."""
+    import json
+
+    from superclaude.cli.swarm.models import WorkerResult
+
+    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example/cli/v1")
+    monkeypatch.setenv("T2ProxyKey", "sk-test")
+    sent: list[int] = []
+
+    def dispatch(preflight_result, *args, **kwargs):
+        count = preflight_result.manifest.preflight.workers_requested
+        sent.append(count)
+        workers = []
+        for index in range(count):
+            worker = WorkerResult(index=index, model_id="real", status="success")
+            worker.body = "## Verdict\nRecorded review.\n"
+            workers.append(worker)
+        return workers
+
+    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", dispatch)
+    path = tmp_path / "spec.json"
+    # The job file says ``stub``: the option alone selects the proxy path.
+    spec = _proxy_job(tmp_path, models)
+    spec["transport"]["kind"] = "stub"
+    path.write_text(json.dumps(spec))
+    result = CliRunner().invoke(
+        swarm_group,
+        [
+            "run",
+            str(path),
+            "--output",
+            str(tmp_path / "out"),
+            "--transport",
+            "openai_compat",
+        ],
+    )
+    return result, sent
+
+
+def test_run_cmd_runs_the_reduced_number_of_workers(tmp_path, monkeypatch):
+    result, sent = _run_proxy_job(tmp_path, monkeypatch, _MIXED_NAMES)
+    assert result.exit_code == 0, result.output
+    assert sent == [2]
+
+
+def test_run_cmd_refuses_a_list_with_no_usable_name(tmp_path, monkeypatch):
+    result, sent = _run_proxy_job(tmp_path, monkeypatch, _ONLY_SKIPPED_NAMES)
+    assert result.exit_code == 1, result.output
+    assert sent == []
+    assert not (tmp_path / "out" / "manifest.json").exists()
diff --git a/tests/swarm/test_openai_compat.py b/tests/swarm/test_openai_compat.py
index bc9ef1d45..55d9850e5 100644
--- a/tests/swarm/test_openai_compat.py
+++ b/tests/swarm/test_openai_compat.py
@@ -846,3 +846,39 @@ def test_run_refuses_a_proxy_variable_name_that_is_not_a_name(tmp_path, field) -
     assert "sk-marker-value" not in result.output
     assert f"transport.{field}" in result.output
     assert not (output / "manifest.json").exists()
+
+
+# ---------------------------------------------------------------------------
+# Issue 1812 -- model names given by the job form the pool (``pool_models``).
+# The environment slots hold other names in every test.
+# ---------------------------------------------------------------------------
+
+
+def _read_pool(**kwargs) -> TransportConfig:
+    return read_env_for_pool(
+        model_prefix="T2Model0",
+        max_slots=9,
+        proxy_url_env="MyUrl",
+        proxy_key_env="MyKey",
+        env=_MY_ENV,
+        **kwargs,
+    )
+
+
+def test_read_env_for_pool_uses_the_given_model_names_in_order() -> None:
+    config = _read_pool(pool_models=["b-model", " a-model ", ""])
+    assert config.models == ("b-model", "a-model")
+    assert config.base_url == "https://my.example.test/v1"
+    assert config.api_key == "my-key-value"
+
+
+def test_read_env_for_pool_names_the_job_list_when_no_name_is_usable() -> None:
+    with pytest.raises(TransportEnvError) as excinfo:
+        _read_pool(pool_models=["glm-x"])
+    assert excinfo.value.missing == ("workers.models",)
+    assert "workers.models" in str(excinfo.value)
+
+
+def test_read_env_for_pool_without_the_keyword_reads_the_slots() -> None:
+    """Passes before and after the change."""
+    assert _read_pool().models == ("m-one", "m-two", "m-three")
diff --git a/tests/swarm/test_resume_context.py b/tests/swarm/test_resume_context.py
index 451b814fe..c9479974b 100644
--- a/tests/swarm/test_resume_context.py
+++ b/tests/swarm/test_resume_context.py
@@ -1578,3 +1578,109 @@ def test_no_key_value_reaches_the_record_or_the_result(tmp_path, monkeypatch):
     _resume_settings_job(output)
     for name in ("manifest.json", "return-contract.yaml"):
         assert marker not in (output / name).read_text()
+
+
+def _named_models_job(tmp_path: Path, *, kind: str, models: list, done=(0,)) -> Path:
+    """Run the first checks on a job that names real models; mark slots done."""
+    spec = _settings_spec(tmp_path)
+    spec["transport"]["kind"] = kind
+    spec["workers"].update(count=len(models), models=list(models))
+    output = tmp_path / "out"
+    preflight_mod.run_preflight(spec, output_dir=output)
+    for index in done:
+        stem = output / f"bare-review-{index:02d}-{models[index]}"
+        stem.with_suffix(".final.md").write_text("Completed review.\n")
+        stem.with_suffix(".meta.json").write_text(
+            json.dumps({"status": "success", "bytes": 18})
+        )
+    return output
+
+
+@pytest.mark.parametrize(
+    "kind, extra_args",
+    [("openai_compat", ()), ("stub", ("--transport", "openai_compat"))],
+    ids=["proxy-record", "practice-record-resumed-on-the-proxy"],
+)
+def test_resume_of_an_old_record_keeps_the_environment_model_pool(
+    tmp_path, monkeypatch, kind, extra_args
+):
+    """An old record passes no model names, so a resumed slot keeps its model."""
+    from superclaude.cli.swarm import commands as commands_mod
+    from superclaude.cli.swarm.models import WorkerResult
+
+    output = _named_models_job(
+        tmp_path, kind=kind, models=["real-a", "real-b", "real-c"]
+    )
+    _drop_saved_settings(output)
+    calls = []
+
+    class FakeTransport:
+        def __init__(self, index):
+            self.index = index
+
+        def send(self, prompt, timeout_sec):
+            worker = WorkerResult(index=self.index, model_id="m", status="success")
+            worker.body = "## Verdict\nCaptured resumed review.\n"
+            return worker
+
+    def builder(transport_kind, **kwargs):
+        calls.append(dict(kwargs, kind=transport_kind))
+        return FakeTransport
+
+    monkeypatch.setattr(commands_mod, "_resolve_run_transport_factory", builder)
+    result = CliRunner().invoke(
+        run_cmd, ["--resume", "saved-settings", "--output", str(output), *extra_args]
+    )
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    assert result.exit_code == 0, result.output
+    assert len(calls) == 1, "the resume must build its transports"
+    assert calls[0]["kind"] == "openai_compat"
+    assert not calls[0].get("models")
+
+
+def test_resume_on_the_proxy_refuses_a_practice_record_with_too_few_usable_names(
+    tmp_path, monkeypatch
+):
+    """Three workers, two usable names: refused before anything is removed."""
+    from superclaude.cli.swarm.models import WorkerResult
+
+    output = _named_models_job(
+        tmp_path, kind="stub", models=["real-a", "GLM-5", "real-b"], done=(0, 2)
+    )
+    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example.test/v1")
+    monkeypatch.setenv("T2ProxyKey", "test-key")
+    for index in range(1, 10):
+        if index <= 3:
+            monkeypatch.setenv(f"T2Model0{index}", f"env-model-{index}")
+        else:
+            monkeypatch.delenv(f"T2Model0{index}", raising=False)
+    sent = []
+
+    def recording_dispatch(*args, **kwargs):
+        sent.append(True)
+        worker = WorkerResult(index=0, model_id="env-model-2", status="success")
+        worker.body = "## Verdict\nCaptured resumed review.\n"
+        return [worker]
+
+    monkeypatch.setattr(
+        "superclaude.cli.swarm.dispatch.dispatch_wave1", recording_dispatch
+    )
+    before = {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}
+    result = CliRunner().invoke(
+        run_cmd,
+        [
+            "--resume",
+            "saved-settings",
+            "--output",
+            str(output),
+            "--transport",
+            "openai_compat",
+        ],
+    )
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    assert result.exit_code != 0, result.output
+    assert "model pool has 2 model(s) but the job requests 3 worker(s)" in result.output
+    assert sent == []
+    assert {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()} == before

Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:25:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
