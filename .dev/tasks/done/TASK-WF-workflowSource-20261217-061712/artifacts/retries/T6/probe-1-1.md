18e842ec231cfd30178415609637df0e6b393ef7
family skill-edit-scope
defect form: SKILL.md text added outside the five places Task 6 names
command: grep -n -F -e "in `DONE` too" -e "ask the go first" -e "asks the go again" -e "no issue is closed" -e "On `TAGGED` or `DONE`" -e "not on `TAGGED` or `DONE`" -- src/superclaude/skills/sc-release-protocol/SKILL.md
before:
15:A rerun always starts at wave 1; the word of `state` says what is left. The go is asked again after every r
21:| `MERGED` | wave 4 with the resumed go (the run asks the go again; a decline of the tag ends `partial`, se
23:| `DONE` | wave 6, after the `gh release view` line of wave 4 (if the release is missing, wave 4's `gh rele
46:6. **Report.** Skipped after a declined tag (the parent issue stays open). Read the parent issue (`gh issue
76:The title is free text from the notes or from a tag message, so it is never typed into a command line: show
82:Only that reply counts. A reply relayed by the orchestrator counts only when it quotes the person's own go 
99:- No answer, or a decline, in `DONE`: the run ends `stopped`, nothing is posted and no issue is closed; `ne
coupled sites: none; the tail at line 15 is not quoted by any test or other line
after:
21:| `MERGED` | wave 4 with the resumed go (the run asks the
23:| `DONE` | wave 6, after the `gh release view` line of wa
46:6. **Report.** Skipped after a declined tag (the parent i
76:The title is free text from the notes or from a tag messa
82:Only that reply counts. A reply relayed by the orchestrat
99:- No answer, or a decline, in `DONE`: the run ends `stopp
