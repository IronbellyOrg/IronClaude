826ca04595f496dff2bb2feff631ef1e543db365
A1 r1-1 F1.7 minor src/superclaude/cli/review/decide/pipeline/evidence.py:44 ac=scope n,n,n,n The classification text (refs/stages.md:18) says a decided item needs a date. The evidence entry rejects a `date` field as unknown, and the classification file format has no date field either. The spec's own entry field list in section 4 omits it too, so this does not block.
A2 r2-1 F2.6 minor src/superclaude/skills/sc-decide-protocol/refs/stages.md:18 ac=scope n,n,n,n The stage text mentions a card only for open items and leaves out both rules from spec section 5.
A2 r2-1 F2.7 minor src/superclaude/cli/review/decide/pipeline/evidence.py:226 ac=scope n,n,n,n A number in one of these fields ends in a Python error trace with exit 1.
A3 r3-2 F3.2 minor src/superclaude/cli/review/decide/pipeline/legend.py:180 ac=scope n,n,n,n Under a heading that states a state, an unindented bullet claims its own state.
A4 r4-1 F4.1 minor src/superclaude/cli/review/decide/pipeline/legend.py:156 ac=scope n,n,n,n A list item written directly under a table, with no blank line, is read as a table row and gets no state.
A4 r4-1 F4.2 minor src/superclaude/cli/review/decide/pipeline/evidence.py:262 ac=T15.AC3 n,n,n,n A request whose origin.worktree is a number crashes with a traceback.
