start=52fb3b61b3a204d6ebe1ddf05b3f83d69fb914d9

## priority-check-loses-existing-value
Defect: the early return for a missing option loses an existing Project Priority value, so the agreement row can falsely show n/a and agree.
Command: grep -n -F -e 'priority_seen["project"]' -e 'option_id is None' src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
Before: option_id is None at 1202, priority_seen["project"] = item.priority at 1205, read-back assignment at 1217.
Coupled sites: field existence branch, option lookup and early return; priority_check reads the dictionary at 1238.

## call-budget-undercounted
Defect: the one-line budget estimate treats paginated Project reads as single requests.
Command: grep -n -E 'PAGE_CAP|range\(ctx.membership_reads\)|read_live\(|locate_item\(' src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
Before: PAGE_CAP=5 at 153; read_project_items at 974; locate_item at 1078 (membership loop at 1083); read_live at 1123; reads at 1164,1190,1213,1302,1327,1367; pipeline verification at 1327 uses max_pages=1, other reads allow 5.
Coupled sites: ./artifacts/t16-calls.txt:1; MAX_CALLS=30 runner remains unchanged. Task 16 explicitly says to report an over-budget count rather than raise the constant; its acceptance bullet additionally asks for <=30. Record the distinction between required calls and transmitted calls instead of claiming a successful worst-case <=30.
