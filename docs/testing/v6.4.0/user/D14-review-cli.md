# E2E Test Guide, `superclaude review` (the review-loop helper commands) (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). New guide: no earlier guide covered this command group (it was listed as a gap in `docs/testing/master-51f0c9a1/post-release-report.md`). Written from the S5 scan spec `D14-review-cli` and re-derived from the live source at the tag: every expected result below is the output of a real run at the tag unless a step says `UNVERIFIED`.

- **Capability:** `superclaude review` holds the deterministic helpers that the document-review loops (`/sc:spec-panel`, `/sc:spec-panel-stoprule`, `/sc:reflect`, `/sc:workflow` plan review) call between model steps. The helpers resolve which reviewer models sit on a panel (`panel`), merge reviewer reports into a finding ledger and decide PASS, REVISE or ESCALATE (`merge`, `ledger`), run mechanical checks on edited lines (`fixcheck`), scan rows for destructive or secret words (`safety-scan`), record run state (`manifest`), cluster and cite-check reviewer cards (`cluster`, `verify-citations`) and write review telemetry (`telemetry`). None of them calls a model, the network, GitHub or Orca.
- **Audience:** end user / operator (a person who wants to check the review helpers by hand)
- **Source of truth (all paths at the tag, `src/superclaude/cli/review/`):** `__init__.py:19-38` (one loop over eleven module names, `lint_cmd` and `estimate_cmd` among them, that skips any module that is absent; nine are present, so nine leaves are registered); `panel_cmd.py` and `panel.py` (`resolve`, `validate`; unknown template `panel.py:443`; unknown environment `panel.py:606`); `data/review-tiers.default.json` (version `1.4.0`) and `data/review-panel.live7.json`; `merge_cmd.py:36-42,64-70` (`--round` "1 to 4", `--cap` default 4); `ledger.py:63,119-122,140-153` (cap 4, decision rule, round-order and cap errors); `ledger_cmd.py:13,74-109,112-137` (`revise`, `defer`, `verdict`, `capture`); `fixcheck.py:86-169` and `fixcheck_cmd.py`; `safety_cmd.py:24-44` and `safety_route.py`; `manifest_cmd.py:89-289`; `telemetry_cmd.py`, `telemetry.py:339-346`; `cluster_cmd.py:140`, `verify_cmd.py:80`; `superclaude review --help` and the `--help` of each leaf.
- **Est. time:** 15 minutes for Steps 1 to 6 (read-only), 15 more for Steps 7 to 12 (writes only under `/tmp/d14`). No step needs Claude, GitHub, Orca or a paid model.

## Which steps need what

| Tag | Meaning |
|---|---|
| `[FREE]` | Read-only. Writes nothing. |
| `[LOCAL-WRITE]` | Writes only under `/tmp/d14`. No network, no model. |
| `UNVERIFIED` | Not run by the guide author; the reason is stated. |

## What changed at 6.4.0 that this guide checks

- The review cap went from 3 reviews to **4 reviews (3 fix cycles)**: a fresh ledger carries `cap_reviews: 4`, the merged report header reads `review: N of 4`, `review merge --round` says `Review number (1 to 4)`, and a fifth merge is refused with `the review cap is 4 reviews and the loop has escalated` (`ledger.py:63,140-153`; `merge_cmd.py:36-42,64-70`; the `git diff` between 51f0c9a1 and the tag shows the 3 to 4 change in those lines). Steps 8 and 9.
- The tier file is version `1.4.0` and the `tier4` list gains `muse-ember-1.1` (Step 5).

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`.
- `jq` and `cmp` on your `PATH`. A bash shell. `/tmp/d14` does not exist (`[ ! -e /tmp/d14 ] && echo OK` prints `OK`). Every file this guide creates is under `/tmp/d14`.
- Nothing here reads or writes your home folder. If you want that guaranteed, put `HOME=$(mktemp -d)` in front of each `superclaude` command (the guide author ran every step in a throwaway home).
- **Pass `--env anthropic-only` to `panel resolve` as the steps do.** Without `--env` the command uses `$SUPERCLAUDE_REVIEW_ENV`, else `gateway` (`superclaude review panel resolve --help`, `--env`). Claude only is an explicit choice, so these steps name it. The default reaches reflect's pre-work check and the document review loop, not reflect's post-work check or `superclaude reflect run`.
- `PKG`, the folder that holds the installed `superclaude` package, is needed in Steps 5 and 6. For a pipx or venv install the first line of the `superclaude` script names its interpreter:

  ```bash
  PKG=$("$(head -1 "$(command -v superclaude)" | sed 's/^#!//')" -I -c 'import superclaude,os;print(os.path.dirname(superclaude.__file__))'); echo "$PKG"
  ```

  It prints a folder that ends in `/superclaude` and holds `cli/review/data/review-tiers.default.json` (check with `ls "$PKG/cli/review/data"`). If your `superclaude` is not a script with a `#!` line, find the folder by hand.

## What you're verifying

- `superclaude review` lists exactly nine commands; four of them are groups with leaves (`ledger`, `manifest`, `panel`, `telemetry`).
- `panel resolve` is deterministic: the same template, environment and run id give identical bytes.
- `merge` plus `ledger verdict` turn reviewer reports into the exit codes `0` (PASS), `10` (REVISE) and `11` (ESCALATE), and the fourth review is the last one.
- `fixcheck`, `safety-scan` and `manifest` print the lines and exit codes below.

---

## Steps

### Tier A: free checks (read-only)

#### Step 1, Version and the nine commands `[FREE]`

**Do:**

```bash
cd /tmp
superclaude --version
superclaude review --help | sed -n '/^Commands:/,$p' | awk '{print $1}' | paste -sd' ' -
```

**Expected result:**

```text
SuperClaude, version 6.4.0
Commands: cluster fixcheck ledger manifest merge panel safety-scan telemetry verify-citations
```

(source: real run at the tag; registration `__init__.py:19-38`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2, The leaves of the four groups `[FREE]`

**Do:**

```bash
cd /tmp
for g in ledger manifest panel telemetry; do echo "$g: $(superclaude review $g --help | sed -n '/^Commands:/,$p' | awk 'NR>1{print $1}' | paste -sd' ' -)"; done
```

**Expected result:**

```text
ledger: capture defer revise verdict
manifest: advance init validate
panel: resolve validate
telemetry: append load taskvars
```

`cluster`, `fixcheck`, `merge`, `safety-scan` and `verify-citations` are single commands with no leaves. (source: real run at the tag; `ledger_cmd.py:31-137`, `manifest_cmd.py:84-289`, `panel_cmd.py`, `telemetry_cmd.py`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3, `panel resolve` prints the live7 panel, twice with identical bytes `[LOCAL-WRITE]`

**Do:**

```bash
mkdir -p /tmp/d14 && cd /tmp/d14
superclaude review panel resolve --template @live7 --run-id d14 --env anthropic-only > a.json; echo "exit=$?"
superclaude review panel resolve --template @live7 --run-id d14 --env anthropic-only > b.json; cmp a.json b.json && echo "identical"
jq -c '{schema,environment,review_kind,ids:[.reviewers[].reviewer_id]}' a.json
jq -c '.reviewers[0]' a.json
jq -r '.reviewers[]|[.reviewer_id,.tier,.model,.launch]|@tsv' a.json
jq -r '[.template_id,.template_version,.tiers_version]|@tsv' a.json
```

**Expected result:**

```text
exit=0
identical
{"schema":"review-panel-resolution/1","environment":"anthropic-only","review_kind":"first","ids":["t1b-1","t2-1","t2b-1","t3-1","t3-2","t4-1","t4-2"]}
{"alias":"claude-gw-tier1b[1m]","fallback_depth":0,"fallbacks":[],"launch":"sonnet","model":"claude-sonnet-5-5","model_name":"Claude Sonnet 5.5","reviewer_id":"t1b-1","seed":null,"slot_id":"t1b","stand_in":false,"strategy":"fixed","tier":"tier1b"}
t1b-1	tier1b	claude-sonnet-5-5	sonnet
t2-1	tier2	claude-haiku-5-5	haiku
t2b-1	tier2b	claude-haiku-5-5	haiku
t3-1	tier3	claude-haiku-5-5	haiku
t3-2	tier3	claude-haiku-5-5	haiku
t4-1	tier4	claude-haiku-5-5	haiku
t4-2	tier4	claude-haiku-5-5	haiku
live7	1.0.0	1.4.0
```

With `--env anthropic-only` every random slot can only land on a Claude model, which is why six of the seven rows are `claude-haiku-5-5`. The seed of a random slot comes from the run id (here `d14`), so a different `--run-id` can change the model names in the `gateway` environment but not the ids or the order. The gateway result (seven different models and `"launch": null`) was also seen at the tag; it is not asserted here because it depends on your shell. (source: real run at the tag; `data/review-panel.live7.json`, `data/review-tiers.default.json` version 1.4.0)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4, `panel resolve` refusals `[FREE]`

**Do:**

```bash
cd /tmp/d14
superclaude review panel resolve --template @nonesuch --run-id x; echo "exit=$?"
superclaude review panel resolve --template @live7 --run-id d14 --env nope; echo "exit=$?"
superclaude review panel resolve --template @live7; echo "exit=$?"
```

**Expected result:**

```text
Error: no packaged panel template 'nonesuch' (known: classic, live7, reflect-enterprise, reflect-lite, reflect-post, reflect-post-x2, reflect-pre, reflect-pre-x2, wonsol)
exit=1
Error: unknown environment 'nope' (known: anthropic-only, gateway)
exit=1
Usage: superclaude review panel resolve [OPTIONS]
Try 'superclaude review panel resolve --help' for help.

Error: Missing option '--run-id'.
exit=2
```

(source: real run at the tag; `panel.py:443,606`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5, `panel validate` accepts the shipped files `[FREE]`

**Do:** (set `PKG` as in Preconditions)

```bash
cd /tmp/d14
superclaude review panel validate --kind tiers "$PKG/cli/review/data/review-tiers.default.json" | sed "s|$PKG|<PKG>|"; echo "exit=${PIPESTATUS[0]}"
jq -r .version "$PKG/cli/review/data/review-tiers.default.json"
jq -c '.aliases.tier4.models' "$PKG/cli/review/data/review-tiers.default.json"
superclaude review panel validate "$PKG/cli/review/data/review-panel.live7.json" | sed "s|$PKG|<PKG>|"; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

```text
<PKG>/cli/review/data/review-tiers.default.json: valid tiers file
exit=0
1.4.0
["gpt-6-luna","muse-ember-1.1","claude-haiku-5-5","grok-4.7"]
<PKG>/cli/review/data/review-panel.live7.json: valid panel file
exit=0
```

`--kind` defaults to `panel`. (source: real run at the tag; `panel_cmd.py:135-148`; the tier line is `data/review-tiers.default.json:10`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6, `panel validate` refusals `[FREE]`

**Do:**

```bash
cd /tmp/d14
superclaude review panel validate --kind tiers /dev/null; echo "exit=$?"
superclaude review panel validate --kind tiers "$PKG/cli/review/data/review-panel.live7.json" | sed "s|$PKG|<PKG>|"; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

```text
/dev/null: cannot read: Expecting value: line 1 column 1 (char 0)
exit=1
<PKG>/cli/review/data/review-panel.live7.json: schema must be 'review-tiers/1'
<PKG>/cli/review/data/review-panel.live7.json: aliases must be a non-empty object
<PKG>/cli/review/data/review-panel.live7.json: environments must be a non-empty object
exit=1
```

A panel file checked as a tier file (and the reverse, without `--kind tiers`) prints one line per broken rule and exits 1. (source: real runs at the tag; `panel_cmd.py:135-148`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local fixtures under `/tmp/d14`

#### Step 7, `telemetry taskvars` and `safety-scan` `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d14
printf '# Doc\n\nhello\n' > tv.md
superclaude review telemetry taskvars tv.md | jq -c '{doc_lines,review_kind,sections,doc_format,specialization}'; echo "exit=${PIPESTATUS[0]}"
printf 'plain row one\ndelete the old cache files\nplain row two\n' > rows.txt
superclaude review safety-scan rows.txt; echo "exit=$?"
superclaude review safety-scan --unattended rows.txt; echo "exit=$?"
superclaude review safety-scan nope.txt; echo "exit=$?"
: > empty.txt; superclaude review safety-scan empty.txt; echo "exit=$?"
```

**Expected result:**

```text
{"doc_lines":3,"review_kind":"first","sections":1,"doc_format":"markdown","specialization":"unspecified"}
exit=0
SAFETY HIT line 2 (delete), graded blocking: delete the old cache files
safety-scan: 3 rows read, 0 skipped, 1 hits
Show these rows to the person before they are treated as follow-ups.
exit=0
SAFETY HIT line 2 (delete), graded blocking: delete the old cache files
safety-scan: 3 rows read, 0 skipped, 1 hits
safety-scan signal: partial
exit=0
safety-scan: cannot read nope.txt: no such file
exit=2
safety-scan: file is empty, 0 rows read
exit=0
```

A hit is information, not a failure: exit 0. `--unattended` swaps the "show these rows to the person" line for `safety-scan signal: partial` (hits) or `safety-scan signal: none` (no hits). Only an unreadable file exits 2. The same two fixtures are in `docs/testing/release/G03-*.md` (`cli: review`); this step goes on to the `--unattended`, unreadable and empty cases. (source: real run at the tag; `safety_cmd.py:24-44`; `telemetry_cmd.py` `taskvars`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8, A review loop by hand: REVISE, a revision, then PASS `[LOCAL-WRITE]`

The loop is the script contract that `/sc:spec-panel` and `/sc:spec-panel-stoprule` follow: merge the reviewers' reports, read the verdict exit code, revise, review again.

**Do:**

````bash
cd /tmp/d14
cat > doc.md <<'EOF'
# Sample spec

The worker retries a failed delivery up to 8 times with exponential backoff.

FR-3: a delivery is retried at most 5 times.
EOF
cat > r1.md <<'EOF'
review: 1 of 4

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "The worker retries a failed delivery up to 8 times with exponential backoff", "refs": ["FR-3"], "claim": "8 retries contradicts FR-3, which allows 5"}
```

verdict: FAIL
EOF
superclaude review merge --ledger ledger.json --doc doc.md --round 1 --report a=r1.md --out merged.md | jq -c '{decision,verdict,brief_ids,new}'; echo "merge exit=${PIPESTATUS[0]}"
superclaude review ledger verdict --ledger ledger.json; echo "verdict exit=$?"
head -1 merged.md
sed -n '/^## Ledger/,/^## Blocking/p' merged.md | sed -n 3,5p
jq -c '{cap_reviews}' ledger.json
````

**Expected result:**

```text
{"decision":"REVISE","verdict":"FAIL","brief_ids":["L1"],"new":["L1"]}
merge exit=0
{"brief_ids": ["L1"], "decision": "REVISE", "round": 1, "verdict": "FAIL"}
verdict exit=10
review: 1 of 4
| lid | status | blocking | confidence | severity | refs | reviewers |
|---|---|---|---|---|---|---|
| L1 | open | yes | single | CRITICAL | FR-3 | a |
{"cap_reviews":4}
```

The merged report's first line is `review: 1 of 4` and the ledger stores `cap_reviews: 4`, the 6.4.0 cap (it was 3 before). Now revise the document, tell the ledger, and review again with an empty findings block:

````bash
cd /tmp/d14
sed 's/up to 8 times with exponential backoff/at most 5 times as FR-3 states/' doc.md > doc2.md
cat > fixmap1.md <<'EOF'
## Fix map

```fixmap-v1
{"id": "L1", "action": "applied", "reason": "changed 8 to 5"}
```
EOF
superclaude review ledger revise --ledger ledger.json --old doc.md --new doc2.md --fixmap fixmap1.md | jq -c '{fixmap_ok,resolved_check,rejected,unknown}'; echo "revise exit=${PIPESTATUS[0]}"
cat > r2.md <<'EOF'
review: 2 of 4

## Findings block

```findings-v1
```

verdict: PASS
EOF
superclaude review merge --ledger ledger.json --doc doc2.md --round 2 --report a=r2.md --out merged2.md | jq -c '{decision,verdict,cleared,brief_ids}'; echo "merge exit=${PIPESTATUS[0]}"
superclaude review ledger verdict --ledger ledger.json; echo "verdict exit=$?"
head -1 merged2.md
superclaude review ledger capture --ledger ledger.json --round 1 | jq -c '{schema,round,occasions,defects}'
````

**Expected result:**

```text
{"fixmap_ok":true,"resolved_check":["L1"],"rejected":[],"unknown":[]}
revise exit=0
{"decision":"PASS","verdict":"PASS","cleared":["L1"],"brief_ids":[]}
merge exit=0
{"brief_ids": [], "decision": "PASS", "round": 2, "verdict": "PASS"}
verdict exit=0
review: 2 of 4
{"schema":"review-capture/1","round":1,"occasions":["a"],"defects":[{"blocking":true,"captured_by":["a"],"key":"L1"}]}
```

The exit codes of `ledger verdict` are `0` PASS, `10` REVISE, `11` ESCALATE (`ledger_cmd.py:13,94-109`). (source: real run at the tag; `ledger.py:119-153`; `ledger_cmd.py:36-71,112-137`; `merge_cmd.py:71-118`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9, The fourth review is the last: ESCALATE at review 4, refusal of review 5 `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d14
cat > docc.md <<'EOF'
# Sample spec

Sentence one says alpha behaves as stated.

Sentence two says beta behaves as stated.

Sentence three says gamma behaves as stated.

Sentence four says delta behaves as stated.
EOF
mk() { n=$1; a=$2; cat > rr$n.md <<EOF
review: $n of 4

## Findings block

\`\`\`findings-v1
{"id": "F$n", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "$a", "refs": ["FR-$n"], "claim": "wrong outcome $n"}
\`\`\`

verdict: FAIL
EOF
}
mk 1 "Sentence one says alpha behaves as stated."; mk 2 "Sentence two says beta behaves as stated."
mk 3 "Sentence three says gamma behaves as stated."; mk 4 "Sentence four says delta behaves as stated."
for n in 1 2 3 4; do superclaude review merge --ledger cap.json --doc docc.md --round $n --report a=rr$n.md --out mm$n.md >/dev/null; superclaude review ledger verdict --ledger cap.json; echo "verdict exit=$?"; done
superclaude review merge --ledger cap.json --doc docc.md --round 5 --report a=rr4.md --out mm5.md; echo "exit=$?"
head -1 mm4.md; sed -n '/^## Escalation/,$p' mm4.md | sed -n 3p
```

**Expected result:**

```text
{"brief_ids": ["L1"], "decision": "REVISE", "round": 1, "verdict": "FAIL"}
verdict exit=10
{"brief_ids": ["L1", "L2"], "decision": "REVISE", "round": 2, "verdict": "FAIL"}
verdict exit=10
{"brief_ids": ["L1", "L2", "L3"], "decision": "REVISE", "round": 3, "verdict": "FAIL"}
verdict exit=10
{"brief_ids": ["L1", "L2", "L3", "L4"], "decision": "ESCALATE", "round": 4, "verdict": "FAIL"}
verdict exit=11
Error: round 5 cannot be merged: the review cap is 4 reviews and the loop has escalated
exit=1
review: 4 of 4
Review 4 of 4 still has open blocking findings: L1, L2, L3, L4. Escalate to the user with these findings; do not start another fix cycle.
```

Three REVISE rounds, then ESCALATE at review 4 (3 fix cycles, 4 reviews). Before 6.4.0 this stopped at review 3. Further checks of the same ledger code (all run at the tag):

```bash
cd /tmp/d14
superclaude review merge --ledger l3.json --doc doc.md --round 1 --report a=r1.md --out m3.md --cap 3 >/dev/null; head -1 m3.md
superclaude review ledger defer --ledger l3.json --lid L1 --reason "owner accepts 8 retries"; echo "exit=$?"
superclaude review ledger defer --ledger l3.json --lid L9 --reason x; echo "exit=$?"
superclaude review merge --ledger nol.json --doc doc.md --round 2 --report a=r1.md --out mx.md; echo "exit=$?"
superclaude review merge --ledger z.json --doc doc.md --round 0 --report a=r1.md --out zz.md; echo "exit=$?"
superclaude review merge --ledger z.json --doc doc.md --round 1 --report bad --out zz.md; echo "exit=$?"
```

```text
review: 1 of 3
{"brief_ids": [], "decision": "PASS", "round": 1, "verdict": "PASS"}
exit=0
Error: unknown ledger id L9
exit=1
Error: ledger nol.json does not exist; round 2 needs the earlier rounds
exit=1
Usage: superclaude review merge [OPTIONS]
Try 'superclaude review merge --help' for help.

Error: Invalid value for '--round': 0 is not in the range x>=1.
exit=2
Error: --report must be REVIEWER_ID=PATH, got 'bad'
exit=1
```

`--cap 3` is honoured only when round 1 creates the ledger. Deferring the only blocking finding makes the verdict PASS (`ledger_cmd.py:74-91`). (source: real runs at the tag; `ledger.py:63,119-122,140-153`; `merge_cmd.py:64-70,100-109`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10, `fixcheck` on the lines a fix edited `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d14
printf 'alpha line one\n' > src.txt
cat > fx.md <<'EOF'
# Fix target

The table below has 3 rows.
| name | value |
|---|---|
| a | 1 |
| b | 2 | extra |
| c | 3 |

See "alpha line" (src.txt:1) and "missing words here" (src.txt:1).
A link [ok](src.txt) and a link [gone](nowhere.md) and [web](https://example.com).
EOF
superclaude review fixcheck --file fx.md --lines 3-11; echo "exit=$?"
superclaude review fixcheck --file fx.md --lines 99; echo "exit=$?"
cp fx.md fx.base; sed -i 's/| a | 1 |/| a | 9 |/' fx.md; superclaude review fixcheck --file fx.md --base fx.base; echo "exit=$?"
superclaude review fixcheck --file fx.md; echo "exit=$?"
superclaude review fixcheck --file nope.md --lines 1; echo "exit=$?"
```

**Expected result:**

```text
count fx.md 3 PASS says 3 rows, the table below has 3
pipe fx.md 4 PASS 3 unescaped pipes, separator row has 3
pipe fx.md 5 PASS 3 unescaped pipes, header row has 3
pipe fx.md 6 PASS 3 unescaped pipes, header row has 3
pipe fx.md 7 FAIL 4 unescaped pipes, header row has 3
pipe fx.md 8 PASS 3 unescaped pipes, header row has 3
quote fx.md 10 PASS quote found at src.txt:1
quote fx.md 10 FAIL quote not found at src.txt:1
link fx.md 11 PASS src.txt exists
link fx.md 11 FAIL nowhere.md does not exist
fixcheck: 10 checks, 7 passed, 3 failed
exit=0
range fx.md 99 FAIL line 99 is outside the file (11 lines)
fixcheck: 1 checks, 0 passed, 1 failed
exit=0
pipe fx.md 6 PASS 3 unescaped pipes, header row has 3
fixcheck: 1 checks, 1 passed, 0 failed
exit=0
Usage: superclaude review fixcheck [OPTIONS]
Try 'superclaude review fixcheck --help' for help.

Error: give one --base or one --lines for every --file, and not both kinds
exit=2
Usage: superclaude review fixcheck [OPTIONS]
Try 'superclaude review fixcheck --help' for help.

Error: cannot read nope.md: [Errno 2] No such file or directory: 'nope.md'
exit=2
```

`fixcheck` exits 0 even when checks fail (the results go to the fix log, `fixcheck_cmd.py:1-6`). The five checks are `pipe`, `range`, `quote`, `count` and `link` (`fixcheck.py:1-12`). With `--base` it checks only the lines that differ from the saved copy (here line 6). The `cp` and `sed` lines edit a file under `/tmp/d14` only. (source: real run at the tag; `fixcheck.py:86-169`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11, The run manifest: init, reuse, validate, advance `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d14
H=$(printf 'a%.0s' $(seq 1 64)); printf 'input_tree_sha256: %s\nfile_list: []\n' "$H" > snap.yaml
init() { superclaude review manifest init --out /tmp/d14/out --run-id d14 --snapshot snap.yaml --template-sha256 $H --tiers-sha256 $H --brief-template-sha256 $H --schema-id review-panel/1 --schema-id findings-v2 --t2-engine-requested panel --t2-engine-effective panel; }
init; echo "exit=$?"; init; echo "exit=$?"
superclaude review manifest validate --out out; echo "exit=$?"
superclaude review manifest validate --out out --require-published; echo "exit=$?"
superclaude review manifest validate --out /tmp/d14/nope; echo "exit=$?"
superclaude review manifest advance --out out --stage collected; echo "exit=$?"
superclaude review manifest advance --out out --stage resolved; echo "exit=$?"
superclaude review manifest advance --out out --stage failed --reason "d14 demo"; echo "exit=$?"
superclaude review manifest validate --out out; echo "exit=$?"
jq -c '{state,invocation,run_id}' out/panel/manifest.json
```

**Expected result:**

```text
{"invocation": 1, "result": "created", "state": "frozen"}
exit=0
{"invocation": 1, "result": "reused", "state": "frozen"}
exit=0
out/panel/manifest.json: valid manifest (state frozen)
exit=0
out/panel/manifest.json: state is 'frozen', not 'published'
exit=1
/tmp/d14/nope/panel/manifest.json: cannot read manifest /tmp/d14/nope/panel/manifest.json: [Errno 2] No such file or directory: '/tmp/d14/nope/panel/manifest.json'
exit=1
Error: OutOfOrder: cannot advance to 'collected': the state is 'frozen' and the next stage is 'resolved'
exit=1
Error: Invalid: the resolved payload needs reviewers_requested as a non-negative integer
exit=1
{"result": "advanced", "state": "failed"}
exit=0
out/panel/manifest.json: valid manifest (state failed)
exit=0
{"state":"failed","invocation":1,"run_id":"d14"}
```

The stages run in order (`frozen`, `resolved`, `dispatched`, `collected`, `calibrated`, `clustered`, `debated`, `validated`, `published`); a stage cannot be skipped, and `failed` can be set at any point. The second `init` with the same frozen inputs reuses the manifest (`invocation` stays 1). (source: real run at the tag; `manifest_cmd.py:89-289`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12, `cluster`, `verify-citations`, `telemetry` error and empty paths `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d14
superclaude review cluster; echo "exit=$?"
mkdir -p cards; superclaude review verify-citations --cards cards --snapshot snap.yaml --out vout; echo "exit=$?"
echo '{}' > rec0.json; superclaude review telemetry append --dir tel --record rec0.json; echo "exit=$?"; ls tel 2>&1 | head -1
mkdir -p tel0; superclaude review telemetry load --dir tel0 --db t.db; echo "exit=$?"
```

**Expected result:**

```text
Usage: superclaude review cluster [OPTIONS] CARDS_DIR
Try 'superclaude review cluster --help' for help.

Error: Missing argument 'CARDS_DIR'.
exit=2
Error: no *.md cards in cards
exit=1
Error: invalid telemetry record: schema_version must be 'review-telemetry/1'; kind must be 'reviewer_run' or 'outcome'
exit=1
ls: cannot access 'tel': No such file or directory
{"reviewer_runs": 0, "outcomes": 0, "invalid": 0, "stratum_conflicts": 0, "reconciliation": {"match": 0, "mismatch": 0, "unknown": 0}}
exit=0
```

An invalid record is refused before any file is written. `telemetry load` on an empty folder creates `t.db` and reports zero rows. (source: real run at the tag; `cluster_cmd.py:140`, `verify_cmd.py:80`; `telemetry.py:339-346`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Not run by the guide author

#### Step 13, Paths that need real reviewer cards or records `[UNVERIFIED]`

`UNVERIFIED (not run: the author built no valid reviewer-card or telemetry-record fixture)`. These leaves were checked only through their `--help` and the error paths above:

- `review cluster <cards_dir> --snapshot <input-snapshot.yaml> --out <dir>` with real calibrated reviewer cards (findings-v2 blocks): by the leaf help it writes the result under `<out>/panel/`, and `--kept` adds `clusters_kept.json` (`cluster_cmd.py`; `superclaude review cluster --help`). Real cards are produced by `/sc:reflect` runs (see guide D09, Step 21 for the engine option).
- `review verify-citations --cards <dir> --snapshot <file> --out <dir>` with real cards: by the leaf help it writes `<out>/panel/precheck.json` and is advisory (`verify_cmd.py`).
- `review telemetry append --dir <dir> --record <file>` with a valid `reviewer_run` or `outcome` record, then `load`: the record shape is in `telemetry.py:339-400` and the fixtures of `tests/review/test_review_telemetry.py`.
- `review manifest advance` through all nine stages with real payloads (`manifest_cmd.py:173-264`; `tests/review/test_review_manifest.py`).
- `review panel resolve --env gateway` (also what no `--env` gives when `SUPERCLAUDE_REVIEW_ENV` is unset): the author saw the seven-reviewer gateway result with `"launch": null` and fallbacks, but did not record it as a fixed expected result because it changes with the tier file and your shell.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN, notes: `______`

---

## Edge cases (optional but recommended)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `superclaude review ledger verdict --ledger /tmp/d14/nope.json; echo "exit=$?"` | `Error: Invalid value for '--ledger': File '/tmp/d14/nope.json' does not exist.` after the usage lines, `exit=2` (real run at the tag) | `ledger_cmd.py:94-100` (`exists=True`) | ☐ |
| `superclaude review panel resolve --template @live7 --run-id d14 --env anthropic-only --kind re-review \| jq -c '{review_kind,ids:[.reviewers[].reviewer_id]}'` | `{"review_kind":"re-review","ids":["t1b-1"]}` (real run at the tag: a re-review uses the first slot only) | `data/review-panel.live7.json` | ☐ |
| `superclaude review merge --ledger cap.json --doc docc.md --round 4 --report a=rr4.md --out mm4b.md; echo "exit=$?"` (after Step 9) | `Error: round 4 cannot be merged: the ledger expects round 5` and `exit=1` (real run at the tag): a round that is already in the ledger cannot be merged again; the order check (`ledger.py:143-148`) fires before the cap check (`ledger.py:149-153`), which Step 9 reaches with round 5 | `ledger.py:140-153` | ☐ |

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d14
```

Steps 1, 2, 4 and 5 to 6 write nothing; every other step writes only under `/tmp/d14`.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
