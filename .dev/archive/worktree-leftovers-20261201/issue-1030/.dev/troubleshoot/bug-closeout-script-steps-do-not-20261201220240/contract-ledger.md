# HC2 contract ledger

contract_token: the merge decision (a pull request counts only when `mergedAt` is non-empty) and the closed `why` token `not_merged` that reports it.

| contract_token | role | component_path | discovery_method | classification |
|---|---|---|---|---|
| merge decision | evaluator (authoritative) | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh (reads `mergedAt`, line 101) | exact grep for `mergedAt` | classified |
| merge decision | evaluator (model instruction, second-hand) | src/superclaude/skills/sc-closeout-protocol/SKILL.md:62 | Read | classified |
| merge decision, second-hand copy | evaluator (flag only) | settle.sh `--match differs` gates :792, :869, :940, :1103, :1183 | exact grep | classified |
| merge decision | consumer (missing) | settle.sh issue (`load_pr` :759-769, call :801) | Read | classified (gap: no test) |
| merge decision | consumer (missing) | settle.sh audit (call :875) | Read | classified (gap) |
| merge decision | consumer (missing) | settle.sh evidence (`tpr` read :956, `mergedAt` :1040) | Read | classified (gap) |
| merge decision | consumer (missing) | settle.sh entry :1084-1137 (no PR argument) | Read | classified (gap) |
| merge decision | consumer (missing) | settle.sh task :1158-1253 | Read | classified (gap) |
| merge decision | indirect test | settle.sh :583 (done verdict citing a PR that evidence lists as not MERGED) | Read | classified (partial; covers done-verdict writes only) |
| `not_merged` token set | consumer | settle.sh `cmd_check` :127-158 reads `why` rows from refs/settle.md | Read | classified |
| `not_merged` token set | source of truth | refs/settle.md :25, :28, :32, :36, :61 | Read (worker) | classified |
| `not_merged` token set | consumer | refs/result.md:27, templates/result.md:12, SKILL.md:63-67 and :89 | Grep | classified |
| `not_merged` token set | consumer (test) | tests/skills/test_closeout_protocol.py `AUDIT_WHY_TOKENS` :4026-4034, token test :4058-4095 | Read (worker) | classified |
| design contract | consumer (doc) | docs/designs/sc-closeout.md :187, :235, :285, :412 | Grep (worker) | classified |
| sibling copy of the whole skill | sibling pipeline | plugins/superclaude/skills/sc-closeout-protocol/ (13 files; 5 differ today) | Glob + Grep | classified |
| plugin parity | consumer (test) | tests/commands/test_closeout_command.py:135-152 | Read | classified |

Live consumers enumerated: 5 steps + `check` + 4 skill/ref/template files + 1 design doc + 2 tests + the plugin twin; none is `unclassified`. Count check: Grep found 8 `mergedAt` uses in settle.sh (:728, :745, :763, :956, :962, :1024, :1040 and the audit/issue reads), none a branch test, matching the rows above. HC2 status: PASS (ledger non-empty, no unclassified live consumer; product-path proof is the HC1 replay below).
