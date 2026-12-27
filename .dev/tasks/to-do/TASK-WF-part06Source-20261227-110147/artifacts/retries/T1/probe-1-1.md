84596de4c3da8a76f873985c56049c9e796c8e02
family path-refusal: grep -n -E "def (unlinked|place|drop|take)|is_absolute" .dev/eval-workspaces/exp-subtract-first/score.py ; before: unlinked only, no host read, write or delete helper
after: def unlinked (with is_absolute), take, place, drop, fresh in score.py
