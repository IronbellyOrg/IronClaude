# Findings PR report (2026-11-26)

## PR
- URL: https://github.com/IronbellyOrg/IronClaude/pull/861 (base integration, head docs/issuecleanup-findings-20261126, docs only, 795 files)
- Opened with the /sc:pr-submit protocol at monitor 3 (the slash command loaded its skill; I ran the steps by hand, without the run-log file or helper agents because the task forbade starting agents). URL starts with https://github.com/IronbellyOrg/IronClaude/pull/.
- Commits: d7aff7085 (findings), 92a996f76 (client project names generalized), 58de9a6e6 (client organization name generalized). Final head 58de9a6e611a3cc59043c90a0930602436738551.
- Not merged, no force-push, nothing pushed to integration or master. Merge guard: PR was held as a draft during each of the two fix cycles and is ready again.

## Review outcome (final head 58de9a6e6)
- Codex code review: clean on every head. Codex security review: no issues (reviewed 92a996f76 and 58de9a6e6).
- Augment: round 1 found one high finding (private client project names in the issue 354 snapshot); fixed in 92a996f76, thread replied and resolved. Round 2 found one high finding (a client organization link and project description still in the same record); fixed in 58de9a6e6, replied and resolved. Final re-review: clean. Both threads resolved.
- CI: all 6 checks passed on the final head; PR mergeable.
- Rounds used: 2 of 2.

## Sensitive-content scan before commit (repo is public)
Searched all 795 files for: IPv4 addresses, tokens and keys, password or secret assignments, email addresses, bearer headers, private hostnames, and names of the private IronbellyOrg and IronbellyGroup repositories (list from gh).
- Found, kept: 127.0.0.1 loopback addresses (fixtures and Orca flags), /home/coder paths (382 files), /opt/aidev/orca path (3 files), ClickUp task links in a test fixture. None are secrets.
- Generalized in 30 files before the first commit: IronFlow, Ironeye, Ironbrain, orchestrator-sandbox, GFxAI, IronbellyGroup (test fixture org), IronbellyOrg/Coder and Coder#N references. Placeholders: PrivateRepoA to F, ExampleOrg.
- Generalized after review findings (my first scan missed client repos because they are not in the org's private list): two private client project repository names, one private client commit id, a client GitHub organization name and a project description, in .dev/issuecleanup/g1/354/issue-snapshot.json, g1/354/concurrency-snapshot.json, and g4/648 (findings.md, analyze/analyze-report.md, issue-648.json, parent-link.json). Placeholders: PrivateProjectA, PrivateProjectB, PrivateOrg.
- Left as is: the bare word "Coder" (the workspace platform and a template name, used in 80 files).
- Caveat: the first commit d7aff7085 stays reachable on GitHub by its SHA and still holds the client names in those files. The 98 issue comments below link to d7aff7085, so their permalinks open those older file versions (the names are only in the 354 and 648 records, which are closed issues with no comment). If that matters, the owner should decide whether to squash or rewrite the branch; I did not force-push.

## Issue comments posted (98), one per open issue
Folder 555 existed twice (g2 stub and g6 full); the comment links the g6 folder. Comment text: "The full findings file for this issue is at <permalink>/findings.md. It is part of PR 861."
Skipped, already closed (no comment): #387 #421 #450 #470 #501 #523 #546 #557 #566 #567 #568 #569 #600 #648 #665 #675 #710 #723 

| Issue | Comment URL |
|---|---|
| #289 | https://github.com/IronbellyOrg/IronClaude/issues/289#issuecomment-7183199672 |
| #290 | https://github.com/IronbellyOrg/IronClaude/issues/290#issuecomment-7183200114 |
| #313 | https://github.com/IronbellyOrg/IronClaude/issues/313#issuecomment-7183200598 |
| #322 | https://github.com/IronbellyOrg/IronClaude/issues/322#issuecomment-7183201126 |
| #326 | https://github.com/IronbellyOrg/IronClaude/issues/326#issuecomment-7183201664 |
| #333 | https://github.com/IronbellyOrg/IronClaude/issues/333#issuecomment-7183202162 |
| #339 | https://github.com/IronbellyOrg/IronClaude/issues/339#issuecomment-7183202693 |
| #352 | https://github.com/IronbellyOrg/IronClaude/issues/352#issuecomment-7183203189 |
| #354 | https://github.com/IronbellyOrg/IronClaude/issues/354#issuecomment-7183203686 |
| #362 | https://github.com/IronbellyOrg/IronClaude/issues/362#issuecomment-7183204254 |
| #376 | https://github.com/IronbellyOrg/IronClaude/issues/376#issuecomment-7183204820 |
| #379 | https://github.com/IronbellyOrg/IronClaude/issues/379#issuecomment-7183205312 |
| #393 | https://github.com/IronbellyOrg/IronClaude/issues/393#issuecomment-7183205801 |
| #409 | https://github.com/IronbellyOrg/IronClaude/issues/409#issuecomment-7183206291 |
| #423 | https://github.com/IronbellyOrg/IronClaude/issues/423#issuecomment-7183206879 |
| #429 | https://github.com/IronbellyOrg/IronClaude/issues/429#issuecomment-7183207369 |
| #442 | https://github.com/IronbellyOrg/IronClaude/issues/442#issuecomment-7183207866 |
| #446 | https://github.com/IronbellyOrg/IronClaude/issues/446#issuecomment-7183208379 |
| #468 | https://github.com/IronbellyOrg/IronClaude/issues/468#issuecomment-7183208870 |
| #487 | https://github.com/IronbellyOrg/IronClaude/issues/487#issuecomment-7183209314 |
| #489 | https://github.com/IronbellyOrg/IronClaude/issues/489#issuecomment-7183209813 |
| #517 | https://github.com/IronbellyOrg/IronClaude/issues/517#issuecomment-7183210276 |
| #520 | https://github.com/IronbellyOrg/IronClaude/issues/520#issuecomment-7183210789 |
| #531 | https://github.com/IronbellyOrg/IronClaude/issues/531#issuecomment-7183211324 |
| #534 | https://github.com/IronbellyOrg/IronClaude/issues/534#issuecomment-7183211803 |
| #540 | https://github.com/IronbellyOrg/IronClaude/issues/540#issuecomment-7183212300 |
| #549 | https://github.com/IronbellyOrg/IronClaude/issues/549#issuecomment-7183212870 |
| #550 | https://github.com/IronbellyOrg/IronClaude/issues/550#issuecomment-7183213506 |
| #552 | https://github.com/IronbellyOrg/IronClaude/issues/552#issuecomment-7183213990 |
| #553 | https://github.com/IronbellyOrg/IronClaude/issues/553#issuecomment-7183214475 |
| #556 | https://github.com/IronbellyOrg/IronClaude/issues/556#issuecomment-7183214963 |
| #560 | https://github.com/IronbellyOrg/IronClaude/issues/560#issuecomment-7183215453 |
| #561 | https://github.com/IronbellyOrg/IronClaude/issues/561#issuecomment-7183216028 |
| #562 | https://github.com/IronbellyOrg/IronClaude/issues/562#issuecomment-7183216540 |
| #563 | https://github.com/IronbellyOrg/IronClaude/issues/563#issuecomment-7183217005 |
| #564 | https://github.com/IronbellyOrg/IronClaude/issues/564#issuecomment-7183217460 |
| #565 | https://github.com/IronbellyOrg/IronClaude/issues/565#issuecomment-7183217968 |
| #571 | https://github.com/IronbellyOrg/IronClaude/issues/571#issuecomment-7183218529 |
| #572 | https://github.com/IronbellyOrg/IronClaude/issues/572#issuecomment-7183219024 |
| #590 | https://github.com/IronbellyOrg/IronClaude/issues/590#issuecomment-7183219548 |
| #599 | https://github.com/IronbellyOrg/IronClaude/issues/599#issuecomment-7183220111 |
| #601 | https://github.com/IronbellyOrg/IronClaude/issues/601#issuecomment-7183220621 |
| #602 | https://github.com/IronbellyOrg/IronClaude/issues/602#issuecomment-7183221135 |
| #603 | https://github.com/IronbellyOrg/IronClaude/issues/603#issuecomment-7183221690 |
| #604 | https://github.com/IronbellyOrg/IronClaude/issues/604#issuecomment-7183222406 |
| #609 | https://github.com/IronbellyOrg/IronClaude/issues/609#issuecomment-7183222948 |
| #610 | https://github.com/IronbellyOrg/IronClaude/issues/610#issuecomment-7183223512 |
| #611 | https://github.com/IronbellyOrg/IronClaude/issues/611#issuecomment-7183224020 |
| #612 | https://github.com/IronbellyOrg/IronClaude/issues/612#issuecomment-7183224516 |
| #618 | https://github.com/IronbellyOrg/IronClaude/issues/618#issuecomment-7183224989 |
| #672 | https://github.com/IronbellyOrg/IronClaude/issues/672#issuecomment-7183225494 |
| #674 | https://github.com/IronbellyOrg/IronClaude/issues/674#issuecomment-7183225992 |
| #676 | https://github.com/IronbellyOrg/IronClaude/issues/676#issuecomment-7183226493 |
| #678 | https://github.com/IronbellyOrg/IronClaude/issues/678#issuecomment-7183226976 |
| #692 | https://github.com/IronbellyOrg/IronClaude/issues/692#issuecomment-7183227436 |
| #695 | https://github.com/IronbellyOrg/IronClaude/issues/695#issuecomment-7183227895 |
| #698 | https://github.com/IronbellyOrg/IronClaude/issues/698#issuecomment-7183228328 |
| #699 | https://github.com/IronbellyOrg/IronClaude/issues/699#issuecomment-7183228831 |
| #702 | https://github.com/IronbellyOrg/IronClaude/issues/702#issuecomment-7183229275 |
| #703 | https://github.com/IronbellyOrg/IronClaude/issues/703#issuecomment-7183229787 |
| #706 | https://github.com/IronbellyOrg/IronClaude/issues/706#issuecomment-7183230319 |
| #716 | https://github.com/IronbellyOrg/IronClaude/issues/716#issuecomment-7183230811 |
| #717 | https://github.com/IronbellyOrg/IronClaude/issues/717#issuecomment-7183231388 |
| #718 | https://github.com/IronbellyOrg/IronClaude/issues/718#issuecomment-7183231967 |
| #719 | https://github.com/IronbellyOrg/IronClaude/issues/719#issuecomment-7183232434 |
| #720 | https://github.com/IronbellyOrg/IronClaude/issues/720#issuecomment-7183232909 |
| #721 | https://github.com/IronbellyOrg/IronClaude/issues/721#issuecomment-7183233409 |
| #722 | https://github.com/IronbellyOrg/IronClaude/issues/722#issuecomment-7183233899 |
| #725 | https://github.com/IronbellyOrg/IronClaude/issues/725#issuecomment-7183234380 |
| #726 | https://github.com/IronbellyOrg/IronClaude/issues/726#issuecomment-7183234881 |
| #727 | https://github.com/IronbellyOrg/IronClaude/issues/727#issuecomment-7183235363 |
| #731 | https://github.com/IronbellyOrg/IronClaude/issues/731#issuecomment-7183235856 |
| #733 | https://github.com/IronbellyOrg/IronClaude/issues/733#issuecomment-7183236314 |
| #734 | https://github.com/IronbellyOrg/IronClaude/issues/734#issuecomment-7183236816 |
| #753 | https://github.com/IronbellyOrg/IronClaude/issues/753#issuecomment-7183237285 |
| #465 | https://github.com/IronbellyOrg/IronClaude/issues/465#issuecomment-7183237714 |
| #555 | https://github.com/IronbellyOrg/IronClaude/issues/555#issuecomment-7183238193 |
| #755 | https://github.com/IronbellyOrg/IronClaude/issues/755#issuecomment-7183238714 |
| #757 | https://github.com/IronbellyOrg/IronClaude/issues/757#issuecomment-7183239280 |
| #758 | https://github.com/IronbellyOrg/IronClaude/issues/758#issuecomment-7183239715 |
| #761 | https://github.com/IronbellyOrg/IronClaude/issues/761#issuecomment-7183240154 |
| #765 | https://github.com/IronbellyOrg/IronClaude/issues/765#issuecomment-7183240704 |
| #766 | https://github.com/IronbellyOrg/IronClaude/issues/766#issuecomment-7183241226 |
| #767 | https://github.com/IronbellyOrg/IronClaude/issues/767#issuecomment-7183241774 |
| #769 | https://github.com/IronbellyOrg/IronClaude/issues/769#issuecomment-7183242262 |
| #770 | https://github.com/IronbellyOrg/IronClaude/issues/770#issuecomment-7183242790 |
| #771 | https://github.com/IronbellyOrg/IronClaude/issues/771#issuecomment-7183243354 |
| #772 | https://github.com/IronbellyOrg/IronClaude/issues/772#issuecomment-7183243879 |
| #773 | https://github.com/IronbellyOrg/IronClaude/issues/773#issuecomment-7183244447 |
| #774 | https://github.com/IronbellyOrg/IronClaude/issues/774#issuecomment-7183244983 |
| #775 | https://github.com/IronbellyOrg/IronClaude/issues/775#issuecomment-7183245530 |
| #776 | https://github.com/IronbellyOrg/IronClaude/issues/776#issuecomment-7183246065 |
| #777 | https://github.com/IronbellyOrg/IronClaude/issues/777#issuecomment-7183246573 |
| #779 | https://github.com/IronbellyOrg/IronClaude/issues/779#issuecomment-7183247037 |
| #780 | https://github.com/IronbellyOrg/IronClaude/issues/780#issuecomment-7183247518 |
| #781 | https://github.com/IronbellyOrg/IronClaude/issues/781#issuecomment-7183248008 |
| #825 | https://github.com/IronbellyOrg/IronClaude/issues/825#issuecomment-7183248517 |
| #826 | https://github.com/IronbellyOrg/IronClaude/issues/826#issuecomment-7183249002 |

## Not done / unverified
- No run-log (monitor-run-861.jsonl) was written; state was tracked by hand.
- Evidence-validator and /sc:troubleshoot were not spawned (the task forbade starting agents); I verified each finding by reading the files myself.
- This report file itself is untracked and not committed.
