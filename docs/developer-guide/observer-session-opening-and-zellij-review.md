# Observer review: opening a session, Zellij and a Coder button

## In plain words

Background: [issue 1174](https://github.com/IronbellyOrg/IronClaude/issues/1174) asks whether the observer (`superclaude observe`, the read-only dashboard of worker sessions) can open a session, and whether to move it into Zellij (a terminal pane splitter) with a button on the Coder workspace page.
What each answer does: "Go" on the button means a small follow-up in the Coder repository. "No-go" ends that part and changes nothing. A live test of the switch command shows whether it moves what you see; building it also needs your answer on whether a tab switch is allowed under the read-only rule ("Yes" allows planning it, "No" keeps the cannot-open line). Naming the screens you want lets that work be planned; dropping the whole Observer v0.5 release (this issue) closes it as not planned.
Risks: parts of this record come from other projects' sources and were not run here; each such claim is marked.

## The issue's four acceptance items

| Item | State after this record |
|---|---|
| The owner's choice of screens is recorded | Not met. No choice is recorded: the issue comments of 2026-12-25 and 2027-01-02 say so. |
| Each chosen screen renders at 160, 116 and 80 columns with no colour and plain ASCII, on real data, tested with many sessions | Not met. No screen was chosen, so none was built or tested. |
| Opening a session works and is tested, or there is evidence that no way exists | Not met. See "Opening a session". |
| A go or no-go with reasons on Zellij and the Coder button | Not met until the owner answers. See "Zellij and the Coder button" for the recommendation. |

## Opening a session

**Verdict: a command exists, but it is not verified to change anything you see in a Coder workspace.** The observer keeps printing `open session: cannot open sessions from here`. The session-opening acceptance item is not met: opening is not built, and it is not shown that no supported way exists.

Seen on a workspace on 2027-01-02: the installed Orca is 1.4.317-aidev02, its help for `orca terminal switch` reads "Ask Orca to show a terminal tab", one live worker row carries `agentTerminalHandle`, and Orca reports its desktop window as blocked (it runs without one). In the observer, `src/superclaude/cli/observe/adapter.py` allows only three Orca commands, none of which switches a tab, and the observer does not keep the terminal handle.

Not verified here, from the Coder repository file `templates/VSCode-AIDev02/image/catalogue/orca/module.tf` in IronbellyOrg/Coder: you reach this Orca in a browser through the "Orca" button.

Every finding in this table is **not verified: no command in it was run**. "Installed files" means the command descriptions and code under `/opt/Orca/resources/app.asar.unpacked/out/cli`.

| Way | Finding | Where it comes from |
|---|---|---|
| `orca terminal switch --terminal <handle>` on the local Orca | Not verified (not run). The installed help describes it as a request to show the tab. The upstream command list says `navigated: false` means no window confirmed it, and an upstream issue says a server without a window answers that even while a phone or desktop app is connected. | Installed `specs/core.js`; upstream [command list](https://github.com/stablyai/orca/blob/main/src/cli/specs/core.ts) and issue [58381](https://github.com/stablyai/orca/issues/58381) |
| The same with `--environment <name>` (a paired server) | Not verified (not run). The installed code asks the desktop app on the calling machine to show the tab when the server answers `navigated: false`. We infer it does not help a command run inside a windowless workspace, which has no desktop app. | Installed `terminals/terminal.js`; upstream pull request [28023](https://github.com/stablyai/orca/pull/28023) |
| An `orca://terminal/<handle>` link | Not verified (not run). The pull request says it opens the tab in the Orca desktop app. Nothing read says it works in the browser page. Merge state and release were not checked. | Upstream pull request [34651](https://github.com/stablyai/orca/pull/34651) |
| Other commands | Not verified (not run). `tab move --tab <id> (--new-window \| --window <window> \| --back) --focus` moves a terminal, editor or chat tab and brings its new window forward; it rearranges the layout. `window focus <window>` raises a desktop window, not a chosen tab. `worktree activate --worktree <selector>` asks the host to open a worktree, not a chosen terminal. `open --new-window <project\|workspace>` opens it in its own desktop window. `bot chats open <chat-id> --focus` covers bot chats only. `file open`, `file diff`, `file open-changed` and `tab switch` show files or browser pages; `terminal create` and `agent launch` start new sessions. Nothing read says any of these changes the Orca page in a browser. | Installed files in the `specs` folder, searched by command summaries and `--focus`. The search may be incomplete: it is not proof. |

**The live test.** One person, about a minute:

1. Open the Orca page from the Coder workspace.
2. In a terminal, run `orca terminal list`. Pick a line marked `connected` (not `orphaned`) whose folder is a worker's worktree. Note its handle (the first word), title and folder. If the list says `truncated`, add `--limit` with a larger number.
3. In the Orca page, put a different tab in front.
4. Run `orca terminal switch --terminal <handle> --json`. An error means not tested: choose another line and start again.
5. Otherwise watch the page, then read `result.focus.navigated` in the output and write it down. What the page did decides.

- The page changes to the tab you noted: a way exists here. Building it then needs the read-only answer below.
- The page does not change: this command does not work for this setup. Upstream issue 58381 (not verified here) leads us to expect `navigated: false`. This alone does not prove no other way exists.

**Open question for the owner: is a tab switch allowed under the read-only rule?** On issue [706](https://github.com/IronbellyOrg/IronClaude/issues/706) the owner answered "4) keep read only" (2026-12-03, about that issue's work). No answer covers this one.

- Recommendation (agent's view): keep the observer read-only until the live test shows the page moving. If it does, allow the switch as navigation only, on a key press, with no other Orca write.
- "Yes, navigation only": the key can be planned after a passing test.
- "No": the cannot-open line stays for good.

## Zellij and the Coder button

**Recommendation (agent's view, for the owner to decide):**

- **No-go** on moving the dashboard into Zellij as a requirement.
- **Go** on a Coder workspace button that runs `superclaude observe` directly, with no Zellij wrapper, as follow-up work in the Coder repository.

**The owner has not decided, so the go or no-go acceptance item is not met.**

Why (agent's view): the dashboard's job does not need Zellij's panes or layouts. The button is meant to save typing the command (not verified: it is not built).

| Question | Answer | Where it comes from |
|---|---|---|
| Does the observer still work outside Zellij? | Not verified by a run. Inferred yes: no file under `src/` or `tests/` mentions Zellij. | Search of this repository |
| No colour, plain ASCII, and 160, 116 and 80 columns | Not verified by a run. The observer guide says the observer handles these; we infer a Zellij pane does not change them. | `docs/user-guide/observer.md`; design note `.dev/tasks/to-do/TASK-WF-redesignSpec-20261118-043319/source.md`, section 5 |
| Colour and box-drawing fidelity inside a Zellij pane | Not verified. The live pane check was never run. | `.dev/issues/409/visual-parity/zellij-note.md` |
| How would a button run the observer? | Not verified (not built). A `coder_app` with a `command` opens a web terminal in a new tab. It takes `command` or `url`, not both, and cannot set `subdomain`. Whether that terminal finds `superclaude` and Orca, and whether the installed `superclaude` there includes `observe`, is not verified. | Coder Terraform provider documentation, [app resource](https://github.com/coder/terraform-provider-coder/blob/main/docs/resources/app.md) |
| Which repository and file would change? | Not verified here. IronbellyOrg/Coder, `templates/VSCode-AIDev02/main.tf`, beside the existing `coder_app` for the browser editor. No change in this repository. | Coder repository file |
| Which Zellij version does the workspace ship? | Not verified here: 0.46.2. A note of 2026-11-18 recorded 0.44.2 on one workspace. | Coder repository `templates/VSCode-AIDev02/image/Dockerfile.coder`; `.dev/issues/409/visual-parity/zellij-note.md` |
| Who could open the button? | Not verified (not built). The workspace owner only by default (`share = "owner"`). | Coder Terraform provider documentation |
| What does moving into Zellij add over running the observer directly? | Not verified (no pane was run). Split or floating panes and saved layouts, for example the observer beside a shell, and a session that survives a closed browser tab. It also adds a layer whose colour fidelity is unchecked. | The design note above, section 5; Coder repository file `templates/VSCode-AIDev02/image/workspace_defaults/zellij-cheatsheet.md` |

What each owner answer does:

- "Go" on the button: a follow-up in the Coder repository adds it and checks it in a real workspace.
- "No-go" on the button: nothing changes.
- "Go" on Zellij: someone first runs the live pane check, then the Coder follow-up wraps the button's command in Zellij.
- "No-go" on Zellij: nothing changes.
