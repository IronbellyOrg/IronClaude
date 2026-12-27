83ce48ba58114faf07a9e17b0467d01c69280320
family=looks-false-inverted, wrong-flag-reason
form: the plan file states the looks-false judgement or its reason against the plan's definition or the hook's message
search: grep -nE 'look|\| (yes|no) \||branch that' .dev/eval-workspaces/exp-proof-checks/hook_replay/PLAN.md
before: PLAN.md lines 7, 31, 33-48 (share 5 of 14; column inverted; line 43 reason)
coupled: PLAN.md "In plain words" risks line
after: share 9 of 14 on the risks line and the pilot line; column flipped; line 43 names the plain-push rule
