f142ffd77d0c5341a247283d5de400406dbfc0bc
family skip-reason-attribution
defect form: a sentence credits a pull request with changes that git blame at the pin puts on another pull request's commit
command: grep -n -F -e 'PR #944 (S-243) added' -e 'adds the five exit-0 skip reasons' -e 'five skip reasons' -- .dev/issues/761/gap-coverage-761.draft.md
before: 546,555,614,1638,1645,1654,1687,1722, (draft lines before the fix)
coupled sites: the T12 feed records for draft lines 1638, 1645, 1654, 1687 and 1722, the S-253 note (line 280, counts only, not attributed) and the T12 line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
after: 1638,1654,1687,1722, (lines now crediting four reasons to PR 944 and one to PR 946)
