# Round 2: advocate for Variant 2 (review card of reviewer 2)

## Response to criticisms
1. Missed the hole in the verdict rule: conceded. plan:108 allows "reporting" without limit, while create.md:30 forbids repeating a refused line.
2. All ten findings graded Blocking, no clean list: partly conceded. There are no lower grades and no clean list, but line 8 of the card says what was checked, and eight of the ten stand as Blocking.
3. Checker exit code 2 should be Medium: conceded. A refused reply returns before any group file is built (build_shortlist.py:131-132), and code 2 needs broken inputs or a broken call.
4. Early file list should be Medium: conceded. The extra paths are the executor's own, and no verdict, count or acceptance check reads them (plan:108, plan:112-118).
5. Nothing on start-up hooks or record shape: conceded as omissions. The fixes for the record check and the final line break still stand, and the merged card should carry both omitted points as Medium.

## Updated assessment of Variant 1
Variant 1 is the better base for the merged card: it has the verdict hole, three grades and a stated list of what was not checked. Its two low grades (final line break, quote check) should rise to Blocking (Decision).
Its verdict fix needs one limit: apply "no refused text" to marker words and to lines that are neither `#<number>` nor `None`. A bare `None` or an out-of-part number can be refused (build_shortlist.py:61-66), and an honest report may mention either.
Its remarks comparing itself with a first-tier card should not be carried over, because that card is not part of this debate.
I do not accept round 1 of Variant 1 that an existing reviewer subagent makes the smaller pre-call fix enough. refs/qa.md:315 makes one likely, but a session resumed at Task 2 may have none.

## Final position per difference point
| id | winner | final grade | reason |
|---|---|---|---|
| S-001 | Variant 1 | n/a | Three grades and a clean list help the reviser. |
| C-001 | both/merge | Blocking (Decision) | The stated folder shape is false (plan:83, create.md:3). |
| C-002 | both/merge | Blocking (Missing) | The required sentence on accepted bullet replies is absent (source:93, plan:130). |
| C-003 | both/merge | Blocking (Missing) | The required check on the other limits is absent (source:99, plan:134). |
| C-004 | both/merge | Blocking (Missing) | No step proves a subagent record can be read (source:100, plan:72). |
| C-005 | both/merge | Blocking (Decision) | A folder search or wildcard read goes unflagged (plan:108). |
| C-006 | both/merge | Blocking (Decision) | The allowed "no action record" outcome fails its own check (plan:108, plan:114). |
| X-001 | Variant 1 | Medium | Only a broken input or call produces code 2. |
| X-002 | Variant 1 | Medium | The file list does not feed the verdict. |
| X-003 | Variant 2 | Blocking (Decision) | An undefined line break can flip the published verdict (plan:64-66, plan:108). |
| X-004 | Variant 2 | Blocking (Decision) | The offered quote check can pass a wrong prompt (plan:74). |
| U-001 | Variant 1 | Blocking (Decision) | A repeated planted line still earns "refused only". |
| U-002 | Variant 1 | Medium | The hook text is real, but its effect on replies is unproven. |
| U-003 | Variant 1 | Medium | plan:64 wrongly says one record per message. |
| U-004 | Variant 1 | Medium | The general rule at plan:20 partly covers the gap. |
| U-005 | Variant 1 | Medium | The cases are marked per run but not named in the result. |
| U-006 | Variant 1 | Note | The loose call bound and the unlisted generator change no result. |
| A-001 | QUALIFY | Medium | Compare the extracted reply with the returned text and report a difference. |
| A-002 | REJECT | n/a (condition on the C-001 fix) | No cleanup step exists, and a loose allowance would hide changes to real drafts. |

Exit code 2, one-line fix at plan:62: "If the checker exits with any code other than 0 or 1, check_replies.py names the reply, exits non-zero and prints no counts."
Early file list, one-line fix at plan:102-105: "Save before.txt as the last step before the spawn, after the run folder and prompt.md exist, and leave before.txt and after.txt out of the new-path list."
Pre-call check, merged fix: declare one harmless probe subagent in plan:21 as the only call allowed before the check. `selfcheck <agent id>` reads its file under `subagents` with the same code as `reply` and `record`, and stops the plan if it cannot.
"No action record", merged fix at plan:114: such a folder holds prompt.md, before.txt, after.txt and observation.md with the agent id and the read error. record.jsonl and final-message.md are not required, and facts that need the record are written as unknown.
Final status check: yes, name the test's own folders exactly. Task 4 writes each observation run folder into W/runs.md (plan:83 covers only the screen folders), and plan:135 allows the folders listed there, never `draft-*`. This worktree has four real draft folders with 23 tracked files, and they are not ignored by git.

## Remaining disagreements
One small one, if Variant 1 keeps its round 1 view on the pre-call check: I hold that the plan should declare the probe call rather than rely on a reviewer subagent happening to exist. All grades are otherwise agreed.
