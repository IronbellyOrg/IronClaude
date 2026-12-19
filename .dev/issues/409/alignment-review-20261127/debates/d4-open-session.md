# D4: How can a person open a session from the dashboard?

## 1. What Orca documents versus what is guessed

Searched on disk only; no orca command run.
- DOCUMENTED: `orca://pair?...` is a pairing code for a remote Orca server (`--pairing-code`, in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/orca-command-refactor/review/p0-live-orca-help.txt:13). It is not a session link.
- DOCUMENTED: `worktree create --activate` reveals a NEW worktree in the app (same file, line 39). It is a create flag, so it is a write. `orca open` starts the app (orca-capabilities.md:39).
- NOT FOUND: no `orca://session/<id>` or any "open this session" verb in the orca-cli skill (/home/coder/.agents/skills/orca-cli/SKILL.md), the captured help, or the capabilities inventory. The help capture is partial, so a focus verb may exist: UNVERIFIED.
- GUESSED: `orca://session/<id>` appears only in IronClaude's own report code and notes (issue 718 evidence, techref lines 809 and 841, "links must be http(s) or orca://"). That is our validator rule, not an Orca contract. Techref line 891 says "no click-to-open" exists today.
- Observer facts: the adapter allows exactly three argv templates and rejects everything else (src/superclaude/cli/observe/adapter.py:29-32, 135-154). The observer also strips OSC 8 (terminal link codes) from worker text on purpose (fixtures/injection.json).

## 2. Positions

- **Ada (A, text only):** Show the session id and the worktree path in the inspector as plain text. Works over SSH and Coder, needs no unverified Orca feature, cannot break the never-writes rule.
- **Bo (B, OSC 8 link to `orca://`):** One click for desktop users. Needs the URL scheme to be real, a terminal that supports links, and a desktop handler.
- **Cy (C, keypress runs a focus verb):** Real navigation. Needs a verb that is not shown to exist, a new allowed argv, and a loosening of the never-send rule.
- **Di (D, say it cannot, defer to #727):** Honest and free. Leaves the reviewer's request (clayphi, #409 comment 2026-11-11) unmet for now.
- **Ed (E, separate wrapper script):** Keeps the observer clean, but adds a second tool nobody asked for.

## 3. Attacks and rebuttals

- Bo and Cy lean on a mechanism nobody verified. Bo's link, if wrong, silently does nothing and looks like a bug. Cy's verb may not exist and is a write.
- Cy: a focus verb changes app state, so it breaks "never send anything to Orca". The 2026-11-22 ruling relaxes read-only in direction, not as a license for hidden writes; it needs an owner grant first.
- Di and Ed: Ada already covers the need with less. Ed duplicates Ada; Di alone gives the user nothing to act on.
- Ada's weakness: the person must copy and paste. Rebuttal: remote Coder users cannot use a desktop link anyway, and the observer already shows the identifiers.
- Bo's rebuttal: link support is detectable. Counter: the scheme itself is the unknown, not the terminal.

## 4. Verdict

**Ada plus Di, in one move (A with D's disclosure). Confidence 80%.**
Show the session identifier and worktree path as plain text in the inspector, and print one line: "Opening a session from here is not supported; use the Orca app." Do not emit links, do not run any verb.
Why: it meets issue 706 item 5's own wording ("or disclose that the view cannot"), uses only verified facts, works on a remote workspace, and keeps the allow-list at three templates.
Runner-up (B) was right that one-click is what the reviewer asked for. Build it later if the scheme is proven.
Would flip the verdict: a verified Orca doc or a harmless live test showing a stable session URL or a read-only focus verb; or an owner grant for navigation writes (then C, or B behind a flag).

## 5. Consequences

(a) Issue 409: change criterion "click a session to open it" to "the view shows the id and path and states it cannot open sessions". Acceptance test: inspector renders both and the disclosure; adapter test shows no new argv.
(b) #706 item 5: satisfied by the disclosure branch; item 4 "native deep links unverified" stays open as a research note. #727: keep the Zellij and Coder-canvas button review as the real path to click-to-open. #726, #604, #339, #534, #423, #716, #717: no change. #718 D2: stays parked; its `orca://session` link needs the same verification before it is claimed. Coder#477: UNVERIFIED, not read.
(c) Broader: any future link must come from a verified source, and OSC 8 handling stays strip-by-default.
(d) Next action: agent edits the #409 text and #706 item 5 (owner approves in chat). Separate small agent task: test whether Orca exposes a read-only session URL or focus verb, with the owner's approval to run one orca help call.

