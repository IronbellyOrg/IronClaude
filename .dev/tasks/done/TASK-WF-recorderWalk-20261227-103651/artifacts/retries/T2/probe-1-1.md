484cb6c5a665896288a71e4fec6aaa939cb7ae7d

## spent-without-verdict
Defect form: an error after the scoring mark leaves no verdict file.
Command: grep -nE 'sha256\(|write_text|open\(' .dev/eval-workspaces/exp-cost-recording/expcost/verdict.py
Before: the report is written with write_text after the mark; the second check calls sha256 without a catch.
Coupled sites: _differences, score.
after: hit lines 39 52 53 56 65 155 161 
