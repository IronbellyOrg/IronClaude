369fefedc2d1736bc54530fa82d80e1423dafc2f
review r1-1 attempt A1 tree=a5e303b529909c857bf93991eb7456e8e8b3bcfc
T7.AC1 met: ./artifacts/t7-xfail.md:9, ./artifacts/t7-xfail.md:10
T7.AC2 met: ./artifacts/t7-bad-flag.md:12, ./artifacts/t7-bad-flag.md:19
T7.AC3 met: ./artifacts/t7-row-errored.md:12, ./artifacts/t7-row-errored.md:14
T7.AC4 met: ./artifacts/t7-unexpected-pass.md:10, ./artifacts/t7-unexpected-pass.md:12
T7.AC5 met: ./artifacts/t7-clean.md:2, ./artifacts/t7-clean.md:6, ./artifacts/t7-xfail-final.md:10
T7.AC6 met: tests/cli/eval/test_no_mcp_skip.py:482-488
T7.AC7 met: ./artifacts/t7-xfail.md:9, ./artifacts/t7-xfail-final.md:9
T7.AC8 met: ./artifacts/t7-ruff.md:8, ./artifacts/t7-format.md:8
F1.1 sev=blocking trigger=B2 ac=scope at=tests/cli/eval/test_no_mcp_skip.py:432 anchor=src/superclaude/cli/eval/commands.py:1931 chk=n,y,n,n family=stale-test-prose fix=reword the banner to "End-to-end: eval run --no-mcp on a one-evaluation probe suite (strict expected failure)" first=start origin=inherited: The section banner above the rewritten test still says `eval run --no-mcp short-circuits MCP-tagged real-suite specs`. That is false, because `eval run` builds the capability gates and then drops them. The test also no longer uses the real suite. The banner line is unchanged from the start sha.
F1.2 sev=minor trigger=none ac=scope at=tests/cli/eval/test_no_mcp_skip.py:33 anchor=tests/cli/eval/test_no_mcp_skip.py:217 chk=n,n,n,n family=stale-test-prose fix=change "above" to "in this module" first=A1 origin=new: The rewritten module docstring says "The per-branch contract tests above", but those tests come after the docstring.
parent note: F1.1 sits on text present in the start tree, so the inherited cap would make it a note; the parent treats it as blocking and fixes it, because the banner describes the test this task rewrote and the task brief asks to correct the texts that describe the old end-to-end test.
