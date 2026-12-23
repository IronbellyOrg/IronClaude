# Golden resolution compared with Track B (Task 3)

Written 2026-12-23. Source of the expected models: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.7 and the Track B golden file `.dev/issues/917/tracks/track-b/panels/golden-resolution.json` (generated 2026-12-17 at `fb5cf075a`).

## Tier file

| | Track B golden (2026-12-17) | Regenerated golden (2026-12-23) |
|---|---|---|
| `tiers_version` | 1.4.0 | 1.4.0 |
| `tiers_sha256` (first 12) | `4d82a99ccb04` | `a73b347c9311` |

`src/superclaude/cli/review/data/review-tiers.default.json` changed after the Track B golden: commit `2e6168b6e` (2026-12-20, "use Muse Ember 1.1 in review panel seat 5c") touched it; its version number stayed 1.4.0. The change is in the legacy review seat `tier5c`, which no Decide panel uses, so no model of a Decide panel moved. Pull request 1654 (open, another person; Claude Opus and Sonnet 5.5 become 5.6) is not merged: the tier file read here still names 5.5. When it merges, the golden test turns red in that pull request by design and the golden file is regenerated (`uv run python -I tests/review/test_decide_panels.py --write`); Task 4 names its seat files from the resolved model ids of the day.

## Models, slot by slot

All seven panels resolve under the three run ids (`run-a`, `run-b`, `run-c`) and the four flag combinations to one list each, with `skipped_slots` empty and `environment` `gateway`.

| Panel | Models today (slot order) | Section 18.7 / Track B golden | Difference |
|---|---|---|---|
| `decide-quick-t3` | glm-5.4 | glm-5.4 | none |
| `decide-quick-t4` | gpt-6-luna | gpt-6-luna | none |
| `decide-quick-duo` | glm-5.4, qwen4-max | glm-5.4, qwen4-max | none |
| `decide-quick-trio` | glm-5.4, qwen4-max, gpt-6-luna | glm-5.4, qwen4-max, gpt-6-luna | none |
| `decide-standard` | judge glm-5.4, verify qwen4-max, advchg gpt-6-luna, advmin muse-ember-1.1, advauth grok-4.7 | same | none |
| `decide-deep` | judge claude-sonnet-5-5, verify gpt-6.1-sol, advchg muse-wonder-full-1.0, advmin gpt-6.1-terra, advauth muse-wonder-1.0 | same | none |
| `decide-deep-opus` | judge claude-opus-5-5, verify claude-sonnet-5-5, advchg gpt-6.1-sol, advmin gpt-6.1-terra, advauth muse-wonder-1.0 | same | none |

Differences of model version only: none. Other differences: none, so the task does not stop. The only difference is the tier-file hash, recorded above. The template hashes (`template_sha256`) equal the Track B golden's for all seven files.
