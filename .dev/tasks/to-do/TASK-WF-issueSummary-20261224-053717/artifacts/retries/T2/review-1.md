564e150614158b5d89eb77e64c9e6ea5fd352c79 790b3b42e5b62533170e5805f35ecf49f6e3626a
- T2.AC1: unmet (F1.1). tests/asks/test_module_relay.py:616, src/superclaude/cli/asks/module.py:196
- T2.AC2: met. src/superclaude/cli/asks/relay.py:377, src/superclaude/cli/coord_watch/target.py:85
- T2.AC3: met. tests/asks/test_run_discovery.py:678
- T2.AC4: met. src/superclaude/cli/coord_watch/policy.py:72, src/superclaude/cli/asks/module.py:427
- T2.AC5: met. tests/lifecycle/fake_orca.py:51, tests/engine/test_callsite_inventory.py:235
- T2.AC6: met. src/superclaude/cli/engine/cli.py:102
F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=tests/asks/test_module_relay.py:616 anchor="`AsksRelayModule.process` all return that Run id, so missed worker questions are passed on to it" chk=y,n,n,n family=vacuous-test fix=Give the second-page row an id the scan does not name and assert the send goes to it first=A1 origin=new: The test passes even when the lookup finds no Run, because the relay falls back to the scan's single Run, which is the same id.
F1.2 sev=minor trigger=none ac=scope at=src/superclaude/cli/asks/commands.py:41 anchor=src/superclaude/cli/asks/relay.py:51 chk=n,n,n,n family=stale-comment fix=Say the run-list read takes up to 30 s plus the page window first=start origin=inherited: The budget comment still gives 30 s as the longest run-list read.
F1.3 sev=minor trigger=none ac=scope at=tests/coord_watch/test_module.py:8 anchor=tests/coord_watch/test_module.py:264 chk=n,n,n,n family=stale-comment fix=Add the limit to the docstring first=start origin=inherited: The docstring still spells the old form of the read.
