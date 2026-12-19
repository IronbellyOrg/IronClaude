# Revision 3c worked example: Iteration 4 as features, tasks, themes and stories

Derived by `design-checks/derive_r3_example.py` (read-only on the published
`.dev/iterations/iteration-4/` files; rerun it to reproduce). Nothing here was hand-made.
This replaces the earlier theme-group-epic and 19-feature examples.

Rules applied: a theme is the fine category (the title of a published per-person feature
entry). A team's config lists features (theme groups), each with its themes; every theme is on a
list, so every theme gets the closed reason `listed` and nothing goes to the fixed Other feature.
A task is one person's stories in one feature (id `<feature id>-<person id>`), derived from the
assignment. A story is one open issue. The published per-person epic files (E1, E2, E4) are the
three owner files; the 33 published per-person feature entries become theme headings inside the
12 tasks. Published files are not changed. Tasks with fewer than 3 stories are marked tiny
(`tasks.min_stories` default is 0, so they stay separate unless a team sets it and the approver says yes).

Published per-person feature entries read: 33; themes: 19; features: 5; tasks: 12; stories: 129; story files: 129; ClickUp items (features + tasks): 17
Themes on no feature list (go to Other, reason none): none

| Person | Tasks | Stories |
|---|---|---|
| Clay (clayphi) | 5 | 60 |
| Ryan (ironbelly) | 4 | 45 |
| William (swill-ib) | 3 | 24 |

| Feature (stories) | Themes inside it (reason `listed`) | Ryan | Clay | William |
|---|---|---|---|---|
| Coordinators and watchers (40) | Coordinator skill build; Issue watcher follow-ups and sandbox test fixtures; Coordinator operation: sweep, wake and restart in workspaces; Claim, approval and hand-off pipeline | 16 | 18 | 6 |
| Worker safety and review quality (28) | Worker safety: launch guard, worktree boundary and unattended running; Review panel unification and spec-panel variants; Reflect and workflow review quality; Troubleshoot, Jev preflight and confidence check | 0 | 21 | 7 |
| Platform, Orca and infrastructure (34) | Workspace platform: storage, backup, builds, runtime and delivery; Orca product and the IronOrca repository; Upstream monitoring and Orca upstream currency; Proxmox infrastructure and the claude-pve wrapper | 16 | 18 | 0 |
| Developer tooling, release and harness (21) | Closeout, worktrees, agent roster and local tooling; IronFlow repository, CI and harness packaging; Release process and 6.0.0 leftovers; Eval framework and experiment queue | 8 | 2 | 11 |
| Company knowledge and reporting (6) | Person-facing views: dashboard, work report and contact agents; Ironeye team AI-activity reporting; Ironbrain company knowledge base | 5 | 1 | 0 |

Grand total: 129

| Task id | Stories | Themes (stories) | Tiny (under 3) |
|---|---|---|---|
| `company-knowledge-and-reporting-clayphi` | 1 | Ironbrain company knowledge base (1) | yes |
| `company-knowledge-and-reporting-ironbelly` | 5 | Person-facing views: dashboard, work report and contact agents (3); Ironeye team AI-activity reporting (2) |  |
| `coordinators-and-watchers-clayphi` | 18 | Coordinator operation: sweep, wake and restart in workspaces (7); Coordinator skill build (1); Issue watcher follow-ups and sandbox test fixtures (1); Claim, approval and hand-off pipeline (9) |  |
| `coordinators-and-watchers-ironbelly` | 16 | Coordinator skill build (4); Issue watcher follow-ups and sandbox test fixtures (9); Claim, approval and hand-off pipeline (1); Coordinator operation: sweep, wake and restart in workspaces (2) |  |
| `coordinators-and-watchers-swill-ib` | 6 | Coordinator operation: sweep, wake and restart in workspaces (2); Claim, approval and hand-off pipeline (4) |  |
| `developer-tooling-release-and-harness-clayphi` | 2 | IronFlow repository, CI and harness packaging (2) | yes |
| `developer-tooling-release-and-harness-ironbelly` | 8 | Closeout, worktrees, agent roster and local tooling (7); IronFlow repository, CI and harness packaging (1) |  |
| `developer-tooling-release-and-harness-swill-ib` | 11 | Release process and 6.0.0 leftovers (3); Eval framework and experiment queue (2); Closeout, worktrees, agent roster and local tooling (6) |  |
| `platform-orca-and-infrastructure-clayphi` | 18 | Orca product and the IronOrca repository (5); Upstream monitoring and Orca upstream currency (9); Workspace platform: storage, backup, builds, runtime and delivery (4) |  |
| `platform-orca-and-infrastructure-ironbelly` | 16 | Workspace platform: storage, backup, builds, runtime and delivery (5); Orca product and the IronOrca repository (1); Proxmox infrastructure and the claude-pve wrapper (10) |  |
| `worker-safety-and-review-quality-clayphi` | 21 | Worker safety: launch guard, worktree boundary and unattended running (3); Review panel unification and spec-panel variants (5); Reflect and workflow review quality (8); Troubleshoot, Jev preflight and confidence check (5) |  |
| `worker-safety-and-review-quality-swill-ib` | 7 | Worker safety: launch guard, worktree boundary and unattended running (4); Troubleshoot, Jev preflight and confidence check (1); Review panel unification and spec-panel variants (1); Reflect and workflow review quality (1) |  |

| Published entry | Becomes theme heading in task |
|---|---|
| E1-F1 (4) | `coordinators-and-watchers-ironbelly` : Coordinator skill build |
| E1-F10 (3) | `company-knowledge-and-reporting-ironbelly` : Person-facing views: dashboard, work report and contact agents |
| E1-F11 (2) | `company-knowledge-and-reporting-ironbelly` : Ironeye team AI-activity reporting |
| E1-F2 (9) | `coordinators-and-watchers-ironbelly` : Issue watcher follow-ups and sandbox test fixtures |
| E1-F3 (5) | `platform-orca-and-infrastructure-ironbelly` : Workspace platform: storage, backup, builds, runtime and delivery |
| E1-F4 (1) | `coordinators-and-watchers-ironbelly` : Claim, approval and hand-off pipeline |
| E1-F5 (1) | `platform-orca-and-infrastructure-ironbelly` : Orca product and the IronOrca repository |
| E1-F6 (10) | `platform-orca-and-infrastructure-ironbelly` : Proxmox infrastructure and the claude-pve wrapper |
| E1-F7 (7) | `developer-tooling-release-and-harness-ironbelly` : Closeout, worktrees, agent roster and local tooling |
| E1-F8 (2) | `coordinators-and-watchers-ironbelly` : Coordinator operation: sweep, wake and restart in workspaces |
| E1-F9 (1) | `developer-tooling-release-and-harness-ironbelly` : IronFlow repository, CI and harness packaging |
| E2-F1 (7) | `coordinators-and-watchers-clayphi` : Coordinator operation: sweep, wake and restart in workspaces |
| E2-F10 (5) | `platform-orca-and-infrastructure-clayphi` : Orca product and the IronOrca repository |
| E2-F11 (2) | `developer-tooling-release-and-harness-clayphi` : IronFlow repository, CI and harness packaging |
| E2-F12 (1) | `coordinators-and-watchers-clayphi` : Coordinator skill build |
| E2-F13 (1) | `coordinators-and-watchers-clayphi` : Issue watcher follow-ups and sandbox test fixtures |
| E2-F2 (3) | `worker-safety-and-review-quality-clayphi` : Worker safety: launch guard, worktree boundary and unattended running |
| E2-F3 (5) | `worker-safety-and-review-quality-clayphi` : Review panel unification and spec-panel variants |
| E2-F4 (9) | `platform-orca-and-infrastructure-clayphi` : Upstream monitoring and Orca upstream currency |
| E2-F5 (9) | `coordinators-and-watchers-clayphi` : Claim, approval and hand-off pipeline |
| E2-F6 (8) | `worker-safety-and-review-quality-clayphi` : Reflect and workflow review quality |
| E2-F7 (4) | `platform-orca-and-infrastructure-clayphi` : Workspace platform: storage, backup, builds, runtime and delivery |
| E2-F8 (1) | `company-knowledge-and-reporting-clayphi` : Ironbrain company knowledge base |
| E2-F9 (5) | `worker-safety-and-review-quality-clayphi` : Troubleshoot, Jev preflight and confidence check |
| E4-F1 (4) | `worker-safety-and-review-quality-swill-ib` : Worker safety: launch guard, worktree boundary and unattended running |
| E4-F2 (3) | `developer-tooling-release-and-harness-swill-ib` : Release process and 6.0.0 leftovers |
| E4-F3 (2) | `developer-tooling-release-and-harness-swill-ib` : Eval framework and experiment queue |
| E4-F4 (6) | `developer-tooling-release-and-harness-swill-ib` : Closeout, worktrees, agent roster and local tooling |
| E4-F5 (1) | `worker-safety-and-review-quality-swill-ib` : Troubleshoot, Jev preflight and confidence check |
| E4-F6 (1) | `worker-safety-and-review-quality-swill-ib` : Review panel unification and spec-panel variants |
| E4-F7 (2) | `coordinators-and-watchers-swill-ib` : Coordinator operation: sweep, wake and restart in workspaces |
| E4-F8 (1) | `worker-safety-and-review-quality-swill-ib` : Reflect and workflow review quality |
| E4-F9 (4) | `coordinators-and-watchers-swill-ib` : Claim, approval and hand-off pipeline |
