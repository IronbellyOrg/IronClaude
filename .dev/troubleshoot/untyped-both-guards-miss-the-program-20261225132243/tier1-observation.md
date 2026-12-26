# Tier 1 observation

Provenance: run 1, single arm (local), command `PYTHONPATH=. timeout 120 uv run python <output-dir>/probe.py`, repo HEAD 81a417daaff0919dfb62222eb0f9f1cbacde0e54, captured 2026-12-25 after 13:22:43Z. The probe runs the real scripts `src/superclaude/hooks/scripts/launch-level-guard.sh` and `require-orca-worktree-agent.sh` with the test helpers of `tests/hooks/` (a temporary HOME, session bound at level worktree). rc=2 is a refusal, rc=0 is allowed.

## Captured output (verbatim)

```text
launch guard (session bound at level worktree)
rc=2 REFUSE | orca-ide orchestration send --body "orca orchestration send" | ['Launch-level guard: this session was started by /sc:issue --claim at level worktree.']
rc=0 ALLOW  | orca orchestration send --body "orca orchestration send" | []
rc=2 REFUSE | orca-ide orchestration send --body 'orca orchestration ask' | ['Launch-level guard: this session was started by /sc:issue --claim at level worktree.']
rc=2 REFUSE | orca-ide orchestration ask --question "orca orchestration ask" | ['Launch-level guard: this session was started by /sc:issue --claim at level worktree.']
rc=0 ALLOW  | orca-ide orchestration send --from term_1 --type heartbeat --subject alive | []
rc=0 ALLOW  | orca orchestration send --from term_1 --type heartbeat --subject alive | []
rc=0 ALLOW  | orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x | []
rc=2 REFUSE | orca orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x | ['Launch-level guard: this session was started by /sc:issue --claim at level worktree.']
rc=0 ALLOW  | orca orchestration send --from term_1 --type heartbeat --subject alive --body "use orca-ide orchestration send" | []
rc=0 ALLOW  | orca-ide orchestration send --from term_1 --type heartbeat --subject alive --body "use orca-ide orchestration send" | []
rc=0 ALLOW  | orca-ide agent launch | []
rc=2 REFUSE | orca agent launch | ['Launch-level guard: this session was started by /sc:issue --claim at level worktree.']
rc=0 ALLOW  | /usr/local/bin/orca-ide agent launch | []
rc=0 ALLOW  | orca-ide terminal send --text hi | []
rc=0 ALLOW  | orca-ide orchestration worker-start --spec x | []
rc=0 ALLOW  | orca-ide status | []
rc=0 ALLOW  | orca status | []
worktree guard
rc=2 REFUSE | orca worktree create --name x
rc=0 ALLOW  | orca-ide worktree create --name x
rc=0 ALLOW  | /usr/local/bin/orca-ide worktree create --name x
rc=0 ALLOW  | orca-ide worktree create --name x --agent claude --prompt t
```

## What the output shows

- The name gap is observed in both guards: every `orca-ide` form of a call that is refused under `orca` (agent launch, terminal send, worker-start, a send with `--to`, worktree create without `--agent`) returns rc=0.
- The quoted-message send is observed refused today (rows 1, 3, 4) while the same command starting with `orca` is allowed (row 2).
- A plain `orca-ide orchestration send` is allowed today (row 5), because nothing in it is seen.

## Run 2 (2026-12-25T13:39:29Z): worktree guard, state-reset cases, today's script at HEAD 81a417daa

Command: `PYTHONPATH=. timeout 120 uv run python <output-dir>/probe2.py` (same-shell, read-only, real script, temp HOME)

```
rc=2 REFUSE | orca worktree create() orca-ide status
rc=0 ALLOW | orca worktree create() orca status
rc=2 REFUSE | orca worktree create --name x() orca-ide status
rc=0 ALLOW | orca-ide worktree create() orca status
rc=2 REFUSE | orca worktree create --name x; orca-ide status
rc=2 REFUSE | orca-ide status; orca worktree create --name x
```

Reading: after an empty `()` a second command word `orca` wipes a pending `orca worktree create` (row 2 is allowed today), while a second word `orca-ide` does not (rows 1 and 3 are refused today). A fix that makes `orca-ide` take the same reset would turn rows 1 and 3 into allows.

## Run 3 (2026-12-25T13:44:48Z): unchanged scripts against scratch copies carrying the candidate fix

Command: `PYTHONPATH=. timeout 550 uv run python <output-dir>/probe3.py > <output-dir>/probe3.out` (same-shell; real scripts at HEAD 81a417daa as the old arm; scratch copies under `<output-dir>/scratch/` as the new arm; temp HOME; the repo's own scripts are not changed). Exit code of the probe: 0.

Scratch edits (new arm only):
- `scratch/launch-level-guard.sh`: `LL_PN=orca-ide` added beside `LL_SA=0`; label `orca | orca-ide)`; `LL_SA=1; [ "$b" = orca ] && LL_PN=orca`; the pattern's literal `orca` replaced by `${LL_PN}`.
- `scratch/require-orca-worktree-agent.sh`: line 145 condition `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`.

Corpus: every string holding `orca` in the upper-case constants of `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_require_orca_worktree_agent.py`, plus the Run 1 and Run 2 rows and extra mixed rows, each in four forms (as is, every `orca` word swapped, first word only, all but the first). Launch guard run at session levels worktree and full-submit.

Last line of the captured output:

```
TOTAL compared=350 changed=92 refused-today-now-allowed=0
```

Counts of changed rows by kind (from probe3.out): launch guard, level worktree: 28 new refusals; launch guard, level full-submit: 28 new refusals; worktree guard: 36 new refusals; rows going from refused to allowed: 0.

Selected changed rows (old exit code, new exit code):

```
launch[worktree] new-refusal old=0 new=2 | 'orca-ide agent launch'
launch[worktree] new-refusal old=0 new=2 | '/usr/local/bin/orca-ide agent launch'
launch[worktree] new-refusal old=0 new=2 | 'orca-ide terminal send --text hi'
launch[worktree] new-refusal old=0 new=2 | 'orca-ide orchestration worker-start --spec x'
launch[worktree] new-refusal old=0 new=2 | 'orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x'
launch[worktree] new-refusal old=0 new=2 | 'which orca-ide'
launch[worktree] new-refusal old=0 new=2 | 'ls /opt/orca-ide'
worktree new-refusal old=0 new=2 | 'orca-ide worktree create --name x'
worktree new-refusal old=0 new=2 | '/usr/local/bin/orca-ide worktree create --name x'
worktree new-refusal old=0 new=2 | 'sudo orca-ide worktree create --name x'
```

Rows that did not change (absent from the changed list, so old and new exit codes are equal): the three quoted-message rows (refused in Run 1), the plain `orca-ide` heartbeat send and both `--body "use orca-ide orchestration send"` rows (allowed in Run 1), `orca-ide status`, the create with `--agent`, and Run 2 rows 1, 3, 5 and 6 (refused).

Limit of this run: the corpus is the tests' own lists plus hand-written rows, not every possible command; the launch guard was run at two of the four session levels.

## Run 4 (probe4.py, 2026-12-25T13:54:31Z, exit 0; output in probe4.out)

Purpose: cover what Run 3 left out, and measure two rows the debate advocates raised. Same method as Run 3: the unchanged repo scripts against the scratch copies carrying fix 2.

```text
launch[full] compared=115 changed=28 refused-today-now-allowed=0
launch[no-record] compared=115 changed=0 refused-today-now-allowed=0
worktree old=0 new=0 | 'orca-ide worktree create() orca status'
worktree old=0 new=0 | 'orca status() orca-ide worktree create --name x'
worktree old=0 new=0 | 'orca status () orca-ide worktree create --name x'
worktree old=0 new=0 | 'orca-ide status() orca-ide worktree create --name x'
worktree old=2 new=2 | 'orca worktree create() orca-ide status'
worktree old=0 new=2 | 'orca-ide worktree create --name x'
worktree old=0 new=0 | 'orca-idex worktree create --name x'
worktree old=0 new=0 | 'ORCA-IDE worktree create --name x'
TOTAL compared=238 changed=29 refused-today-now-allowed=0
```

Reading: the launch guard comparison now covers the three level words the tests know (`worktree`, `full`, `full-submit`) and a session with no launch record (where the guard changes nothing). The four rows with an empty `()` between two calls stay allowed after the fix exactly as they are today: fix 2 does not close them and does not open them.

Shell syntax check (2026-12-25, GNU bash 5.2.37, `bash -n -c`, with neutral program names): `aa status() bb worktree create --name x` gives "syntax error near unexpected token `('", exit 2; `aa() bb worktree create --name x` gives "syntax error near unexpected token `bb'", exit 2; `aa() { bb worktree create --name x; }` is accepted, exit 0. So the empty-`()` rows above are not commands bash can run; they are corner cases of the scanner only. Not checked: other shells (zsh accepts a plain command as a function body).

## Run 5 (probe5.py, 2026-12-25T14:01:18Z, exit 0; output in probe5.out)

Purpose: fixtures for the sibling sweep. `old` is the unchanged repo script, `new` is the scratch copy with the chosen fix. Launch guard at the level word `worktree`.

```text
launch old=0 new=2 positive | 'orca-ide agent launch'
launch old=0 new=2 positive-path | '/opt/Orca/resources/bin/orca-ide agent launch'
launch old=0 new=0 lookalike-negative | 'orca-idex agent launch'
launch old=0 new=0 lookalike-negative | 'cat notes/orca-ide.md'
launch old=0 new=2 mixed-with-positive | 'orca-idex status; cat notes/orca-ide.md; orca-ide agent launch'
launch old=0 new=0 mixed-without-positive | 'orca-idex status; cat notes/orca-ide.md; orca-ide status'
launch old=0 new=0 other-name | 'orca-dev agent launch'
launch old=0 new=0 other-name | 'orca.cmd agent launch'
worktree old=0 new=2 positive | 'orca-ide worktree create --name x'
worktree old=0 new=2 positive-path | '/opt/Orca/resources/bin/orca-ide worktree create --name x'
worktree old=0 new=0 lookalike-negative | 'orca-idex worktree create --name x'
worktree old=0 new=2 mixed-with-positive | 'orca-idex worktree create --name x; orca-ide worktree create --name y'
worktree old=0 new=0 mixed-without-positive | 'orca-idex worktree create --name x; orca-ide worktree create --name y --agent claude --prompt t'
worktree old=0 new=0 other-name | 'orca-dev worktree create --name x'
worktree old=0 new=0 other-name | 'orca.cmd worktree create --name x'
```

Reading: with the fix, the second name is refused where the first is (bare and as a path), lookalikes stay allowed, and a command that mixes lookalikes with one real call is refused only because of the real call. The two other names the technical reference lists for the program (`orca-dev`, `orca.cmd`) pass both guards before and after: the chosen fix does not cover them.

Same call, scratch copies against the repo scripts (`diff`): the launch guard differs at lines 584, 600, 628 and 645 only; the worktree guard differs at line 145 only. Source and plugin copies of both scripts are byte-identical today (`cmp` exit 0 for each). The installed launch guard on this machine carries `# launch-level-guard-version: 6` at its line 10.

## Run 6 (2026-12-25T14:05:21Z): the rows named by the self-review

Command: `PYTHONPATH=. timeout 120 uv run python <output-dir>/probe6.py` (same-shell, read-only on the repo scripts, temp HOME; `old` is today's script, `new` is the scratch copy with the chosen fix, `slip` is a deliberately wrong copy in which the last program name wins). Exit 0. Output file: probe6.out.

```text
launch old=2 new=2 slip=0 | 'orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"'
launch old=0 new=0 slip=0 | 'orca orchestration send --body "orca-ide orchestration send" --subject "orca orchestration send"'
launch old=2 new=2 slip=2 | 'orca orchestration send --from term_1 --type heartbeat --subject alive; orca-ide orchestration send --from term_1 --type heartbeat --subject alive'
launch old=2 new=2 slip=2 | 'orca-ide orchestration send --from term_1 --type heartbeat --subject alive; orca orchestration send --from term_1 --type heartbeat --subject alive'
launch old=2 new=2 slip=2 | 'orca orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x; orca-ide orchestration send --from term_1 --type heartbeat --subject alive'
launch old=2 new=2 slip=2 | 'orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x; orca orchestration send --from term_1 --type heartbeat --subject alive'
launch old=2 new=2 slip=2 | 'git commit -m x; orca-ide agent launch'
worktree old=2 new=2 | 'orca worktree create() orca-ide status'
worktree old=0 new=0 | 'orca worktree create() orca-ide status --agent'
worktree old=0 new=0 | 'orca worktree create() orca-ide status --help'
```

What it shows:

- The `--agent` and `--help` endings of `orca worktree create() orca-ide status` are allowed today and stay allowed. They leave the "stay refused" list of the test plan and are not pinned.
- The first row is refused today and with the fix, and is allowed by the wrong copy. It is the one row that protects the rule that the pattern name, once `orca`, stays `orca`; it joins the "stay refused" list.
- No row moves from refused to allowed.
