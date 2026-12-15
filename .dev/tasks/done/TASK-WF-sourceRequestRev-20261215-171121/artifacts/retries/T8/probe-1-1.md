807778a32e7b629a52b62ca274c8dbc53ec7d5a5
# Family probe for review r1-1 (family owner-text-render)

defect form: a ref sentence says a bare issue or pull request number fails a build or a check, while the build rewrites it first
command: `grep -rn -i -e "bare number" -e "bare issue number" src/superclaude/skills/sc-iteration-plan-protocol/refs/*.md`
before-output: refs/map.md line 18 only (the sentence in the reviewed tree); other refs: see the output of the same command after the fix
coupled sites: refs/map.md MAP-19 row ("every issue and pull request named as repository, number and title"); no other ref states the failure
after: map.md says the build cleans the text and then refuses what still breaks a rule, and that MAP-19 repeats the test on the files as they stand
