observation-kind: trace

# Producers

The observed fact is a missing check in protocol prose (no emitted token, enum value, status word or exit code), so there is no categorical value to search for and no producer rows. `producer-count: n/a`. The audit line records `discriminator-required: no`: the claim is a source-level absence, read directly at `SKILL.md:338-339` and `merge_guard.py:515-516,578-579`, and confirmed by running the throwaway driver test in `repro/test_repro_unchecked_state.py`.

The push call sites that the fix must cover are listed in `tier1-observation.md`, section "Push call sites"; they are the places a check must be added, not competing explanations of one observed value.

## Mechanism rows

(none)
