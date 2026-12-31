<!-- sc:model-pair v1 side=coder candidate=gateway-model:example-opus-2 -->
<!-- sc:model-pair v1 side=coder candidate=gateway-model:example-sonnet-2 -->
## Acceptance criteria (model pair)

- Parent and goal: https://github.com/IronbellyOrg/IronClaude/issues/1455 ; one linked, tested model change in IronClaude and Coder for human review.
- Scope: apply only the placements and settings recorded below for example-opus-2, example-sonnet-2 in this Coder repository; no detection, scoring, probing or other model change.
- Inputs: the public record below, and the private full record that holds the tier order and request settings.
- Dependencies: this repository's tested model updater, and the matching IronClaude issue.
- Evidence: example-opus-2 answered as example-opus-2 at 2027-01-05T00:00:00Z; example-sonnet-2 answered as example-sonnet-2 at 2027-01-05T00:00:00Z; requested and served ids match; scores and prices are in the record below.
- Decision: replace example-opus-1 with example-opus-2 at tier1a index 0 (slot window preserve); settings from inherit_predecessor, effort high; replace example-sonnet-1 with example-sonnet-2 at tier1a index 1 (slot window preserve); settings from inherit_predecessor, effort high.
- Sibling issue: https://github.com/IronbellyOrg/example-ic/issues/11
- Order: the IronClaude change comes first; this Coder change ships only with the matching IronClaude release.
- Run: use the `/sc:model-update` skill to perform this update with `/sc:model-update --issue 11` from an IronClaude checkout. This issue and the sibling issue are one coordinated update, not two tasks: one run makes both changes and opens both pull requests; do not run it once per issue.
- Worked example: IronClaude pull request 1654 and Coder pull request 758.
- Done when: the change applies exactly this record, this repository's tests pass, the evidence is reported, and the two linked, tested pull requests are open for human review, IronClaude first; nothing merges automatically.
- Before any edit, read the parent issue and the saved private record (`superclaude issue-pipeline model-pair-show gateway-model:example-opus-2` and `superclaude issue-pipeline model-pair-show gateway-model:example-sonnet-2` on the filing machine, else Coder's stored decision); stop as blocked when the parent issue, or both record sources, are unavailable.

```json
{
  "parent": "https://github.com/IronbellyOrg/IronClaude/issues/1455",
  "results": [
    {
      "action": "replace",
      "availability": {
        "at": "2027-01-05T00:00:00Z",
        "matches_candidate": true,
        "outcome": "answered",
        "requested_id": "example-opus-2",
        "served_id": "example-opus-2"
      },
      "candidate_id": "gateway-model:example-opus-2",
      "evidence": {
        "context_window_tokens": 1000000,
        "edition": "v5.1",
        "effort": "max",
        "predecessor_context_window_tokens": null,
        "predecessor_price_per_million": null,
        "predecessor_scores": null,
        "price_increase": true,
        "price_per_million": {
          "input": 5.0,
          "output": 25.0
        },
        "read": "2027-01-05",
        "scores": {
          "hle_diamond": "n/a",
          "intelligence_index": 65
        },
        "source": "https://artificialanalysis.ai/models/example"
      },
      "placements": [
        {
          "index": 0,
          "slot_window": "preserve",
          "tier": "tier1a",
          "tier_window": 850000
        }
      ],
      "predecessor": "example-opus-1",
      "settings": {
        "effort": "high",
        "source": "inherit_predecessor",
        "tier_window": null
      },
      "upstream_id": "example-opus-2"
    },
    {
      "action": "replace",
      "availability": {
        "at": "2027-01-05T00:00:00Z",
        "matches_candidate": true,
        "outcome": "answered",
        "requested_id": "example-sonnet-2",
        "served_id": "example-sonnet-2"
      },
      "candidate_id": "gateway-model:example-sonnet-2",
      "evidence": {
        "context_window_tokens": 1000000,
        "edition": "v5.1",
        "effort": "max",
        "predecessor_context_window_tokens": null,
        "predecessor_price_per_million": null,
        "predecessor_scores": null,
        "price_increase": true,
        "price_per_million": {
          "input": 5.0,
          "output": 25.0
        },
        "read": "2027-01-05",
        "scores": {
          "hle_diamond": "n/a",
          "intelligence_index": 65
        },
        "source": "https://artificialanalysis.ai/models/example"
      },
      "placements": [
        {
          "index": 1,
          "slot_window": "preserve",
          "tier": "tier1a",
          "tier_window": 850000
        }
      ],
      "predecessor": "example-sonnet-1",
      "settings": {
        "effort": "high",
        "source": "inherit_predecessor",
        "tier_window": null
      },
      "upstream_id": "example-sonnet-2"
    }
  ],
  "schema": "model-decisions/1"
}
```
<!-- /sc:model-pair -->
