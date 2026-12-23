7a4141fb9221a010dd764f9d131633321bd0afdf

## Family: plan-text-constraint

defect form: text added by this plan is a numbered line.

command:

```
grep -n -E -e '^[0-9]+\. \*\*(Cited check|Repair|Plan)|^[0-9]+\. Append' -- src/superclaude/skills/sc-implement-protocol/refs/commit-step.md
```

before:

```
36:3. Append the `run` line (flagged, or `commits.md` exists): next `run` number, `commit-tasks=on` or `off`, the curren
149:1. **Cited check**, for every named file before any repair: Grep the ledger and the other `.md` briefs, reviews, adv
150:2. **Repair** an uncited file under `<pkg>/artifacts/` by **Repair** in `refs/evidence.md` (`$start` is the start sh
151:3. Append `reason=bulky-evidence` and STOP `E-COMMIT-REFUSED reason=bulky-evidence` with the owner choices. A later 
```

coupled sites: the plugin copy; tests/skills/test_implement_commit_rules.py.
after:

```
149:- **Cited check**, for every named file before any repair: Grep the ledger and the other `.md` briefs, reviews, advi
150:- **Repair** an uncited file under `<pkg>/artifacts/` by **Repair** in `refs/evidence.md` (`$start` is the start sha
151:- Append `reason=bulky-evidence` and STOP `E-COMMIT-REFUSED reason=bulky-evidence` with the owner choices. A later f
```
