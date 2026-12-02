59b2aedd9467d3117b86fb7ebb47656a27391755
# Probe for review r1-1 (Task 3)

## family register-ids (F1.1)
defect form: a source named in the conflicts section has no S-nn row in the register section, so the text carries a [no-row] mark
command: grep -n -F -e '[no-row]' .dev/issues/761/gap-coverage-761.draft.md
before:
223:This register holds exactly seven rows, K-1 to K-7. Each disagreement is listed once; a gap entry names the K-n ID and does not restate the conflict (FR-5.4). An "ans
241:| IronClaude #774 | 2026-11-26T18:26:47Z | 2 | `[no-row]` (S-30 is its story file) |
243:| IronClaude #790 | 2026-11-26T18:26:58Z | 1 | `[no-row]` (S-32 is its story file) |
246:| IronClaude #771 | 2026-11-26T18:27:00Z | 2 | `[no-row]` (S-28 is its story file) |
247:| IronClaude #753 | 2026-11-28T16:33:13Z | 2 | `[no-row]` (S-35 is its story file) |
248:| IronClaude #818 | 2026-11-28T16:33:25Z | 1 | `[no-row]` (S-34 is its story file) |
249:| IronClaude #698 | 2026-11-29T00:37:48Z | 5 | `[no-row]` (S-36 is its story file) |
251:| IronClaude #900 | 2026-11-26T18:09:22Z | 0 | `[no-row]` |
252:| IronClaude #823 | 2026-11-26T05:19:37Z | 1 | `[no-row]` |
253:| IronClaude #788 | 2026-11-26T05:19:42Z | 1 | `[no-row]` |
254:| IronClaude #793 | 2026-11-26T05:19:48Z | 1 | `[no-row]` |
255:| IronClaude #869 | 2026-11-26T11:51:42Z | 0 | `[no-row]` |
256:| IronClaude #901 | 2026-11-29T00:06:00Z | 3 | `[no-row]` (S-37 is its story file) |
257:| IronClaude #339 | 2026-11-26T11:24:54Z | 8 | `[no-row]` |
258:| IronClaude #925 | 2026-11-27T19:50:47Z | 0 | `[no-row]` |
259:| IronClaude #924 | 2026-11-27T21:27:51Z | 0 | `[no-row]` |
261:| Coder #516 | 2026-11-24T18:14:46Z | 4 | `[no-row]` |
262:| Coder #531 | 2026-11-24T19:13:00Z | 0 | `[no-row]` |
264:| Coder #554 | 2026-11-27T21:27:42Z | 0 | `[no-row]` |
265:| Coder #533 | 2026-11-26T21:32:31Z | first 9000 characters of the body only | `[no-row]` |
266:| IronOrca #13 | 2026-11-26T19:05:05Z | first 9000 characters of the body only | `[no-row]` |
268:Files re-read at the baseline `44e877319` (IronClaude) for this section: `src/superclaude/core/WORKER-CONTRACT.md` lines 23, 71, 155, 158, 160, 246, 290 to 303 (S-04)
356:- **code at the pinned Coder SHA** (`coordinator-ensure`, read 2026-11-29T03:43Z, `[no-row]`): line 65 `live_sessions()` counts "`.agentIdentity == "claude" and .conn
371:| `761.md:55` | IronClaude #339 (Ryan, Later) | "When the owner narrows #339, the same decision names which #761 gaps it covers; #761 opens no second issue for a cove
372:| `761.md:56` | IronClaude #924 (Leandro, Later) | "(3) 761's remaining gaps (coordinator hand-off, finish after the pull request opens) apply to sub-issue 4 like any
373:| `761.md:57` | Coder#554 (Clay, Later) | "From 761 and 891 to 10554: set Status Plan and Pipeline Full Submit on the filed issue, so the Full pipeline can move Plan 
coupled sites: every line of the conflicts section that says rows are not added, or that names a source without an S-nn id:
223:This register holds exactly seven rows, K-1 to K-7. Each disagreement is listed once; a gap entry names the K-n ID and does not restate the conflict (FR-5.4). An "ans

## family read-log-wording (F2.1)
defect form: the read-log header says every issue was read in full while three rows say partial
command: grep -n -E -e 'read in full' -e 'only \(' -e 'body only' .dev/issues/761/gap-coverage-761.draft.md
before:
27:| S-01 | issue (body and 4 comments) | IronClaude | #761 | https://github.com/IronbellyOrg/IronClaude/issues/761 | OPEN | updatedAt 2026-11-28T21:19:28Z | 2026-11-29T0
237:Read log of this task (every issue below was read in full, body and all comments, with `gh issue view <n> --repo IronbellyOrg/<repo> --json ...`; all reads ran betwee
260:| IronClaude #776 | 2026-11-26T11:26:37Z | body start only (about 5500 characters) | S-39 |
265:| Coder #533 | 2026-11-26T21:32:31Z | first 9000 characters of the body only | `[no-row]` |
266:| IronOrca #13 | 2026-11-26T19:05:05Z | first 9000 characters of the body only | `[no-row]` |
367:The story (`761.md:30-57`, S-02) lists 28 issue lines under "What other issues decide about the same subject". Three of them name no gap number and no gap-to-issue pa

## fix pass: before output for family read-log-wording (the grep of the family above failed; this is the same family with the -F command, run before the fix edits)
command: grep -n -F -e 'read in full' -e 'body only' -e 'first 9000' .dev/issues/761/gap-coverage-761.draft.md
before:
27:| S-01 | issue (body and 4 comments) | IronClaude | #761 | https://github.com/IronbellyOrg/IronClaude/issues/761 | OPEN | updatedAt 2026-11-28T21:19:28Z | 2026-11-29T03:31Z | body and all four comm
237:Read log of this task (every issue below was read in full, body and all comments, with `gh issue view <n> --repo IronbellyOrg/<repo> --json ...`; all reads ran between 2026-11-29T03:39Z and 03:44Z
265:| Coder #533 | 2026-11-26T21:32:31Z | first 9000 characters of the body only | `[no-row]` |
266:| IronOrca #13 | 2026-11-26T19:05:05Z | first 9000 characters of the body only | `[no-row]` |
279:- **UNVERIFIED, the sleeping-worker claim:** `stories/901.md:35` writes "with Agent sleep on, a slept worker reads as exited or unknown, so a sleeping worker must not be poked or restarted as a st
367:The story (`761.md:30-57`, S-02) lists 28 issue lines under "What other issues decide about the same subject". Three of them name no gap number and no gap-to-issue pairing. Each is marked `no gap named` with the condition under which it would name one (FR-5.4). Each issue was read in full in this task (see the read log of the conflict register; all three are OPEN).

## fix pass: after output (same commands re-run after the fixes)

### family register-ids (F1.1)
command: grep -n -F -e '[no-row]' .dev/issues/761/gap-coverage-761.draft.md
after:
(no output; no line of the draft holds `[no-row]`; the register now holds rows S-58 to S-78, the conflicts and story-lines sections cite them, and line 223 no longer says the task may not add rows)

### family read-log-wording (F2.1)
command: grep -n -F -e 'read in full' -e 'body only' -e 'first 9000' .dev/issues/761/gap-coverage-761.draft.md
after:
27 (S-01 row, unchanged, a real full read), 84 to 103 are the new register rows S-58 to S-77 (only S-76 and S-77 say "first 9000 characters only"; the others say body and comments), 286 (Coder #533, "(partial read)", S-76), 287 (IronOrca #13, "(partial read)", S-77), 300 (the K-1 UNVERIFIED sentence, unchanged), 388 (story-lines intro, three issues read in full, unchanged). The read-log header (now line 258) no longer says "read in full" for every issue: it says every row is a full read except IronClaude #776, Coder #533 and IronOrca #13, which are partial and say so.
