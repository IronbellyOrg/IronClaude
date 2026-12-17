# Findings PR report (2026-11-26)

## Pull request
- URL: https://github.com/IronbellyOrg/IronClaude/pull/860 (base integration, head docs/issuecleanup-round2-findings, docs only, open, not merged). Opened with `gh pr create --repo IronbellyOrg/IronClaude` after running the /sc:pr-submit protocol steps by hand (preflight, head binding, poll, fix, reply, resolve, re-trigger); the monitor ran through one fix round.
- Commits: b45aa310f (537 files under .dev/issuecleanup/b) and 51bcc505def530e035cb30113ef7128a1cd7fda5 (fix of two review findings). The permalinks use 51bcc505.
- Nothing under .claude/ staged; nothing pushed to integration or master; no force-push; no worktree created.

## Public-repo scrub (hits generalized before committing)
- Private repository names `IronbellyOrg/Coder` (31 hits), `IronbellyOrg/IronOrchestrator` (13), `IronbellyOrg/run-evidence` (2), bare `IronOrchestrator` and `run-evidence`: replaced with `<private-repo>`.
- `IronbellyGroup` (private organization, about 20 hits in 16 files): replaced with `<private-org>`.
- Gateway address `192.168.133.101:4000` (b/7/scratch/i517.txt): replaced with `<gateway-host>`.
- No tokens, passwords, keys or email addresses found. Left as is: local paths under /home/coder (not secrets) and the generic phrase "Coder repo" (3 places).
- 32 files were edited; all JSON files still parse.

## Review outcome
- Codex: no findings on both heads (code review and security review).
- Augment round 1: 4 findings (2 medium, 2 low). The two medium ones were verified against the source and fixed in 51bcc505 (b/2/785 FR-26 versus row D8 wording; b/11/818 launch account discarded by generate.py), replied to and resolved.
- Augment round 2 (on the new head): no new findings. Two low findings stay open and are report only: b/2/786/findings.md line 56 (sweep allowlist wording) and b/12/qa.md line 14 ("17 open issues" versus a record of 16).
- CI checks: all pass at the time of writing.

## Issues commented (permalink comment; one each)
782 https://github.com/IronbellyOrg/IronClaude/issues/782#issuecomment-7183382237
783 https://github.com/IronbellyOrg/IronClaude/issues/783#issuecomment-7183382580
784 https://github.com/IronbellyOrg/IronClaude/issues/784#issuecomment-7183382888
785 https://github.com/IronbellyOrg/IronClaude/issues/785#issuecomment-7183386321
786 https://github.com/IronbellyOrg/IronClaude/issues/786#issuecomment-7183386650
787 https://github.com/IronbellyOrg/IronClaude/issues/787#issuecomment-7183386960
788 https://github.com/IronbellyOrg/IronClaude/issues/788#issuecomment-7183387249
789 https://github.com/IronbellyOrg/IronClaude/issues/789#issuecomment-7183387590
790 https://github.com/IronbellyOrg/IronClaude/issues/790#issuecomment-7183387885
791 https://github.com/IronbellyOrg/IronClaude/issues/791#issuecomment-7183388249
792 https://github.com/IronbellyOrg/IronClaude/issues/792#issuecomment-7183388548
793 https://github.com/IronbellyOrg/IronClaude/issues/793#issuecomment-7183388788
794 https://github.com/IronbellyOrg/IronClaude/issues/794#issuecomment-7183389022
795 https://github.com/IronbellyOrg/IronClaude/issues/795#issuecomment-7183389330
797 https://github.com/IronbellyOrg/IronClaude/issues/797#issuecomment-7183389697
799 https://github.com/IronbellyOrg/IronClaude/issues/799#issuecomment-7183390076
800 https://github.com/IronbellyOrg/IronClaude/issues/800#issuecomment-7183390360
801 https://github.com/IronbellyOrg/IronClaude/issues/801#issuecomment-7183390658
802 https://github.com/IronbellyOrg/IronClaude/issues/802#issuecomment-7183391076
807 https://github.com/IronbellyOrg/IronClaude/issues/807#issuecomment-7183391647
808 https://github.com/IronbellyOrg/IronClaude/issues/808#issuecomment-7183391936
812 https://github.com/IronbellyOrg/IronClaude/issues/812#issuecomment-7183392452
815 https://github.com/IronbellyOrg/IronClaude/issues/815#issuecomment-7183383189
816 https://github.com/IronbellyOrg/IronClaude/issues/816#issuecomment-7183383505
817 https://github.com/IronbellyOrg/IronClaude/issues/817#issuecomment-7183383980
818 https://github.com/IronbellyOrg/IronClaude/issues/818#issuecomment-7183384339
819 https://github.com/IronbellyOrg/IronClaude/issues/819#issuecomment-7183384698
820 https://github.com/IronbellyOrg/IronClaude/issues/820#issuecomment-7183385043
821 https://github.com/IronbellyOrg/IronClaude/issues/821#issuecomment-7183385309
822 https://github.com/IronbellyOrg/IronClaude/issues/822#issuecomment-7183385640
823 https://github.com/IronbellyOrg/IronClaude/issues/823#issuecomment-7183385984

Skipped (closed, nothing posted): 803, 805, 810, 811, 814.

## Notes
- The model running this session is not stated in my context, so I cannot confirm the Sonnet or Haiku only rule was met.
- The worktree was not deleted. The two earlier reports in .dev/status-reports/ remain untracked.
