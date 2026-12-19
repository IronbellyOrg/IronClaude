# Correction to candidate-fixes.md

candidate-fixes.md writes F-D2 as "`>` becomes `>=`". That text is wrong for bash: `[[ "a" >= "b" ]]` is a syntax error (tier2-observation-tie-rule.md). The valid, observed form is `[[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]`, at settle.sh:387 only (reopen_guard); settle.sh:360 (scan_marker) keeps its strict `>`. REPORT.md, Proposed Fix, carries the corrected form and governs.
