Split from https://github.com/IronbellyOrg/IronClaude/issues/1455

Coder side of one paired model update: replace example-opus-1 with example-opus-2; replace example-sonnet-1 with example-sonnet-2.

Merge order: IronClaude first, then Coder with the matching IronClaude release. A person reviews both changes; nothing merges automatically.

Use the `/sc:model-update` skill to perform this update: run `/sc:model-update --issue 11` from an IronClaude checkout. This issue and IronClaude issue https://github.com/IronbellyOrg/example-ic/issues/11 are one coordinated update, not two tasks: one run makes both changes and opens both pull requests.
<!-- Drafting note: keep the paragraph above word for word. -->

Name these exact model ids in the title: example-opus-2, example-sonnet-2.

<!-- sc:model-pair v1 side=coder candidate=gateway-model:example-opus-2 -->
<!-- sc:model-pair v1 side=coder candidate=gateway-model:example-sonnet-2 -->
