35f9db540f9e60ab84e27e28df2719183caae63f
family: pass-rule
defect form: the PASS row and the inconclusive row of section 6 do not use the minimum detectable effect that the plan's definition of PASS names
command: grep -n -e "minimum detectable" -- .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
before: see the after-section below for the line list; before the fix the lines were section 5 (the derivation) and section 6 row 4 only, none in row 3
coupled sites: section 5 sentence "which is why the rule below is a non-inferiority rule"; section 6 row 3 text "each difference is about 0 or better"; section 6 row 4
after: filled in after the fix
after: 54:**Derived 66:3. **PASS 67:4. **inco  (rows 3 and 4 of section 6 now carry the condition; the script's label() applies it)
