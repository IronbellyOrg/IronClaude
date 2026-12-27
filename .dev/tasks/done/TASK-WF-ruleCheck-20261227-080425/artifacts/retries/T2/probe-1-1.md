8a3280b2e81ef221d242a59039cfc2822f5d6f91

## unchecked-total-counts
Defect form: a count read from a saved file is compared without a type and sign check.
Command: grep -nE 'by_model|running_totals|type\(|TypeError' .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py
Before: by_model hits at the row loop only; running_totals used only as a yes or no; no type check.
Coupled sites: expcost/savedsum.py checks reply counts already (type int, 0 or more).
after: unchecked-total-counts hit lines 32 36 48 49 
