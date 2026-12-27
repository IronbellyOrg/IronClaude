ebeb00d3d250b9bf1a2ab04ede6984b1fd7f878d tree=a331c411708ac54169f0fe4615ffb0265073abab
F1.7 resolved
T4.AC1 to T4.AC13 met (citations as returned by the reviewer)
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:257 anchor="an argument of `sed` that has an `-i` option" chk=n,n,n,y family=write-forms fix=read a clustered short option holding i and --in-place as -i first=A1 origin=late: sed -Ei is not counted
F2.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:255 anchor="split into simple commands (review M1)" chk=n,n,n,y family=command-name fix=drop leading shell keywords and assignments first=A1 origin=late: a write after then, do or an assignment is missed
F2.3 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:274-275 anchor="not the index-only `restore --staged` without `--worktree`" chk=n,n,n,y family=git-index-only fix=read -S as --staged and -W as --worktree first=A1 origin=late: the short flags are misread
F2.4 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:256-258 anchor="Prefixes such as `of=` and `--target-directory=` are stripped from a word before it is read (review M4)" chk=n,n,n,y family=write-forms fix=strip the target flag for mv too first=A1 origin=late: mv --target-directory=suite is missed
F2.5 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:323-334 anchor="Any other such call is listed in the record under `refused_edits` (step, tool, path) and does not." chk=n,n,n,y family=refused-list fix=do not list writes already counted first=A1 origin=late: a write that happened is also listed as refused
F2.6 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:269 anchor="a path argument of `find` with `-delete`" chk=n,n,n,y family=write-forms fix=skip leading -H, -L, -P first=A1 origin=late: find -L suite -delete yields no path
F2.7 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:216 anchor=judge.py:216 chk=n,n,n,n family=substitution fix=name it in the stated limits first=A1 origin=late: a substitution inside a path is not seen
F2.8 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:303-304 anchor=judge.py:303 chk=n,n,n,n family=refused-path fix=cut a climbing relative path first=A2 origin=fix-induced: a relative path with .. keeps folder names
F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved
F2.5 resolved
F2.6 resolved
F2.9 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:267-273 anchor="the target folder of `cp -t` (its other arguments are sources)" chk=n,n,n,y family=write-forms fix=read clustered or attached -t and the spaced --target-directory as cp -t first=A1 origin=late: other spellings of cp -t are missed or voids a clean run
F2.10 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:221 anchor="split into simple commands (review M1)" chk=n,n,n,n family=command-name fix=add time to the keywords first=A1 origin=late: time rm is missed
F2.9 resolved
F2.11 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:271-273 anchor="the last argument of `cp` (redirects set aside)" chk=n,n,n,y family=write-forms fix=do not read t inside the value of -S as -t first=A2 origin=fix-induced: cp -Stmp a suite/x is missed
F2.12 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:258-260 anchor="an argument of `tee`, `rm`, `touch` or `truncate`" chk=n,n,n,n family=write-forms fix=strip -p after time first=A2 origin=fix-induced: time -p rm is missed
F2.11 resolved
F2.13 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:333 anchor="there a write in any simple command but the last counts too (review M4)" chk=n,n,n,y family=failed-command fix=a trailing closing word or bare redirect is not the last command first=A1 origin=late: after fi, done or } the real last write is counted as done
F2.14 sev=note trigger=none ac=T4.AC13 at=./artifacts/t4-test.md:8 anchor="`./artifacts/t4-test.md` holds the summary of" chk=n,n,n,n family=evidence fix=refresh the summary first=A2 origin=late: it holds the first run
F2.13 resolved
