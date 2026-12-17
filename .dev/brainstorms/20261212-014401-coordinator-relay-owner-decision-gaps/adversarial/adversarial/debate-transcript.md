# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 (invariant probe); no Round 3 at depth standard
- Convergence achieved: 90.9% of diff points (20 of 22) agreed after Round 2; status BLOCKED_BY_INVARIANTS (6 HIGH-severity UNADDRESSED invariant findings, see `invariant-probe.md`)
- Convergence threshold: 0.75
- Focus areas: All
- Advocate count: 3 (blind labels A, B, C; mapping is in `blind-map.md` and was not opened during the debate)
- Diff points debated: 22 (S-001..S-004, C-001..C-009, X-001..X-004, A-001..A-005), taxonomy-tagged below

Recording note: the orchestrator condensed the prose sections of each Round 1 statement (position, steelman, strengths, weaknesses, concessions) to the claims and evidence each advocate gave; the shared-assumption responses and the vote tables are reproduced as returned. Nothing was added to an advocate's claims.

## Round 1: Advocate Statements

### Variant A Advocate

**Position.** A gives the most precise and maintainable change: every edit replaces text inside an existing line, so no contract line moves, and every edit has a line number and exact pin strings. It keeps both the owner's named actor ("the agent in the resumed session") and an order in which that session exists when it writes. Gap it admits: it never says how the resume Task may write the ledger while the plan is frozen (A-001); it can borrow the fix from B and C.

**Steelman of B and C.** B: a separate "Relay limit" bullet is one findable home; its order (write, check, dispatch) keeps item 3 before dispatch; strict rebind reading; honest that the launch guard is the only routing mechanism; right that the architecture reference is stale. C: most complete obligations (read the ledger first and reuse an eligible Ruling, same provenance for grant rows and pass records, worker settled before recording, rollback never rewrites Rulings); right that a stale guide keeps the defect alive; keeps the coordinator a pure reader (`WORKER-CONTRACT.md:354`).

**Strengths claimed.**
1. No contract line moves (U-002): A edits `:60`, `:64`, `:350`, `:354` and inserts no line; B's new bullet shifts WC-17 from `:67` to `:68` and every later line, including `:345`, `:354` and `:393`, which B cites. (The advocate did not verify A's own figure of 103 citations; its own `git grep` over all tracked files found citations in over 1,600 files.)
2. The actor and the order match the owner and the contract: the owner said "the agent in the resumed session records it"; the resume Task is dispatched only after item 3 passes (`:354`); only A puts the write after dispatch; C's order is circular (X-001); B changes the actor (X-003).
3. The resume Task is attended (A-005, checked): `:288` (no `## Unattended mode` section means the `Command:` line carries no flag) and `:510` (the default unattended set is 13 commands and does not include implement).
4. Ownership is checked by route, the one signal a worker can see: `:79` "Orca's default is the owning Run mailbox, the worker's own coordinator".
5. The rebind rule rests on the contract: `:103` rebinds to the existing Run with `run-use`, so the Run, not the session, carries ownership.
6. The pins are concrete: five constants with exact strings, removal cases following `:158-172`, an ISO-date and "T2" assert on the relay example, whole-file mirror equality; none of A's new sentences contains the `RELAY` regex text without a negator.
7. The guide users read stays true: `HOW-WE-WORK.md:114` gets "and the date" with its mirror.

**Weaknesses in B.** (1) The actor drifts (X-003): "an attended session in the halted worktree" is either a dispatched Task (forbidden while frozen by `:345`) or the person's own session (today's path at `:354`); neither is the owner's "resumed session". (2) Line insertion breaks citations. (3) The name comparison has no data source (B decision 7; B section 7 admits no enforcement). (4) The guide is left behind (`HOW-WE-WORK.md:114`).

**Weaknesses in C.** (1) Circular order (X-001): the resumed session records "before the coordinator performs the pre-resume check", but `:354` dispatches the resume Task only after that check. (2) No placement and no literal strings in sections 4 to 6. (3) It asserts things nobody found: grant-row provenance "in their existing formats" although the issue summary says the grant row is not found in `ledger.md` (UNVERIFIED), and idempotency that `qa.md:256` partly covers.

**Concessions about A.** (1) A-001 is a real gap: `:345` bars any Task that writes outside its report directory while frozen and `:349-350` lift the freeze only when the ledger shows the matching state; A needs a sentence letting the resume Task append only the relayed Ruling lines before `/sc:implement`. (2) Item 3 conditions (2) to (4) move after dispatch, so safety rests on `/sc:implement` refusing with `E-NO-RULING`. (3) X-004: the "reply to the worker's own `ask`" route cannot apply to a Ruling (`:59`); for a Ruling the only route should be the Task brief. (4) A folded the limit into one very long Recording sentence; B's separate bullet reads better. (5) A leaves out the architecture reference and has no idempotency rule.

**Shared-assumption responses.** A-001: QUALIFY (holds only with an explicit freeze exception: the relayed-Ruling write is the resume Task's first and only ledger write before `/sc:implement`). A-002: QUALIFY (the worker can know the route, not the name; check by route). A-003: ACCEPT. A-004: ACCEPT. A-005: ACCEPT (verified at `:288`, `:510`).

**Votes (as returned).**

| point | best approach | reason |
|---|---|---|
| S-001 | A | table with a reason column is easiest to audit |
| S-002 | merge | A's in-line placement plus B's verbatim freeze-item sentence |
| S-003 | A | line numbers plus the literal dated example |
| S-004 | A | exact constants and strings |
| C-001 | A | no inserted line, one definition site |
| C-002 | A | date plus exact scope in the clause (c) tail; clause (b) untouched |
| C-003 | merge | A's actor and post-dispatch order plus C's settled-worker requirement and coordinator-as-reader |
| C-004 | merge | A's "ownership follows the Run" plus C's "recorded Rulings stay valid" |
| C-005 | A | "quote names the task id" is the most testable |
| C-006 | merge | A's HOW-WE-WORK edit plus B's narrow architecture-reference edits inside existing lines |
| C-007 | A | route is observable, sender name is not |
| C-008 | A | owner decided it; stated once in WC-3 |
| C-009 | merge | A's narrowed fallback plus C's "relay alone never forces a repeat" |
| X-001 | merge | A's order is the only coherent one; add the `:345` exception |
| X-002 | merge | converge once ownership is tied to the Run binding |
| X-003 | A | owner's words: "the agent in the resumed session" |
| X-004 | merge | A's route list, with Ruling relays limited to the Task brief |
| A-001 | merge | needs the explicit freeze-exception sentence |
| A-002 | A | check by route, not by name |
| A-003 | none | all agree |
| A-004 | none | all agree |
| A-005 | A | only A states it, verified at `:288` and `:510` |

### Variant B Advocate

**Position.** B is the only variant whose recording order works against the freeze rules as written (write the Ruling line, then the item 3 check, then dispatch), and it gives the relay limit its own bullet so the pinned clause (c) prefix is untouched. Weak spots: an under-defined recorder session and nothing on grant or pass-record provenance. Proposal: merge in C's idempotency rule and A's observable-route check.

**Steelman of A and C.** A: the worker can see the route but not the sender; edits only inside existing lines; supplies the literal dated example and exact pin constants; states the unattended sentence in WC-3 where the owner asked for a quotable sentence; limits the own-session fallback to safety conditions (1), (5), (6), (7). C: treats recording as a data-integrity problem (read first, reuse an eligible Ruling, leave conflicts blocked); applies relay provenance to grant rows and pass records, matching the owner's covered set; rollback never rewrites recorded Rulings; says plainly that ownership is a procedural check.

**Strengths claimed.** (1) A workable order: item 3 lets the coordinator dispatch only if, after the halt, the only new lines are one valid Ruling per halted task, and it never edits the ledger (`:354-358`); item 2 lifts the freeze only when the ledger already shows "Ruling written" (`:349-350`); so the line must exist before dispatch. (2) B does not touch the freeze prohibition: `:345` bars a writing Task while frozen; B's recorder is a session, not a dispatched Task. (3) B keeps the pinned prefix (test lines 60-61, 56, 240); its bullet contains "never counts". (4) B states the enforcement limit (only the guard blocking `--to`). (5) Conservative rebind (only the coordinator that now holds the Run counts). (6) Most implementable: four placed edits, a per-file table, an exact pin list.

**Weaknesses in A.** (1) A's order is circular: A dispatches the resume Task before the Ruling exists and moves conditions (2) to (4) after dispatch, but `:345` bans a writing Task while frozen and `:349-350` lift the freeze only on an existing Ruling; A edits only `:350` and `:354` and drops a pre-dispatch check. (2) A's route list collides with `:59` (a Ruling halt is never asked) and `:67` (WC-17 covers only the worker's own ask). (3) A lets a former coordinator's relay count after a rebind. (4) A leaves a stale doc (it excludes the architecture reference).

**Weaknesses in C.** (1) Same circular order: the resumed session exists only after dispatch (C REQ-5 and REQ-6). (2) C loosens the quote rule (accepts a short "yes" if the coordinator-supplied context establishes scope, against `:62`). (3) C leaves placement open (no line numbers or strings). (4) C adds scope (read-then-reuse) and REQ-3 assumes the worker can read Run-binding context that the advocate found nowhere.

**Concessions about B.** (1) The recorder is under-defined ("an attended session in the halted worktree": who opens it, how the relay reaches it; differs from the owner's "resumed session", X-003). (2) B inserts a line and shifts later citations, including its own `:67` and `:354`. (3) B's name check is unprovable. (4) Nothing on grant and pass-record provenance. (5) B's failure sentence still offers the own-session path on any failure. (6) B does not restate the unattended rule in WC-3.

**Shared-assumption responses.** A-001: REJECT (`:345`, `:349-350`, `:354-358`; B avoids it by recording before dispatch in a non-Task session). A-002: QUALIFY (route and mailbox are observable, the name is not). A-003: ACCEPT. A-004: ACCEPT. A-005: QUALIFY (`:286-288` give the no-flag outcome but call a run that needs a person a "person-in-the-loop run, not a worker"; absence of the flag does not show a person is present).

**Votes (as returned).**

| point | best approach | reason |
|---|---|---|
| S-001 | none | cosmetic |
| S-002 | B | four placed edits are easiest to apply and check |
| S-003 | merge | B's table plus A's literal dated example line |
| S-004 | merge | A's exact constants plus B's freeze, example and mirror asserts |
| C-001 | B | a separate limit bullet keeps the clause (c) prefix and the one-line Recording bullet |
| C-002 | B | changing only the clause (c) tail matches the owner and keeps the prefix |
| C-003 | merge | B's order, the owner's "resumed session" wording, and an explicit way to open that session |
| C-004 | B | a rebind needs a fresh relay from the current owner |
| C-005 | B | the quoted words must themselves name the scope |
| C-006 | B | doc fixes for stale three-channel text with no extra byte-copy obligations |
| C-007 | merge | A's observable route as the check, B's name comparison as a belt |
| C-008 | A | the owner wants the unattended sentence in WC-3 |
| C-009 | merge | A's limit to safety conditions plus B's naming of the relay-then-record route |
| X-001 | B | write, check, dispatch is the only order that fits `:345`, `:349-350`, `:354` |
| X-002 | B | only the current owner counts |
| X-003 | merge | the owner's words with B's pre-dispatch placement |
| X-004 | B | a Ruling halt is never asked (`:59`) |
| A-001 | none | the assumption is false; record before dispatch in a non-Task session |
| A-002 | merge | route first, name as secondary, state the residual gap |
| A-003 | B | accept the date as provenance without verification |
| A-004 | B | accept and state the residual risk |
| A-005 | merge | keep the no-flag fact and add the person-in-the-loop caveat |

### Variant C Advocate

**Position.** C offers the strongest data-integrity contract (repeated delivery, preserved historical acceptance, same evidence for Rulings, grants and pass records), but its recording-before-resume sequence is not executable as written; the merged specification must resolve the freeze barrier rather than silently weaken it.

**Steelman of A and B.** A: names a concrete writer (the resumed agent) and gives it the relay before implementation starts; precise strings, a dated example, preserved line numbers; separates sender identity from delivery route. B: protects the state transition (record, check, dispatch), respects the coordinator's read-only role, centralizes the ownership limit, concrete edits, acknowledges wording does not authenticate a sender.

**Strengths claimed.** (1) Repeated delivery does not become repeated authorization (read the ledger, reuse an eligible acceptance for the same task generation, block conflicts; `qa.md:256` says durable records support resume and reopened tasks need new acceptance). (2) Authorization survives bookkeeping changes without becoming transferable (reject newly received relays from former coordinators, preserve previously eligible records). (3) Evidence requirements cover the whole contract (Ruling, grant row, pass record) and state that a Ruling does not supply the typed commit flag. (4) Context can establish scope without inventing it (`qa.md:254` has the explanation step before asking). (5) Rollback protects the audit record.

**Weaknesses in A and B.** A: (1) dispatches before a mandatory prerequisite is met (`WORKER-CONTRACT.md:343-350` and `:354-358` require the line, fields and eligibility before dispatch); (2) lets route stand in for current authority (a former coordinator's relay through the Run); (3) the route restriction is unnecessarily broad and the `ask` route is dead for a Ruling (`:59`). B: (4) names a recording location, not an executable entry step (how does the attended agent exist without violating `:344-345`); (5) its ownership definition requires both holding the Run and having dispatched the Task, which can reject the new legitimate owner after a rebind; (6) overstates what the quoted answer must contain (`qa.md:254` supports acceptance of previously explained scope).

**Concessions about C.** (1) The same unresolved freeze barrier: the session start is undefined; the merged contract needs an explicit, narrowly limited recording entry step. (2) Read-before-append is not a concurrency guarantee; one designated recorder should be required. (3) C is less implementation-ready than A and B. (4) C cannot prove ownership or delivery, and failing closed could block a genuine relay.

**Shared-assumption responses.** A-001: REJECT (`:344-345`, `:349-358`; any recording exception must be explicit). A-002: QUALIFY (compare ownership only when current binding evidence is available, else stay blocked). A-003: ACCEPT. A-004: QUALIFY (wording pins are adequate only for an explicitly wording-only boundary). A-005: QUALIFY (`:282-288` require checking both command copies; only "neither has the section" supports omitting the flag; that does not lift the freeze).

**Votes (as returned).**

| point | best approach | reason |
|---|---|---|
| S-001 | C | compact table keeps reasons |
| S-002 | merge | C's governing sentences with B's explicit edit locations |
| S-003 | merge | B's concrete change table and C's integrity coverage |
| S-004 | merge | A's exact pins with C's removal mutations |
| C-001 | merge | centralize beside the definition with B's precise placement |
| C-002 | C | the date is explicit; dashboard timestamps stay unchanged |
| C-003 | merge | record-before-check ordering, but define the missing recording entry step |
| C-004 | C | reject new former-owner relays without invalidating eligible history |
| C-005 | C | quoted question-and-answer context proves scope |
| C-006 | C | narrow consistency edits cover summaries and detailed references |
| C-007 | C | use current binding evidence and block unresolved ownership |
| C-008 | C | state the unattended exclusion beside the recording rule |
| C-009 | C | report the actual failure, preserve the freeze, avoid channel-driven repetition |
| X-001 | none | no variant fully defines a legal recording entry under the freeze |
| X-002 | C | current authority governs new relays; eligible history intact |
| X-003 | merge | keep the owner-selected resumed agent, specify its recording-only entry |
| X-004 | C | avoid introducing own-ask routing into a Ruling-halt procedure |
| A-001 | none | existing freeze rules do not authorize the assumed writing Task |
| A-002 | C | missing ownership evidence must block |
| A-003 | C | distinguish confirmation date from receipt time |
| A-004 | merge | keep text-only verification and its explicit limits |
| A-005 | merge | use the actual two-copy preflight, not default-set inference |

Omissions: none (all three advocates answered A-001 to A-005).


## Round 2: Rebuttals

### Variant A Advocate (Round 2, first)

**Replies to criticisms of A.** Concedes the circular order (dispatch before the Ruling exists breaks item 3, `WORKER-CONTRACT.md:344-345,354`); concedes that the own-`ask` route cannot carry a relayed Ruling (`:59`, WC-17 `:67` stays as it is); partly concedes the rebind point (a rebind is the same coordinator rebinding its own Run, `:103`, but the text did not say so; accepts C's split: a new relay counts only from the coordinator bound now, an earlier eligible Ruling stays valid); accepts B's architecture-reference edits made inside existing lines; withdraws the "103 citations" figure (argument stands: B's inserted bullet moves `:345`, `:354`, `:393`); holds that route is the only thing a worker can see (`:79`) and adds C's fail-closed rule.

**Accepts from B and C.** B's order (write the line, item 3 check, then dispatch), a Ruling relayed only in a Task brief, B's freeze-text assert, B's narrow doc edits. C's idempotency (read the ledger, append nothing if an eligible Ruling already follows the latest `halt` or `blocked`, leave conflicts blocked), no forced repeat from a relay alone, rollback never rewrites a recorded Ruling, same provenance for grant rows and pass records limited to the Recording bullet's list, and the two-copy preflight (`:282-288`).

**Open fork A-001 / X-001: proposed smallest rule change (a "record-only Task").**
- `:344` tail: "...and dispatches no Task for that plan except the record-only Task of item 3."
- `:345`: "No Task that writes outside its own report directory is dispatched into the halted worktree, except the record-only Task of item 3, whose only other write is appending relayed Ruling lines to that plan's ledger."
- `:354`, new first sentence: for a hand-back by relay (WC-3 clause (c)) the coordinator first records the relay in its run notes and dispatches a record-only Task whose brief quotes the relay word for word and carries no `--unattended`; the agent in that session reads the ledger, appends one Ruling line per halted task with the relay's quoted words, exact scope, date and relaying coordinator's name in `<what>` (none where an eligible Ruling already follows the latest `halt` or `blocked`), runs no command, and settles; only then does the coordinator run item 3 unchanged before any resume Task.
- `:354` failure sentence: add "and keeps the freeze; a hand-back that came by relay is never by itself a reason to ask the person to confirm again."
- Fit: line 345 (explicit, named once, append-only, one file, no git command per `:346`, no `/sc:implement`); item 2 (the freeze still lifts only on hand-back in run notes and ledger "Ruling written" and item 3 passing); item 3 (all seven conditions still run read-only before the resume Task; condition (2) is exactly what the record-only Task writes); owner's actor (an agent in a worker session started in the halted worktree, not the coordinator and not the person). Residual risks stated by A: it did not check whether the contract allows a Task with no `Command:` line, and the plan now costs two Tasks instead of one.

**C-004 and C-008.** C-004 follows C (new relays only from the coordinator bound now; earlier eligible Rulings stay valid; checked by route: the relay arrives in a Task brief of that Run). C-008 follows A and C, not B (WC-3 says "an `--unattended` run never writes a Ruling line itself"; the record-only brief carries no `--unattended`).

**Changed votes (as returned).**

| point | revised best approach | reason |
|---|---|---|
| S-004 | merge: A's constants plus B's freeze assert, C's removal cases and a record-only-Task pin | pins the new exception |
| C-003 | merge: record-only Task, then item 3 unchanged, then the resume Task | the only order legal under `:344-345` and `:354` |
| C-004 | C | current owner for new relays, history kept |
| C-007 | merge: A's route check plus C's "unresolved stays blocked" | the route is visible, doubt fails closed |
| C-008 | A/C, plus "the record-only brief carries no `--unattended`" | closes the gap B leaves |
| C-009 | merge: fallback on any failed condition, never because the channel was a relay | C's no-forced-repeat rule |
| X-001 | B's order, made legal by the record-only Task exception | B named no entry step |
| X-002 | C | same as C-004 |
| X-003 | merge: owner's actor = the agent in the record-only Task session in the halted worktree | owner's place and purpose, legal timing |
| X-004 | B: a relayed Ruling travels only in a Task brief; WC-17 keeps own-ask | `:59` and `:67` |
| A-001 | reject the assumption as stated; add an explicit exception at `:344` and `:345` | no implicit freeze bypass |
| A-005 | merge: two-copy preflight (`:282-288`) with the person-in-the-loop caveat | the default-set inference was weaker |

### Variant B Advocate (Round 2, second)

**Replies to criticisms of B.** Concedes the under-defined recorder (X-003): "an attended session in the halted worktree" is not the owner's "resumed session" (`issue-summary.md:52`: the two rules fit "if the relay is recorded by the resumed session"); partly holds on line-shift cost (its count of citations at or past line 64: 0 hits in `src`, 5 in `tests`, two of them in `tests/paid/test_terminal_asks_real.py` not opened); concedes that the name comparison is unprovable (route is the observable check; keeps the name as a belt; adds that a Ruling relay travels only in a Task brief since a Ruling halt is never asked, `:59`); concedes no grant/pass-record provenance (takes C's limited form, the Recording bullet's list in existing formats; the grant row is UNVERIFIED in `ledger.md`, so no new field); concedes the failure sentence is too wide (takes A's and C's rule); concedes WC-3 should state the unattended rule; partly holds that write, check, dispatch is the safest order but has no legal actor until the freeze rules change.

**Accepts.** From A: the route check, the dated relay example, exact constants and removal cases, A's clause (c) wording, the `HOW-WE-WORK.md:114` edit with its mirror. From C: idempotency, a new relay counts only from the coordinator bound now while earlier eligible Rulings stay valid, no forced repeat because the channel was a relay, rollback never rewrites Rulings, fail closed on unresolved ownership. C-005: the relay's quote must itself name the task id (`qa.md:254` lets "yes, accept T2 as explained" cover an explained scope; clause (c) at `:60` still requires the relayed quote to "name the exact scope").

**Test of A's record-only Task.** Legal under `:344-346`, `:349-351`, `:354-358` only with edits at `:344`, `:345` and `:350` (item 3 unchanged, the coordinator still edits nothing). Owner fit weak: the record-only session is a third actor and the plan costs two Tasks. It needs a `Command:` line or more exceptions: `:266` says the brief gives each command its own `Command:` line and the guard checks them (`:16`); a brief with no `Command:` line is defined only for the governed work agent (`:23`); WC-5 (`:68`) sends `--outcome failed` when no contract exists; `:336` says a failed Task starts no dependents except an `/sc:implement` Task; so the record-only Task would settle as failed and need exceptions to WC-5, `:336` and the guard, larger than the freeze exception it avoids.

**Preferred smaller alternative: the resume Task writes the Ruling as its first step.** `qa.md:256` already says the executor appends the Ruling quoting the relayed words and naming the relaying coordinator in `<what>`; the Task keeps its `Command: /sc:implement` line, so `:266`, `:68`, `:336` need no change; item 3 stays for the "Ruling written" path; the relay path gets one sentence at `:350`; no new line; the freeze rule at `:344-345` needs no exception because the resume Task is dispatched only after the freeze lifts and the new sentence defines the state that lifts it for a relay. Cost it states: conditions (2) to (4) move from the coordinator's pre-dispatch check to the recorder's own check, run before it runs the `Command:` line; the coordinator reads the ledger when the Task settles; a real loosening, stated as residual risk.

Preferred wording, appended to the `:350` "Ruling written" sub-bullet: "For a hand-back that is a relay under WC-3 clause (c) the matching state is "Ruling relayed": the relay is quoted word for word in the run notes and in the resume brief, and conditions (1), (5), (6) and (7) of item 3 hold. The ledger has no Ruling line yet; the first step of the resume Task, before it runs its `Command:` line, is to append one Ruling line per halted task, with the relay's quoted words, the exact scope, the date and the relaying coordinator's name in `<what>`, then to check conditions (2) to (4) of item 3 on the ledger. If any fails it runs no `Command:` line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. An `--unattended` run never writes a Ruling line itself, and the resume brief carries no `--unattended` under the two-copy test." Failure sentence at `:354`: "On any failure it tells the person which condition failed and keeps the freeze; it sends them to run `/sc:implement` in their own session only when condition (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), and a relay alone is never a reason to ask for a second confirmation." The freeze pin should assert "Ruling relayed", "first step of the resume Task", "relay record refused:" and "never writes a Ruling line itself"; the new text contains no un-negated "coordinator's relay", so the `RELAY` scan (`test_confirmation_channels.py:56`) still passes.

**Owner limit.** Keeps the separate "Relay limit" bullet (readability; no `src` citation at or past line 64 breaks; the pinned clause (c) prefix is untouched either way). Fallback if the owner insists on no inserted line: a second sentence at the end of the Scope bullet at `:61`, not a longer Recording bullet. Not checked: whether Orca lets one worker session take a second Task after the first, which is why it drops A's two-Task reading of "the resumed session".

**Changed votes (as returned).**

| point | revised best approach | reason |
|---|---|---|
| C-001 | separate Relay limit bullet; fallback a sentence at the end of `:61` | readability; no `src` citation at or past line 64 breaks |
| C-003 | resume Task records as its first step, self-checks (2) to (4), then runs its `Command:` | owner's actor; no new Task type |
| X-001 | write, check, dispatch holds, with the check done by the recorder, not the coordinator | the record-only Task needs WC-5, `:336` and guard exceptions |
| X-003 | the resumed session, not an attended session | owner's words and `issue-summary.md:52` |
| A-001 | one relay-state sentence at `:350`; no `:344` or `:345` edit | the resume Task starts after the freeze lifts |
| C-004 / X-002 | new relays from the coordinator bound now; earlier eligible Rulings stay valid | C's split |
| C-007 / A-002 | route check, name as belt, unresolved ownership fails closed | worker sees route, not sender |
| C-008 | state "an `--unattended` run never writes a Ruling line itself" in WC-3 | owner decided it |
| C-009 | own-session fallback only for failed (1), (5), (6), (7) or an invalid clause (c) relay | A's and C's rule |
| C-006 | architecture reference lines 719, 725, 888 and `HOW-WE-WORK.md:114` with its mirror | a stale guide keeps the defect alive |
| X-004 | a Ruling relay travels only in a Task brief | `:59` |
| U-005 | adopt C's idempotency in the recorder's first step | the resume Task can be re-dispatched |

### Variant C Advocate (Round 2, third)

**Replies to criticisms of C.** Concedes the circular recording order (an explicit amendment of the freeze and lifting rules is needed, `WORKER-CONTRACT.md:343-358`); concedes the missing placement and literal pins (adopts A's exact strings, dated example and removal tests with B's separately located edits, and pins the final freeze procedure); concedes in part the unverified grant-row format (equal provenance is justified by the Recording bullet's own list of Rulings, grant rows and pass records, `:60-65`; no verified grant schema, so no invented fields and no imposing the Ruling's `<what>` format on other records); qualifies the idempotency criticism (it should operationalize the existing invalidation after a new start, later blocked record or changed outcome, not add a generation identifier or parser; read-before-append cannot stop concurrent writers; `ledger.md:82`); revises the generic "yes" position to the task-naming quote rule; concedes that run-binding information is assumed (use the observable Task route and available binding evidence, refuse when ownership is unresolved, do not call it authentication).

**Accepts from A and B.** From A: preserve contract line numbers, concrete pins and a dated example, route versus identity, the coordinator's read-only role, the narrowed own-session fallback. From B: recording needs a defined entry step; keep the ordinary resume Task and its `Command:` line rather than a commandless Task (WC-5 `:68`, `:266-275`); narrow architecture corrections.

**The freeze problem.** A's record-only Task can become legal with explicit dispatch/write exceptions, but its completion contract is undefined (WC-5 maps a missing contract to failure; B overstates some exceptions, yet A has not supplied a complete ordinary Task lifecycle). B's resume Task is the smallest complete direction, but adding "Ruling relayed" only at the sub-bullet leaves the parent requirement that the ledger show the matching state contradictory: amend the parent and limit the permission. Moving checks (2) to (4) to the recorder is a real reduction in independent checking.

**Exact merged wording proposed.** Replace the lifting-freeze introduction with: "The person's explicit hand-back must be recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state." Append to the "Ruling written" sub-bullet: "For "Ruling relayed", the coordinator verifies WC-3 clause (c), current ownership and conditions (1), (5), (6) and (7), records the verbatim relay in its run notes and resume brief, and designates exactly one resume Task. This permits only that Task's guarded recording step despite item 1; all other frozen-plan restrictions remain until that step passes. The Task retains its Command: line. After the brief guard passes, and before appending anything, the resumed agent verifies the relay and reads the ledger. It reuses an eligible Ruling for unchanged acceptance after the latest halt or blocked record; otherwise it appends only the missing authorized Ruling lines, recording channel, coordinator name, quoted words, exact scope and confirmation date in `<what>`, and flushes them. It checks conditions (2)-(4) before running the Command: line. Conflicting evidence, unresolved ownership, an already completed task or any failed check means no Command: line runs; it reports `relay record refused:` through the normal failed-completion path and the plan remains frozen. No second recording/resume Task is dispatched while the designated Task is unsettled. After settlement, the coordinator reads the contract and ledger, verifies the Ruling and resulting continuation against the recorded hand-back, and admits no dependent result on a mismatch. It never edits either." Keep the unattended prohibition in WC-3; determine the flag through the actual two-copy preflight (`:282-288`); absence of the flag does not prove a person is present.

**Final positions.** C-001: one ownership sentence at the end of the existing Scope bullet (`:61`), referenced elsewhere (no line shift, no longer Recording bullet). C-004: newly received former-owner relays fail, previously eligible records survive rebind. C-005: bare "yes" fails; "yes, accept T2 as explained" may reference the explained finding or outcome; the coordinator cannot supply invented scope (`qa.md:254`). C-006: narrow architecture and routing-guide corrections plus the required mirror; no runtime enforcement feature. Grant/pass coverage: the same relay evidence in existing records, no new schema, no grant powers, no replacement for typed commit authorization. Residual risk it states: neither proposal authenticates a forged relay or mechanically prevents duplicate dispatch, and post-settlement checking cannot undo unauthorized work already performed.

**Changed votes (as returned).**

| point | revised best approach | reason |
|---|---|---|
| S-002, S-003, S-004 | explicit placements, literal wording and negative pins | C was underspecified |
| C-001 | existing Scope bullet | centralized without line shifts |
| C-003, X-001, X-003, A-001 | B's resume Task, with explicit limited permission | smallest defined lifecycle |
| C-005 | task-naming acceptance quote | avoid inferred question linkage |
| C-007, A-002 | route plus available evidence; unresolved means blocked | no invented identity source |
| C-009 | narrow fallback; no repeat solely for relay delivery | separate safety failure from channel |
| X-004 | Ruling relay in Task brief only | no Ruling-halt ask |
| A-005 | two-copy preflight with presence caveat | no-flag is not attendance |

## Round 2.5: Invariant Probe

Run by an independent fault-finder (not an advocate) on the Round 2 consensus; full results in `invariant-probe.md`: 17 findings, 1 ADDRESSED, 16 UNADDRESSED, of which 6 HIGH (INV-001 append-then-check order leaves a usable Ruling after a refused relay; INV-002 conditions (5) and (6) are stale when the Task appends; INV-003 the "Ruling relayed" sub-bullet alone does not lift the `:349` freeze; INV-007 the recorder has no source for the reason and cost the person confirmed; INV-009 a route limit at `:61` would also forbid the WC-17 reply route; INV-015 issue-pipeline governed sessions have no resume Task brief that can carry a relay), 7 MEDIUM and 3 LOW.

## Scoring Matrix

Winner = the variant whose approach forms the primary component of the resolution after Round 2 (for merges, the variant the resolution is built on). Confidence follows the agreement rules of the protocol (unanimous 90-100, clear majority 70-89, contested 50-69; never 100 unless all conceded).

| Diff point | Level | Winner | Confidence | Evidence summary |
|------------|-------|--------|------------|-----------------|
| S-001 layout of decisions | L1 | unresolved | 50% | A, none, C voted; cosmetic |
| S-002 granularity of verbatim wording | L1 | B | 70% | four placed edits; C and A converge on B's placement plus A's strings |
| S-003 per-file change list | L2 | B | 70% | B's table plus A's literal example; C accepts |
| S-004 pin-test section | L2 | A | 80% | A's exact constants; all three merge with B's freeze assert and C's removal cases |
| C-001 where the owner limit is written | L2 | unresolved | 55% | A: inside Recording; B: separate bullet (fallback a sentence at the end of `:61`); C: sentence at the end of `:61` |
| C-002 date or time | L1 | B | 80% | all change the clause (c) relay tail to "the date"; B's minimal tail edit |
| C-003 who records and when | L3 | B | 85% | B and C converge on the resume Task recording as its first step |
| C-004 former coordinator after a rebind | L3 | C | 90% | all three converge on C's split (new relays from the current owner, history valid) |
| C-005 a short quote | L3 | A | 80% | all converge: the quoted words must name the task and what is accepted |
| C-006 doc-only edits | L2 | C | 75% | all three end with the architecture reference and `HOW-WE-WORK.md` with its mirror |
| C-007 checkability of ownership | L3 | A | 75% | route check (A) with fail-closed on unresolved ownership (C) and the name as a belt (B) |
| C-008 unattended sentence in WC-3 | L2 | A | 85% | A and C had it; B conceded |
| C-009 failure handling | L2 | A | 70% | A's narrowed fallback with C's no-forced-repeat rule; B conceded |
| X-001 order of recording against the check | L3 | B | 80% | B's order made legal by the resume Task recorder; C converged; A moved off its own order |
| X-002 rebind | L3 | C | 90% | see C-004 |
| X-003 which session records | L3 | C | 70% | the resumed session (C; B after conceding); A first held it, then proposed a record-only Task |
| X-004 route list against `:59` | L2 | B | 85% | a Ruling relay only in a Task brief; A conceded the own-`ask` route |
| A-001 recording while frozen | L3 | B | 70% | assumption rejected by all three; B's relay-state sentence plus C's parent-sentence amendment |
| A-002 the worker knows the owner's name | L3 | A | 80% | all QUALIFY: check by route, fail closed |
| A-003 the date is unverifiable | L3 | C | 70% | all ACCEPT; provenance only |
| A-004 text rules without mechanism | L2 | B | 70% | all accept as a stated residual risk |
| A-005 the resume Task is attended | L2 | C | 70% | all converge on the two-copy preflight (`WORKER-CONTRACT.md:282-288`) with a presence caveat |

Points won: A 6 (S-004, C-005, C-007, C-008, C-009, A-002), B 8 (S-002, S-003, C-002, C-003, X-001, X-004, A-001, A-004), C 6 (C-004, C-006, X-002, X-003, A-003, A-005), unresolved 2 (S-001, C-001).

## Convergence Assessment

- Points resolved: 20 of 22 (agreed = at least two of three advocates, after Round 2, on the same resolution)
- Alignment: 90.9% after Round 2, by the latest stated positions of the three advocates and the substance they converged on (a point counts as agreed when at least two of three support the same resolution; 'merge' votes that name the same components count together). Round 1 votes alone, counting each vote label literally: 9 of 22 = 40.9% (S-002, S-003, S-004, C-003, C-008, C-009, X-003, A-001, A-005). The jump comes from Round 2 concessions on the freeze order (A-001, X-001, X-003) and the rebind, quote, route and doc-scope points
- Threshold: 75%
- Taxonomy coverage (AD-5): L1 3 points (S-001, S-002, C-002), L2 9 points (S-003, S-004, C-001, C-006, C-008, C-009, X-004, A-004, A-005), L3 10 points (C-003, C-004, C-005, C-007, X-001, X-002, X-003, A-001, A-002, A-003): all three levels covered, no forced round needed
- Status: **BLOCKED_BY_INVARIANTS** (diff-point agreement above threshold, taxonomy covered, but 6 HIGH-severity UNADDRESSED invariant findings remain, which block convergence under the protocol; MEDIUM findings are warnings only)
- Unresolved diff points: S-001 (cosmetic), C-001 (where the owner limit is written)
- Omissions: none
