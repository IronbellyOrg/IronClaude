08d760979cd8e07215941a5aa211fa0d3218c3e6
family=verdict-list form: a changed verdict missing from the notes list
search: grep -n -E "Refused now|Every change" ./artifacts/t3-pr-notes.md
before: only login commands and mentions of them are listed
coupled: the known notes on brace-built words (same file)
family=unbacked-timing form: a measured number in the notes with no evidence file
search: grep -n -E "seconds|letters" ./artifacts/t3-pr-notes.md
before: the 5 second statement names no file
coupled: the busy-machine paragraph that names t2-speed-compare.md (same file)
after: a line lists the refused commands that run no login command; the brace note is narrowed
after: the slowness statement names ./artifacts/t3-slow-word.md and says which figure is unsaved; the busy-machine paragraph says the comparison was a separate run
