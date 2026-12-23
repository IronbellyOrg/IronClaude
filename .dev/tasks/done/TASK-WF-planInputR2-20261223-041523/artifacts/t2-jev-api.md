# TypeSafe System One field names, checked 2026-12-23

Source: https://docs.typesafe.ai/api-reference/systemone.md and https://docs.typesafe.ai/go/primitives.md (read with WebFetch).

- Request: `model`, `state`, `questions` (a mapping of question id to `{type: "noul", instructions, criteria}`).
- Reply: `model`, `answers.<id>.noul` (probability of yes), `usage.input_tokens`, `usage.output_tokens`.
- Local guide with the same request form: docs/docs-product/ops/jev-litellm-gateway-operational-guide.md:122-126.
