b0e4b028064cb3aa3ff0fbb88163a9d94b4d142e
## family stale-hold-claim (F1.2)
defect form: prose that says a run whose review never arrives, or a missing review, holds the draft
command: git grep -n -E "never arrives|holds with the stream|the run holds|holds the release" -- src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
before:
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:149:A stream whose row is `no` gets no trigger; if its 
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:207:   the live read at this moment; a fact that cannot
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:214:   | `threads_unanswered` | A bot finding root with
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:216:   | `security_review` | `absent` when Codex is not
coupled sites: src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:445-446 (probe table note: "`no` posts nothing and holds with the stream named")
## family N2-changed-lines (F1.1)
defect form: the changed-lines test omits the context line next to a deletion
command: git grep -n -E "context line|deleted|not changed lines" -- src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
before:
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:194:   diff (`git diff` against the base; unchanged con
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:195:   the PR deleted are its own, and `in_diff` is not
coupled sites: the Post-ready window step 4 sentence that says "decided as in step 1"
## family notes-vs-code (F1.3)
defect form: prose that says each stream is named in the note
command: git grep -n -E "is named in the note|named in the note" -- src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
before:
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:211:   | `reviews_unanswered` | Per configured stream, 
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:212:   | `rereview_pending` | A re-trigger of a pushed 
coupled sites: the RELEASE row of the Decide table (reviews_missing)
after (re-run after the fix):
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:149:A stream whose row is `no` gets no trigger; if its 
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:211:   the live read at this moment; a fact that cannot
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:218:   | `threads_unanswered` | A bot finding root with
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:220:   | `security_review` | `absent` when Codex is not
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:450:  is named as missing if its review never arrives. 
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:196:   diff (`git diff` against the base; unchanged con
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:197:   lines the PR deleted are its own: a finding on a
src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:216:   | `rereview_pending` | A re-trigger of a pushed 
