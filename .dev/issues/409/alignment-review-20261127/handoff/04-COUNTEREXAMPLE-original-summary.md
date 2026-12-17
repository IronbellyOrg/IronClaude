# Counterexample: the original summary (what NOT to produce)

This is the text the Coordinator session gave the owner first, preserved so the pipeline can be tested against it. The owner called it "absolutely fucking useless". It is kept verbatim except for this header.

---

**3. Recommendations from the debates (recommendations, not decisions)**
- **Item 1 (75%):** the observer keeps its own live Orca read. Summaries, links and named steps come only from records the coordinator writes, and the observer reads them but never computes them. Reading the sweep's output is blocked by Q17 and Q9.
- **Item 4 (80%):** the view shows the session id and worktree path as text and says it cannot open sessions. Orca has no documented session link; `orca://session/<id>` is only our own notation.
- **Item 9 (68%):** defer to the issue 727 storage work. If it is ever shown, read `issue-watch status --json`, never raw files or live GitHub reads.
- **Item 10 (80%):** only you can say what it means. One sentence from you settles it. If you say nothing, it counts as undecided and blocks nothing.
- **Design branch (85%):** I checked that all 407 package files on `docs/409-orca-dashboard-designs` are byte-identical on integration, so a PR would only show deletions. Repoint the issue's three links to integration paths, then delete the branch with your yes.

(Followed by: "accept all five as written, with Decision 4 as your one-sentence answer? Yes: ... No or partial: ...")

---

## Why it fails (checked against the owner's later prompt)

- Starts with the answer. The reader never learns what is being decided or why it matters.
- Uses internal labels (Q17, Q9, "item 9", "issue 727 storage work") with no explanation. A blind reader cannot parse them.
- Shows one option per decision. The reader cannot see what was rejected or what the alternatives cost.
- Gives a percentage with no basis. "75%" tells the reader nothing about what it is a percentage of.
- Contains a wrong premise: "blocked by Q17 and Q9" treats two agent-accepted defaults as owner rulings.
- Bundles five decisions into one accept/reject.
- Has no implications and no "what would change this".
