ebeb00d3d250b9bf1a2ab04ede6984b1fd7f878d

## refused-path
- defect form: a refused path is stored as written instead of relative to the job folder
- search: grep -n -F "_shown" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:295, judge.py:330
- coupled: refused_edits in the record; the same-bytes rule of the record
