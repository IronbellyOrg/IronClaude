c079273fff3c9d5be88199c1d7e171b6c74e1417 tree=8afee7b118c380adde5f5d67acf9c7a9e99c2443
AC marks: T7.AC1 met (test_transcripts.py:42-137); T7.AC2 met (test_transcripts.py:160); T7.AC3 unmet (transcript-coverage.json:12) finding F1.1
F1.1 sev=blocking trigger=B1 ac=T7.AC3 at=.dev/estimation/tools/transcripts.py:96 anchor="the number of transcript files and of subagent files" chk=y,n,n,n family=transcript-glob-dotfiles fix=exclude names starting with "." from both transcript globs, rerun the scan and refresh t7-first-run.txt and t7-coverage.json first=A1 origin=new: the glob also matches 5 macOS AppleDouble files (._*.jsonl), so transcript_files 316 overstates the real 311
F1.1 resolved
