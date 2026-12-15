<!-- stub: copy the block below into a new file in the private folder $WORK (never into the checkout) and replace every {{SLOT}} with its value. The first line of the file must be the RESULT line in exactly this form, with the full 40-hex live staging head, or `record.sh result` refuses it as bad_form. Keep one cmd line for each command you ran, and one FINDING line for each finding (none for a clean PASS: delete that line). A FAIL needs at least one Blocking finding, a Blocking finding names its basis (Decision, Missing or Safety), and a PASS has none. The step ref has no colon. Never write an environment value or a token in the file. -->

```
RESULT {{ROW}} {{HEAD}} {{VERDICT}}
who: {{WHO_RAN_IT}}, {{WHERE}}
cmd: {{COMMAND}} (exit {{EXIT_CODE}}) output: {{PATH_OR_LINK}}
FINDING {{GRADE}} {{BASIS}} {{STEP_REF}}: {{ONE_LINE}}
```
