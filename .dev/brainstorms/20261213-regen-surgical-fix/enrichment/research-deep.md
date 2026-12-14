# Research (deep): review-and-repair loops for generated documents

Date: 2026-12-13. Run by `/sc:research --depth deep --strategy planning` inside `/sc:brainstorm`. Saved here instead of `claudedocs/` (the command's default) so no untracked `claudedocs/` folder appears in the repository; the brainstorm protocol names this path. Tools: Tavily search (4 searches round 1, 1 search round 2) and Tavily extract (2 pages). The query held no project names. Quality tier: primary.

## Executive summary

Outside evidence supports the owner's design on three points and warns on a fourth. (1) Targeted edits beat wholesale regeneration for preserving what was already right. (2) Repeating a self-review loop has diminishing returns and a real regression risk, so a hard cap and a single final check are standard. (3) Separating blocking from non-blocking findings is standard review practice, and a non-blocking list is usually recorded, not looped on. (4) Warning: a model-only reviewer without an external signal cannot be trusted to confirm that a repair helped, so the final review must be a fresh read with a fixed rubric, and the Medium pass must be at most once.

## Findings

| # | Finding | Source | Confidence | Bearing on issue 1319 |
|---|---|---|---|---|
| F1 | Full regeneration from evaluation feedback "often introduces new errors and causes previously satisfied constraints to be violated"; regeneration omits well-formed earlier elements. A targeted correction phase that modifies only parts of the existing response "minimizes regression in previously correct content". | arXiv 2507.05598, section 4.5 (Self-Review Framework, extracted) | Medium-high (one paper, instruction-following tasks, not plans) | Supports: after a first regeneration, never regenerate again; repair surgically. |
| F2 | In the same paper, quality rose over the first iterations and saturated after about three feedback loops; more loops added time, not quality. | arXiv 2507.05598, section 6.1 | Medium | Supports a small fixed cap; the existing cap is 2 fix cycles / 3 reviews. |
| F3 | Self-correction without an external signal degrades results: after two rounds GPT-3.5 on GSM8K fell 75.9 to 74.7, on CommonSenseQA 75.8 to 41.8; correct answers were changed to wrong ones more often than the reverse. Gains appear only with an oracle or external check. | Huang et al., ICLR 2024 (arXiv 2310.01798; extracted via search) | High (peer reviewed, reproduced by later surveys) | Warns: every extra repair pass can regress. Keep the Medium pass once; make the final review fresh and read-only; keep the blocker re-review. |
| F4 | A 2026 analysis argues reflection is "conditioned re-generation" rather than error-driven revision without external information. | arXiv 2607.28908 (search snippet only, not extracted) | Low-medium (snippet only) | Context only; not relied on. |
| F5 | Edit format matters: search-and-replace blocks anchored on exact text are the most reliable for edits to existing files; whole-file rewrites fit short or new files and can silently drop or "tidy" unrelated text. | projectcozy.me, dreaming.press, aipatternbook.com, agentpatterns.ai (blog and pattern sites, search snippets) | Medium (secondary sources, consistent) | Supports the reviser's existing rule: Edit tool only, exact unique string, one finding per call. No change needed. |
| F6 | A published severity-gated iteration policy (metaswarm issue 54): iterate with a FRESH review while a critical or major finding was fixed in the round; stop when only minor or nit remain; record minor items as follow-ups; escalate when a blocker survives the fix attempts; keep a hard safety cap (example: 5 rounds). | github.com/dsifry/metaswarm/issues/54 (extracted) | Medium (one project's proposal, not a standard) | Closest prior art. Differs from the owner's design in one place: it files minors as follow-ups, the owner wants them repaired once in a separate pass. The fresh-review and hard-cap parts match. |
| F7 | Review practice labels comments blocking or non-blocking (nit); approving with only nits is normal and nits "should never hold up a merge on their own"; too many nits bury critical issues. | aicodereview.cc, augmentcode.com guides (search snippets) | Medium | Supports keeping Medium out of the blocker path and out of the cap: the owner's separate pass does exactly this. |

## What the evidence does not settle (stays an open design call)

- No source studies a regenerate-once-then-surgical policy for planning documents; F1 and F3 are the nearest evidence and come from other tasks. Treat as support for direction, not proof of the thresholds (four blockers, ten Mediums).
- No source tests a cleanup pass for non-blocking findings followed by one final review. F3 says the final review must not be the same context that produced the repair.
- The Medium pass can create a new blocker. The owner's rule (return to the blocker process within existing caps) matches F6's "iterate with a fresh review", but the evidence gives no number for the cap after a cleanup pass.

## Sources

1. Huang et al., Large Language Models Cannot Self-Correct Reasoning Yet, ICLR 2024: https://proceedings.iclr.cc/paper_files/paper/2024/file/8b4add8b0aa8749d80a34ca5d941c355-Paper-Conference.pdf
2. Self-Review Framework for Enhancing Instruction Following Capability of LLM: https://arxiv.org/html/2507.05598
3. Madaan et al., Self-Refine, NeurIPS 2023 (loop capped at 4 iterations): https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html
4. metaswarm issue 54, severity-gated review iteration: https://github.com/dsifry/metaswarm/issues/54
5. Reflection or Re-Generation? (snippet only): https://arxiv.org/html/2607.28908
6. Edit-format comparisons (snippets): https://projectcozy.me/blog/prompting-for-diffs-and-patches, https://dreaming.press/posts/coding-agent-edit-formats-diff-vs-whole-file.html, https://www.aipatternbook.com/edit-format, https://agentpatterns.ai/tool-engineering/llm-edit-format-selection
7. Blocking versus nit practice (snippets): https://aicodereview.cc/blog/how-to-give-code-review-feedback, https://www.augmentcode.com/guides/what-does-nit-mean-in-code-review
