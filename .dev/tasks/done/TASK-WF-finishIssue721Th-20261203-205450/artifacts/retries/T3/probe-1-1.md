50f3d11e7e309714fd0e0521db96c67601811eb4

## family T3-evidence-false-claim (covers F1.1 of review r1-1)

- Defect form: a statement in the evidence file about `input_snapshot` or about what the plan requires that contradicts the plan text or the manifest.
- Search command: `grep -n -i -E "plan does not require|input_snapshot" .dev/estimation/evidence/dataset-rebuild-20261203.md`
- Before-output: line 49 held "(the plan does not require this)"; lines 99 and 115 are the script text and the printed manifest field and are true.
- Coupled sites: none; the evidence file is the only file with the statement (the script, the manifest and the plan were read and say the same: the script passes input_snapshot, the manifest holds it).
- after: (hit lines of the same command after the fix)
  after: 49:New snapshot: `941292874988` (`.dev/estimation/dataset/941292874988/`, with `.dev/estimation/local/941292874988/`, git-ignored). Its manifest names `4af79006
  after: 99:        input_snapshot=FIRST,
  after: 115:snapshot 941292874988 input_snapshot 4af79006e845
