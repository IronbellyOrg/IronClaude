# Blind calibration of reviewer 1 card (confidence-calibrator, class opus; reviewer pinned sonnet, so calibrator_diversity: full)

C = 0.73

| Dimension | Score |
|---|---|
| Citation grounding | 0.80 |
| Coverage completeness | 0.75 |
| Deviation-classification clarity | 0.70 |
| Risk surface coverage | 0.70 |
| Recommendation actionability | 0.70 |

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.85
    F3: 0.30
    F4: 0.75
    F5: 0.65
    F6: 0.60
    F7: 0.55
    F8: 0.55
    F9: 0.40
    F10: 0.50
    F11: 0.70
```

Notes (saved by the orchestrator from the calibrator's returned text):

- Citations that fail: F3's claim that `shape_ok` (tests/engine/callsites.py:190-197) treats any placeholder word as a match is wrong: only an unknown word (`None`) matches any placeholder (:192-193); a literal word is tested against the placeholder's pattern (:196-197), and the harness list stands in the literal text `"<arg>"` (tests/asks/test_sentinel_pins.py:94-100). So a removal pattern whose id rule excludes angle brackets would not admit the harness argv and the test at tests/engine/test_callsite_inventory.py:498-502 would still pass; the plan's step can be done without weakening the test, and the real danger is a loose pattern such as `[^-].*` (src/superclaude/cli/asks/policy.py:31). F3 also cites tests/paid/harness.py:618 as showing `--json`; that line has none (the wrapper adds it, test_sentinel_pins.py:61). F5 says Task 16 inherits the missing dependency, but plan line 250 shows Task 16 depends on Task 8; only Task 10 (line 163) does. F6 says plan line 32 maps an unreadable "state directory", but line 32 says "marker directory" (the state-directory wording is at line 38); the finding stands.
- Held: all plan citations (32, 46, 66-85, 73, 100, 123-128, 150-155, 165-169, 180-186, 194-203, 229, 252-260); spec 72, 347, 349; net.py:31/:44/:52, state.py:33/:65/:109, main.py:593-595, test_asks.py:563-566/:573/:596, test_allowlist_asks.py:106-108/:123, probes.py:482, relay.py:244, WORKER-CONTRACT.md:97, :154-159.
- F1 and F2 confirmed word for word against spec repairs F2 and F4. F2 misses a worse result: after a failed recreate the next `install-net` run rebuilds the job through the existing creation path (net.py:89) with default arguments including `--enabled`, so a job that was off would be switched on, against source.md:183. F7: neither `wait` nor `unknown` launches anything, so MAJOR overstates it. F9: Task 16 never explicitly asks for the script or lock paths to be quoted. F11: the bigger problem was missed: Task 10 says every Orca call goes through its own policy, yet it reuses `bind_run` and `discover_project_run`, which run through other policies.
- Missed by the card: the disabled job switched on after a failed recreate; the Task 10 policy contradiction; Task 14 updates "five commands" at G11 line 13 only while the spec (source.md:222) also names line 5; spec repair F3 also covers the contract text and plan line 187 leaves it out; the claim "No gate-rule violation found" is not backed by a check of spec repair F8 (Tasks 2, 9 and 14 have no Covers line).
- Not re-read: the test_worker_contract, test_routing_refresh, G11 and catalogue lines the card lists as held.
