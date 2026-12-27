ebeb00d3d250b9bf1a2ab04ede6984b1fd7f878d

## write-forms, command-name, git-index-only
- defect form: a spelling of a listed write form is not recognised (clustered sed flags, mv target flag, find leading flags, git short flags, words before the command name)
- search: grep -n -F "name ==" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:255 to 278, all inside _written
- coupled: _call_edits reads _written twice

## refused-list
- defect form: one write is counted as an edit and also listed as refused
- search: grep -n -F "refused" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:310 to 334
- coupled: refused_edits in the record
