b8a9da5a079ac1b7b69d0610d98e8a433dece927
family: citation-path (a file path stated for a source differs from the path the live text names, or states a source location without saying which copy it is)
command: grep -n -F -e 'document_review_loop_prompts' .dev/research/spec-panel-variants-877/findings.md .dev/research/spec-panel-variants-877/work/unattended-flag.txt .dev/research/spec-panel-variants-877/work/diff-stoprule.diff
coupled sites: every sentence in field 4 and in the hunk table that names the hard-gate prompts file or quotes its text.
before:
.dev/research/spec-panel-variants-877/findings.md:25:4. **Comparison with today's spec-panel**: The full diff 
.dev/research/spec-panel-variants-877/work/diff-stoprule.diff:66:-Before any re-review, and before you write o
after:
.dev/research/spec-panel-variants-877/findings.md:25:4. **Comparison with today's spec-panel**: The full diff 
.dev/research/spec-panel-variants-877/work/diff-stoprule.diff:66:-Before any re-review, and before you write o
after-note: the one sentence in findings.md:25 now names the installed path and the repository copy; the diff-stoprule.diff hit is the live text itself and is not edited.
