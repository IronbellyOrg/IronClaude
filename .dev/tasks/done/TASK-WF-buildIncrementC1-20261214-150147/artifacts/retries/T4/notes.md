099f58c57ada0a870ca3bb719d5dc0cdb9c0e5be
F1.1 medium (follow-up candidate): src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py:284 take_over raises a bare ValueError for blank quoted words instead of a coded StateError (APPROVAL-REFUSED). Person-supplied input; the driver of a later task catches at its edge. Not fixed here.
F1.2 note: state.py:5 docstring says "deletes nothing" but release and the failed-write cleanup unlink the module's own lock and temporary file. Wording only.
