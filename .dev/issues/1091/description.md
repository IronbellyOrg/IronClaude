# Description given to /sc:issue --create

Follow-up of issue 725 (peer coordinator read-only question, rule WC-18, merged in pull request 1065): research four open points without deciding them in code, and run the real-prompt check. The owner approved filing this issue on 2026-12-02 (chat: "yes, wait for the Coder pick-up, redo the read, and I file the research-points issue now").

The four research points of issue 725, each to be answered by a recorded live or documented check, not by assumption:
1. Reliable peer discovery: how a coordinator finds the open coordinator session of another project. Today `coordinator-ensure` (installed at /usr/local/bin/coordinator-ensure, owned by the Coder template, Coder issue 516) accepts the session titles ORCH-<Repo> and COORD-<Repo>; which names are live today, and which listing command is reliable, is not recorded.
2. Whether a reply wakes a waiting coordinator: the messaging tool says messages queue and are read at the receiver's next step; wake-up of an idle receiver is not verified.
3. Held messages across permission modes: the messaging tool description says a session in a different permission mode holds incoming messages for its person's approval and may let them expire; this is not tested for a peer question.
4. Hook enforcement: whether a hook can enforce the read-only rule (for example by blocking a peer message that is not marked read-only) instead of relying on text alone; feasibility and cost are not checked.

Also in this issue: the real-prompt check of issue 725 criterion 2. After Coder's image picks up the merged contract (pull request 1065), read the installed ~/.claude/WORKER-CONTRACT.md (it must hold WC-18 and the sentence at the top of "Issue pipeline duties") and the launch prompt rendered from /usr/local/bin/coordinator-ensure, and record the result. Do not start a second coordinator session for this.

Constraints: no fixed wait duration, wake-up guarantee, discovery command or permission-mode behavior may be written into a rule until the check for it is recorded. File on IronbellyOrg/IronClaude only.
