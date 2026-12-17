# Issue template research: what to copy for the [HUMAN] and [AGENT] sections

Date: 2026-11-27. Method: Tavily search and raw-file extraction. Sources not reachable are listed at the end.

## 1. Objectives that steered the search

**[HUMAN] section.** A person who has never seen the work must, in about 2 minutes: (1) know what happened, why it matters and what is asked; (2) make the decisions that are theirs; (3) validate an agent's output; (4) see exactly where the human part starts and stops. So the search looked for: top-of-body summaries, checklists, decision framing, visual structure, collapsing of reference material, who-wins-on-conflict rules.

**[AGENT] section.** A blind agent must decide and propose well without redoing work and without wrong assumptions. So the search looked for: scope and non-goals, acceptance criteria, boundaries and guardrails, context the agent cannot safely assume, preflight and re-check commands, open questions, risk and rollback, AI-specific fields, and evidence on what makes an agent-ready issue.

## 2. The 14 templates and sources evaluated

Real template files fetched (12): 1 Claude Code bug, 2 Next.js bug, 3 uv bug, 4 Home Assistant bug, 5 Kubernetes bug, 6 PyTorch bug, 7 Rust bug (md), 8 Rust RFC template, 9 Kubernetes KEP template, 10 VS Code bug (md), 11 Cline bug, 12 spec-kit feature request. Agent-oriented templates seen in text (2): 13 Copilot "agent-task.md" (GitHub community discussion 174930), 14 openfang issue 129 (an issue written for a solo maintainer and AI agents). Supporting evidence (not templates): GitHub Docs (Copilot best practices, issue forms syntax, collapsed sections), arXiv 2512.21426 (what makes an issue ready for Copilot), AAIF "Writing an effective AGENTS.md", Defra standards, Addy Osmani on specs.

| # | Template | What it does well | Lesson for [HUMAN] | Lesson for [AGENT] |
|---|---|---|---|---|
| 1 | Claude Code bug | Emoji in name; **preflight checkboxes** before the form; "last working version"; render:shell for logs; one bug per report | H6 checkboxes up front; H8 one icon per section | A13 preflight, A2 re-check commands |
| 2 | Next.js bug | Bold consequences ("skipping this will result in the issue being closed"); AI-use policy line; multi-select "areas" and "stages affected" dropdowns; "run `next info`" | H7 state consequences; H15 provenance line | A12 affected-area metadata; A2 exact command per fact |
| 3 | uv bug | Minimal; one bold link to the contributor guide | H2 short | A7 prune: ask only what changes the decision |
| 4 | Home Assistant bug | Markdown divider blocks ("Environment", "Details") group fields; "this form is for bugs only" scope line; links to a guide | H8 grouped sections; H11 scope line | A15 mark required vs optional |
| 5 | Kubernetes bug | Only the core questions required; fields **pre-filled with the command to run** (`$ kubectl version # paste output here`) | H2 | A2 per-fact re-check command, A13 |
| 6 | PyTorch bug | AI-assisted-development policy at the top; "fully self-contained, minimal example"; collect_env script | H15 AI disclosure | A7 self-contained; A2 |
| 7 | Rust bug (md) | Three lines: "I tried / I expected / Instead, this happened" | H4 expected-vs-actual contrast table | A3 observable behaviour |
| 8 | Rust RFC | One-paragraph **Summary**; **Guide-level** (teach it as if shipped) vs **Reference-level** (technical); Drawbacks; Rationale and alternatives; Prior art; **Unresolved questions**; Future possibilities | H10 split human and technical levels; H2 | A9 open questions, A10 drawbacks and alternatives, A11 prior art |
| 9 | Kubernetes KEP | Summary; **Goals and Non-Goals**; Risks and mitigations; Test plan; Graduation criteria; **signoff checklist**; rollback questions; implementation history | H6 signoff checklist | A3 goals and non-goals, A10 risk and rollback, A4 criteria |
| 10 | VS Code bug (md) | One **triage question** first ("does it occur with all extensions disabled?") | H11 one discriminating first question | A13 precondition |
| 11 | Cline bug | Precondition callout ("must reproduce with model X"); surface dropdown with a default; per-surface diagnostics instructions | H7 | A13 precondition, A12 |
| 12 | spec-kit feature | Problem, Proposed, **Alternatives**, Component and **AI agent** dropdowns, Use cases, **Acceptance criteria as `[ ]` checkboxes**, required **AI Disclosure** field | H15 | A4, A12, A14 provenance |
| 13 | Copilot agent-task | Summary; **Acceptance criteria (required)**; example input and output; **Scope in and out**; constraints; tests required; **risk and rollback**; **guardrails** (path allowlist and denylist, max diff size) | n/a | A3, A4, A5, A10 |
| 14 | openfang #129 | Written for maintainer and AI agents; **Files to create**; **Definition of Done checkboxes**; Dependencies | H6 | A4, A5 |

Evidence from the supporting sources:
- GitHub Docs (Copilot): a good task has a clear description, complete acceptance criteria, and directions on which files to change; treat the issue as a prompt.
- arXiv 2512.21426 (32 criteria, five dimensions: problem definition, acceptance criteria, technical context, links, risks): well-scoped, self-contained, unambiguous issues merge more (self-contained +16.65%, detailed expected and edge behaviour +10.69%); issues leaning on **external context** (configuration, environment, APIs, dependencies) merge less; a high "reproduction steps" score correlated with **lower** merge. Our body is heavy on external context, so it must be self-contained and keep each part small.
- AAIF AGENTS.md: put in only what the agent **cannot safely assume**; state boundaries precisely; "run the tests" is a weak definition of done; repository overviews did not help agents. So prune anything recoverable.
- Defra: front-load goal, constraints and definition of done; say what is out of scope; **reference, do not paste**.
- Osmani: define "never touch" boundaries; use a consistent format, even XML-like tags, to delimit sections.
- GitHub Docs and discussion 125241: `<details>` collapsed sections are the standard way to hide long optional material; demand exists for it in templates.

## 3. Improvements for the [HUMAN] section (H1 to H15)

| ID | Improvement | Evidence | Applied now? |
|---|---|---|---|
| H1 | Visible start and stop tags plus banner blocks and a comment marker, with "the [AGENT] record wins on conflict" | Osmani (delimiters); AAIF (no conflicting duplicates) | Yes |
| H2 | One TL;DR callout of 3 to 4 sentences first | RFC Summary; KEP; Klaritea | Yes |
| H3 | A status-at-a-glance table | KEP checklist; Claude Code form | Yes |
| H4 | An assumed-vs-true contrast table | Rust bug "expected / instead"; k8s | Yes |
| H5 | A decision table: recommendation and what each other answer does | RFC unresolved questions; our style rule | Yes |
| H6 | Checkbox checklist for validating an agent's answer | Claude Code preflight; KEP signoff; spec-kit | Yes |
| H7 | A CAUTION callout of hard limits, with the consequence stated | Next.js; Cline | Yes |
| H8 | One emoji per section, grouped headings | Claude Code, PyTorch, Cline names; Home Assistant dividers | Yes |
| H9 | Collapse glossary and links in `<details>` | GitHub Docs | Yes |
| H10 | Keep the human part at "guide level" (plain words, a diagram, a glossary); put the technical level in the agent record | Rust RFC guide vs reference | Yes |
| H11 | State scope up front ("nothing here changes issue 534") | Home Assistant "bugs only" | Yes |
| H12 | Put the human block first | RFC; Klaritea | Yes (moved to top) |
| H13 | Plain language, every term glossed | Defra | Yes |
| H14 | A flow diagram (GitHub renders Mermaid) | Our own addition; no template evidence | Yes, flagged as unevidenced |
| H15 | A provenance and trust line (AI-written, what was re-run, what is unverified) | spec-kit AI Disclosure; Next.js and PyTorch AI policies | Yes |

## 4. Improvements for the [AGENT] section (A1 to A16), not yet applied

| ID | Improvement | Evidence |
|---|---|---|
| A1 | Wrap it in `[AGENT]` and `[/AGENT]` tags and give every fact, decision and constraint a stable ID (F1.., D1.., C1..) so an answer can cite them | Osmani tags; arXiv "unambiguous" |
| A2 | Keep VERIFIED, INFERRED, UNVERIFIED, and add to each fact its as-of time and the exact command that re-checks it | k8s, Next.js, PyTorch pre-filled commands |
| A3 | Separate labelled lists: Goals, Non-goals, Out of scope | KEP; Copilot agent-task; Defra |
| A4 | Acceptance criteria as checkboxes, each with a runnable command or Given/When/Then | spec-kit; Copilot agent-task; openfang |
| A5 | Guardrails: the allowed path list (only the contract and its test for Part A), a maximum diff size, no secrets | Copilot discussion; Osmani |
| A6 | Layered definition of done: focused test, file tests, lint and sync checks, CI | AAIF |
| A7 | Prune what the agent can recover; collapse the 17-row overlap table and long path lists in `<details>`; link instead of paste | AAIF; Defra; arXiv (external context lowers merge) |
| A8 | One issue, one change: split Part B into a linked sub-issue | Copilot (sub-issues); Claude Code ("single bug") |
| A9 | A "stop and ask the owner" list (the 4 open decisions), kept apart from facts | RFC unresolved questions; CardBoard PRD |
| A10 | Add Drawbacks of the proposed fix and a rollback line (revert one bullet) | RFC; KEP; Copilot agent-task |
| A11 | Type each overlap (duplicates, depends-on, conflicts-with, precedent, same-file) instead of one free-text column | RFC prior art |
| A12 | A machine-readable metadata line: component, projects affected, label, type | Next.js areas and stages; spec-kit component and agent dropdowns |
| A13 | Preflight: "run these 6 commands first; stop and report if any output differs" | Claude Code preflight; Cline precondition; VS Code triage question |
| A14 | A provenance line for the agent too (who wrote it, what was judge-checked) | spec-kit AI Disclosure |
| A15 | Mark each section REQUIRED READ or OPTIONAL | Home Assistant, forms' `required` flags |
| A16 | An expiry note per volatile fact (counts, Project fields, terminal state) | k8s "paste output here"; our own staleness finding |

## 5. Not found or not reachable

Raw template paths guessed and returned 404 (not evaluated): hashicorp/terraform bug-report.yml, facebook/react bug_report.yml, OpenHands bug_template.yml, openai/codex 2-bug-report.yml. Mermaid and GitHub alert callouts (`> [!NOTE]` and others) were not re-verified against GitHub Docs in this session; they are standard GitHub Markdown, so check the rendering in a preview before filing.

## 6. Sources

- https://docs.github.com/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks
- https://github.com/orgs/community/discussions/174930
- https://arxiv.org/html/2512.21426v1
- https://aaif.io/blog/writing-an-effective-agents-md
- https://defra.github.io/software-development-standards/guides/github_copilot
- https://addyosmani.com/blog/good-spec
- https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections
- https://github.com/orgs/community/discussions/125241
- https://github.com/RightNow-AI/openfang/issues/129
- Raw templates: anthropics/claude-code, vercel/next.js, astral-sh/uv, home-assistant/core, kubernetes/kubernetes, pytorch/pytorch, rust-lang/rust, rust-lang/rfcs, kubernetes/enhancements, microsoft/vscode, cline/cline, github/spec-kit (paths under `.github/ISSUE_TEMPLATE/` on raw.githubusercontent.com)
