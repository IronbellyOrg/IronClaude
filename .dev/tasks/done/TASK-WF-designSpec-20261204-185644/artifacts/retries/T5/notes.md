2d8590062660503c75b58ee987e940d5ca442ef4
A1 r1-1 F1.1 note src/superclaude/cli/estimate/estimate_table.py:54 ac=T5.AC1 n,n,n,n the helper _constants_span returns only the line span, not the block text; its one caller builds the text from the span, so the result is the same (form only)
A1 r1-1 F1.2 note src/superclaude/cli/estimate/estimate_table.py:91 ac=scope n,n,n,n the EstimateTableError raised inside the except block has no `from exc`; the lint rule B904 is not enabled and the message already carries the original error
