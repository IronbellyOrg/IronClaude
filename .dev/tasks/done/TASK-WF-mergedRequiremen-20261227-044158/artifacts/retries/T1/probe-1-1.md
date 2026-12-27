a4953a948db31cd28b5d04982f83eb11e5483f94
family=omitted-rule
form: a rule of the Source sections absent from plan.md
search: grep -n -E "calibration|readers' settled label|where it differs" .dev/eval-workspaces/exp-readiness-verdict/plan.md
before: one hit for "readers' settled label"; none for "calibration"
coupled: plan.md "How B answers" and "Readers" bullets
after: fixed, see the next review
family=missing-term-row
form: a Terms entry with no mapping row
search: grep -n -E "^\| (A|B) " .dev/eval-workspaces/exp-readiness-verdict/plan.md
before: no hit
coupled: the mapping table
after: two hits
