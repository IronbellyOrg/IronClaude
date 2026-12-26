f71b12df9008ca3980aaaa828abfd2fc24708d7d
family: block4-after-cutoff-overstated
defect form: a sentence of plan.md says without condition that a pull request created after the cutoff has no entry in Block 4, although `_pull_block` shows one unnumbered line when the creation time could not be read
command: grep -n -F -e 'created after the cutoff' -- .dev/eval-workspaces/exp-claim-preflight/plan.md
before:
200: (one hit, in the "Collection date" bullet: "while a pull request created after the cutoff has no entry in Block 4.")
coupled sites: none. No other line of plan.md states this rule; the "Block 4" bullet of part 8.4 (plan.md:335) does not mention the cutoff.
after:
(no hit; plan.md:200 now reads "while a pull request whose creation time was read and lies after the cutoff has no entry in Block 4.")
