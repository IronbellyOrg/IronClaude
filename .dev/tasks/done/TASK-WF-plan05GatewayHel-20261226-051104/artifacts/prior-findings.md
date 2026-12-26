review: 2 of 4

## Evidence block

**BEFORE (baseline)**

```
< slug: TASK-WF-plan05GatewayHel-20261226-040709
< - Not known, and not checkable from here without a request to the real gateway, which this work may not make: whether the real gateway ever answers "not found" on a side path, and how the client reacts when a token count gets that answer passed back. The source says the fix is right either way. This stays on the follow-up list.
```

**AFTER (candidate)**

```
> slug: TASK-WF-plan05GatewayHel-20261226-050209
> - Not known (M1): whether the real gateway ever answers "not found" on a side path. Checking that takes a request to the real gateway, which this plan does not make. How the client reacts when a token count gets that answer passed back can be checked without one, against a made-up gateway: Task 8 does it. The source says the fix is right either way. The real-gateway half stays on the follow-up list.
> 
> ## Phase 5: Client check (M1)
> 
> ## Task 8: See what the client does when a token count gets "not found" (M1)
> 
> A one-time check, not a code change: the only repository file written is the evidence file. A throwaway script in a temporary folder starts its own made-up gateway that answers `/v1/messages/count_tokens` with 404 and `{"error":{"type":"not_found_error"}}` and answers message requests normally. The existing `FakeGateway` (`tests/skills/api_error_fake_worker.py` line 108) does not do this: it always answers a token count with 200 (line 144). The script runs the real client program file, not a wrapper (as `_claude_binary` finds it, `tests/skills/test_api_error_recovery_run.py` line 367), with the environment built as `_real_cli_env` does (line 388: dummy key, address of the made-up gateway, temporary settings folder) and `HOME` also set to a temporary folder. The run has a time limit, after which the script stops the client it started and no other process.
> 
> Acceptance criteria:
> - `./artifacts/t8-client-check.md` shows the token-count request recorded by the made-up gateway and what the client did after the 404 (carried on, retried or stopped). If no token-count request arrived within the time limit, the file says so, lists what was tried and records the client reaction as unknown.
> - The same file states that whether the real gateway ever answers "not found" on a side path is unknown, and names the files and folders searched for a recorded reply of that kind.
```

## Prior blocking findings

**M1: resolved.** The finding was that the two checks the requirements hand to the plan were not made, and that the reason given for the client one was false.

- The false reason is gone. The new Constraints line says only the real-gateway half needs a request to the real gateway. It says the client half can be checked against a made-up one.
- The client check now exists as Task 8. It has a made-up gateway that answers a token count with 404, the real client program file, a temporary home and settings folder, a dummy key, a time limit and a saved evidence file. These are the parts the prior report asked for.
- The real-gateway half is stated as unknown, and the evidence file must name what was searched.
- The last line of source.md asks two things. The changed Constraints line and Task 8 together cover both.
- One weakness remains in how Task 8 can end. It is finding R1 below, and it is not blocking.

## New findings

**R1. Medium (severity MAJOR, not blocking), origin=changed. Task 8 does not say what makes the client send a token count.**

Task 8 describes the made-up gateway, the program file and the environment, but no prompt, command or action for the client. Its first criterion also passes when no token-count request arrives. So someone can run one plain prompt, see no token count, write "unknown" and pass. The client half of the requirement would then still be unchecked.

From my own knowledge of the client, not verified here: a plain one-reply run does not count tokens. The `/context` command and the reading of a very large file do. The existing test's command line (`test_api_error_recovery_run.py` lines 424 to 428) turns off tools and slash commands, so copying it may close both routes.

Why this is not blocking: the failure needs the guess that the builder stops after the weakest attempt. The criterion asks for a list of what was tried, and its main branch asks for a recorded token-count request.

Correction: name at least one trigger that must be tried before "unknown" is allowed, for example running `/context` without the option that turns off slash commands.

## Follow-up candidates

- R1 (Medium): in Task 8, name the action that makes the client count tokens.

## What I covered

- **Changed lines:** the slug, the Constraints line about the unknowns, and the new Phase 5 and Task 8. I read the rest of the plan only as context.
- **Task 8's references are all correct:**
  - `FakeGateway` is at `api_error_fake_worker.py` line 108, and it answers a token count with 200 at line 144.
  - `_claude_binary` is at `test_api_error_recovery_run.py` line 367.
  - `_real_cli_env` is at line 388 of the same file, and it does what the plan says.
- **Can the criteria be met and checked:** yes, both. The first can also be met without seeing the client react (R1).
- **Limits:** Task 8 points the client at the made-up gateway with a dummy key, uses a temporary home and settings folder, and stops only the client it started. I found no step that sends a request to the real gateway, uses the real home folder or touches the running helper.
- **Working folder:** Task 8 does not name one for the client (the existing test uses a temporary one). If it is the checkout, the project settings files hold only a write guard and one unrelated setting, so I did not count this as a finding. I did not check machine-wide managed settings.
- **Real-gateway half:** I found no sign of a recorded real reply in the repository. A search for token count together with "not found" matched 16 files. By their paths they are plan, review and design documents; I did not open each one. The helper's log lines record model and status but not the request path (`local-gateway-alias-proxy.py` lines 1018 to 1020 and 1035 to 1036), so they cannot show a side-path reply.
- **Not done:** I ran nothing, so the three sha256 values are not verified and the client's behaviour was not observed. As instructed, I did not recheck the other findings of the prior report.
- **Input note:** the prior report has no `review: N of 4` line. I used the number given in the brief.
- **Self-check:** the quoted BEFORE lines were found in the baseline and the quoted AFTER lines in the candidate (searched with escaped patterns).
- **Delivery:** I also tried to send this report with SendMessage, and a launch guard hook blocked it. This reply is the only copy.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"id": "R1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "If no token-count request arrived within the time limit, the file says so, lists what was tried and records the client reaction as unknown.", "refs": ["source.md:63"], "claim": "Task 8 names no action that makes the client send a token count, so it can pass with the client's reaction still unchecked.", "origin": "changed"}
```
