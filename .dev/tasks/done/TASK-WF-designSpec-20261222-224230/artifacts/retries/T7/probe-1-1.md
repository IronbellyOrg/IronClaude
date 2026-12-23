321b96347c6448b2d972ef55e135756c62eb61e7
family conflict-match-unavailable
defect form: a conflicting key is skipped but the issue's match is not marked unavailable
command: grep -n -E 'conflicts|conflict_issues' src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
before-output (4fecfcaaa33d4fc1c0ec41227c8c0211aefc2385):
487:        self.conflicts: list[tuple[int, int]] = []
636:            result.conflicts.append(key)
700:            conflict=len(result.conflicts),
717:    for issue, pr in result.conflicts:
coupled sites: scan, ScanResult, cmd_find, test_two_different_trusted_payloads_for_one_key_are_a_conflict
after:
family permission-404
defect form: a non-zero permission lookup is read as a 404 and cached as untrusted
command: grep -n -E 'HTTP 404' src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
before-output (4fecfcaaa33d4fc1c0ec41227c8c0211aefc2385):
512:    elif code != 0 and "HTTP 404" in err:
591:    elif code == 0 and out.strip() == "false" or (code != 0 and "HTTP 404" in err):
coupled sites: is_trusted and test_the_trust_filter_needs_the_association_and_the_permission (check_state has its own 404 rule for a missing PR)
after:
487:        self.conflicts: list[tuple[int, int]] = []
490:        self.unavailable_issues: set[int] = set()
637:            result.conflicts.append(key)
638:            result.unavailable_issues.add(key[0])
641:    candidates = [c for c in candidates if c["issue"] not in result.unavailable_issues]
703:            conflict=len(result.conflicts),
704:            unavailable_issues=len(result.unavailable_issues),
721:    for issue, pr in result.conflicts:
after (permission):
592:    elif code == 0 and out.strip() == "false" or (code != 0 and "HTTP 404" in err):
