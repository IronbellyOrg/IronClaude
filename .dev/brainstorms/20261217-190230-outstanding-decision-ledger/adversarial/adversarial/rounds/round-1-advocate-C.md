# Round 1: Advocate for Variant C

## Position summary
Variant C is the strongest base for preserving exact answers, refusing false consent and recovering from interrupted writes. Its proof requirements are honest release blockers, not working capabilities; the merge should retain them while borrowing Variant A's read-time authority checks and Variant B's smaller integration surface.

## Steelman of Variant A
Variant A's strongest argument is that accepting an event and trusting it later are separate security boundaries. Its “Closing authority table” and “Extension scaffolding” make the reader reject an unauthorized closure even if a future writer forgets a check. Its small set of status-changing events, separate annotations and shared reader also keep future consumers from redefining what an answer means. Its separate worktree filenames and byte-prefix mirrors give maintainers a concrete recovery model. Those are real strengths, especially the read-time authority check, which Variant C should adopt explicitly.

Variant A's proposal was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/blind/variant-A.md. References below identify its named sections, not a claim that its proposed commands already exist.

## Steelman of Variant B
Variant B's strongest argument is operational: extend the existing ask feature, keep one central answer log that survives worktree removal, and inspect each broken link before adding machinery. Its “Root-cause analysis” correctly separates disappearance from an answer and notices that repeated reporting is required by the written worker contract. Its “Falsified by” clauses make design choices testable. Reading answer text directly from its source record is better than trusting an agent's copied command argument. Its warning that the watcher has not yet produced a wake on this host is a legitimate release concern, not a reason to pretend the watcher is already proven.

Variant B's proposal was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/blind/variant-B.md. Variant C's proposal was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/blind/variant-C.md. The governing seed brief was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/seed-brief.md. The comparison being judged was read at /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/adversarial/diff-analysis.md.

## Strengths claimed
1. **It separates a human sender from an automated writer.** Variant C, “Authorized closers and human origin” and “Closing authority and matching rules”, says the prefix filter is “a rejection filter, not proof of a human sender.” The current predicate checks record role, metadata, tool-result blocks and text, not a trusted input-origin record (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:76-85). This proves a gap in the checked predicate, not that a particular live terminal injection has already exploited it. C correctly blocks automatic closure until the host proof exists.
2. **It gives retries a precise meaning.** Variant C, “Storage and write contract”, says “Same key and same semantic body returns the original event” and treats changed content as a conflict. Synchronizing before success, handling short writes, and importing unchanged events with consecutive source numbers make interrupted recording and copying recoverable without a second synchronization database.
3. **It refuses to turn broken evidence into an empty answer history.** Variant C preserves incomplete bytes and blocks writes on corruption. The existing delivery reader really does return an empty store after malformed input (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/store.py:48-60). C also stops that malformed delivery state from causing a fresh relay attempt, rather than merely labeling a repeat.
4. **It distinguishes reaching a mailbox from reaching the person.** Variant C, “Change-only presentation and its durable state”, requires a visible-presentation receipt and keeps uncertain sends uncertain. The existing watcher advances its baseline on an accepted send (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/coord_watch/pending.py:5-12). C identifies the extra acknowledgement needed for a last-shown claim instead of silently reusing a delivery acknowledgement.
5. **It preserves the meaning of an exact answer.** Variant C refuses oversized input instead of shortening it, requires a separate question-to-answer mapping for a multi-answer message, and rejects context requests as answers. Its “Dashboard and Decide interfaces” also keeps a retrying dashboard response tied to its original response identity and question hash, and keeps failed recommendation attempts separate from human answers.
6. **Its normal automatic output matches the brief.** Variant C, “Change-only presentation”, shows changed nonempty lists and accepts an empty state without printing a notice. New questions affect its list hash, while age, scans and recommendations do not. That is closer to the requested current outstanding list than only reacting to closures.

## Weaknesses identified in A and B
1. **Variant A's and Variant B's prefix rules cannot prove human origin.** Variant A, decision on closers, builds a predicate on the current filter; Variant B, “Closing authority and matching rules”, claims its mandatory coordinator prefix “removes RC-8 whatever Claude Code records for typed text.” An omitted prefix still passes the checked predicate. Variant B itself admits this in its second risk. A contract telling senders to mark their text is useful defense, but is not independent evidence that an unmarked message is human.
2. **Their one-open-question fallback accepts unrelated conversation.** Variant A, matching rule for one candidate, and Variant B, matching step 4, close on the sole eligible open ask. A person asking “Why?” is not an answer to the pending choice. C's direct-reply-context requirement and explicit exclusion of requests for context better fit “closes exactly the matched entry.” The existing broad settlement rule really does drop a marker after any later accepted human record (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:118-121); carrying that rule into answer history preserves the original mismatch.
3. **Variant A destroys the promised text fidelity.** “Storage, placement, locking, recovery” cuts long questions and owner words. A transcript reference does not make the saved answer verbatim, and the transcript can later be unavailable. C and B correctly refuse instead.
4. **Both make a torn record look more committed by appending a newline.** A valid JSON object missing its final newline could become a status-changing line on the next append. C explicitly calls that fragment uncommitted and requires preserved-evidence repair. B's permission to continue appending after an unreadable interior line also leaves new acknowledgements behind an unreadable history.
5. **Their automatic views each violate part of the brief.** Variant B, “Change-only presentation” and its empty-ledger example, prints an empty-decision notice. Variant A's watcher deliberately ignores new asks, although the outstanding list changed. A relay can be a separate delivery, but that does not by itself establish a confirmed current-list presentation.
6. **Their durability and discovery stories are incomplete.** Variant A reads live source locations from the corruptible delivery index, then proposes rebuilding those locations from the very logs it must first locate. Variant B's central-first design survives source retirement better, but it makes the Coordinator checkout a prerequisite for recording a local answer, and assumes the engine root is that checkout. C makes the local durable answer independent of replication and explicitly marks missing imported sources.
7. **Recording a relay needs more than a recorder name.** Variant B's relay table requires a coordinator argument and a transcript record but does not validate the original owner input. Variant A refuses relay in version 1. C offers the strongest scoped evidence contract while keeping separate approval routes separate. Its Run-ownership restriction should remain limited to routes where the worker contract requires it, not silently redefine every ordinary question.

## Concessions (C's real weaknesses)
1. **Automatic closure is not ready to ship.** C requires an input-origin adapter and a visible-presentation proof without providing either. These are valid safety requirements, but until real host checks pass, C does not meet the chat and worker-session closure success criterion. The direct-reply context it requires is also not demonstrated as available. No proposal proves live receipt support here.
2. **The one-record time requirement is missed.** C's answer data contains neither the ask creation time nor the derived response duration. “Record schema v1” calculates duration by joining the asked event to the answer evidence. A derived row can supply it, but the seed asks for computation from one record. A's answer record carries both times. The merge should put both trusted source times, or a checked nullable duration with its reason, on the accepted answer record.
3. **The correction path is missing.** A new ask does not undo a wrongly matched old closure or remove a false historical answer. C explicitly excludes correction and reopening. The merged contract needs a scoped, append-only correction that preserves original evidence; otherwise all three can permanently retain a wrong answer.
4. **Watcher ownership is underspecified.** C proposes updating watcher state after coordinator presentation. The current state file is written while the engine tick holds its lock, with the engine as the single writer (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/coord_watch/state.py:1-9). “Existing lock discipline” does not explain how a coordinator-side receipt reaches that owner. A concrete acknowledgement handoff is needed, not an independent writer. C must also prove that incomplete sweep coverage cannot indefinitely suppress a complete ledger-only change.
5. **It leaves repeated-report prose intact.** C's shared-writer exception does not replace the worker contract's instruction “A pending ask is re-reported every 15 minutes” (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md:157), also repeated in its terminal-ask state row. B correctly identifies this conflict and proposes a scoped rule change.
6. **The dispatch-copy wording has the canonical identity backwards, but the comparison overstates the missing mechanism.** C's acceptance check says the Dispatch copy shares the marker identity. The actual detector suppresses the marker copy and retains the tool-use identity in the same exchange (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/sweep/asks.py:338-370). The merge should reuse that existing identity, not demand a new detector or a text join in the ledger. The comparison's claim based only on the two identity constructors misses the filtering step.
7. **Its storage rules are larger than the minimal first version needs.** Full-file validation on every append, several evidence objects, hashes, source numbering and presentation events need measured cost. The stated five-second target is a proposed test, not evidence. Some fields can stay in optional adapter-owned data. C also needs an explicit policy for late recommendations after canonical-source retirement, because its unavailable-source rule can otherwise prevent recording them.
8. **Some recovery contracts are unfinished.** C preserves conflicting inputs outside the log without naming the private holding format or retry lifecycle. Its flag keys omit the flag reason, so two different problems for the same source can become an artificial key conflict. It should reuse the existing ask commands where practical rather than leave all operator operations unnamed. Full valid record examples would be more useful than fragments, and the process note about an earlier edit refusal does not belong in the merged design.

## Shared assumptions
A-001 QUALIFY - Concurrent append safety requires every writer to use the same sidecar lock on a supported local filesystem, handle short writes and synchronize before success. One write call alone is not the proof; host filesystem behavior and crash tests remain unverified.
A-002 QUALIFY - Reuse the existing canonical detector identity, including its Dispatch-copy suppression, but test overlapping scans and transcript compaction before promising lifetime stability. A changed question under an old identity must remain a conflict.
A-003 REJECT - A wrong closure needs an explicit owner-authorized correction in the same history. Creating another ask does not correct the false historical match.
A-004 QUALIFY - The coordinator remains responsible for presenting the computed view, but a prompt is not enforcement. Only confirmed visible output may advance last-shown state; an uncertain presentation remains pending. C's proposed receipt mechanism still needs proof.
A-005 QUALIFY - Silent automatic checks are required by the brief, but the actual output surface must demonstrate a successful zero-text turn. None of these documents establishes that live behavior.
A-006 REJECT - Missing and inconsistent source times are possible. Preserve them, return a null duration with a reason, and satisfy the separate one-record requirement without substituting discovery time.
A-007 REJECT - Unstated tolerance for a scan interval is not a correctness guarantee. Specify observation time and a bounded healthy detection delay, refresh evidence before rendering, and label incomplete views; do not call an old view current.

## Point stance table
| ID | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | B | 90 | Metadata pins the checked commit without changing ledger syntax. |
| S-002 | TIE | 95 | All cover the requested design sections; heading numbers do not change correctness. |
| S-003 | B | 95 | Decisions include evidence and a concrete condition that would overturn them. |
| S-004 | B | 95 | Root-cause table separates detection, delivery, evidence loss and false closure. |
| S-005 | C | 95 | Storage section collects locking, retries, replication and evidence-preserving repair. |
| S-006 | A | 90 | Requirement table directly links each obligation to the seed criteria. |
| S-007 | C | 85 | Risk estimates are explicitly estimates, not measured rates. |
| S-008 | A | 85 | Separate numbered invariants are easier to turn into test assertions. |
| S-009 | C | 85 | Acceptance checks cover origin proof, corruption, import and presentation boundaries. |
| S-010 | TIE | 85 | A/B show envelopes; all examples still use placeholder hashes rather than complete valid fixtures. |
| S-011 | B | 85 | Focused owner questions avoid C's unrelated edit-process note. |
| S-012 | B | 90 | Dense source citations and explicit unchecked claims make independent verification easier. |
| C-001 | C | 90 | Local answer truth stays independent of the corruptible delivery index. |
| C-002 | A | 90 | Closed status-changing vocabulary and open annotations avoid blocking on harmless extensions. |
| C-003 | TIE | 80 | C supplies stronger evidence fields; B better fits minimal syntax. |
| C-004 | C | 90 | Semantic-key retry checks distinguish duplicates from conflicting reuse. |
| C-005 | TIE | 80 | C gives one local file; A's distinct filenames avoid branch collisions if committed. |
| C-006 | C | 95 | Local durability then replayable import avoids a central dependency for recording. |
| C-007 | C | 90 | Private answer files are not automatically published or committed. |
| C-008 | C | 95 | Direct answer context prevents unrelated human conversation closing the sole open question. |
| C-009 | C | 90 | Existing identities avoid relay-body changes and short-code collision policy. |
| C-010 | C | 95 | Each explicit question-to-answer mapping saves its own exact answer span. |
| C-011 | C | 90 | Expected question hash is checked before closure; conflicting identity reuse cannot replace content. |
| C-012 | C | 95 | Trusted origin proof is stronger than prefixes or a caller-supplied coordinator name. |
| C-013 | C | 95 | Unproved origin blocks closure instead of silently treating filtered text as human. |
| C-014 | TIE | 85 | Keep detector-canonical tool-use identity; no Dispatch result alone proves an owner answer. |
| C-015 | C | 90 | Withdrawal requires scoped owner evidence and the expected question hash. |
| C-016 | TIE | 85 | First valid closure is reasonable; none provides a sufficient false-closure correction path. |
| C-017 | C | 80 | Existing watcher avoids another notifier; acknowledgement ownership and host readiness remain unresolved. |
| C-018 | C | 95 | Hash includes newly outstanding questions and displayed changes, excluding scan noise. |
| C-019 | C | 95 | Visible presentation is distinct from mailbox acceptance or command printing. |
| C-020 | C | 100 | Empty state is saved without an automatic empty-decision notice. |
| C-021 | C | 90 | Narrow addition plus all cross-reference updates preserves existing sweep formatting rules. |
| C-022 | C | 90 | Only successful automatic checks qualify; stale sources, failures and ordinary conversation remain ordinary. |
| C-023 | B | 85 | Extending existing ask commands is smaller than a new package or unnamed operator operations. |
| C-024 | C | 95 | Shared reader reports source sequences, completeness and problems, not just rows. |
| C-025 | C | 95 | Stable response identity, expected hash and distinct failures define a safe retry contract. |
| C-026 | B | 80 | Optional provisional recommendation fields fit the seed better than C's required external configuration detail. |
| C-027 | A | 90 | Explicit default hiding protects the human comparison from recommendation exposure. |
| C-028 | C | 85 | Later versioned classification does not rewrite original question evidence. |
| C-029 | TIE | 95 | A meets one-record timing; C handles missing or negative times. Merge both. |
| C-030 | C | 95 | Refusal preserves exact words; bounded files and warning thresholds make resource exhaustion explicit. |
| C-031 | C | 95 | Missing newline stays uncommitted instead of becoming accepted evidence on the next append. |
| C-032 | C | 95 | Corruption blocks mutation and closing; last verified history remains available as degraded evidence. |
| C-033 | C | 90 | Preserved original, validated replacement and same-key replay define an explicit repair boundary. |
| C-034 | C | 95 | Malformed delivery state stops relay; labeling a possible duplicate does not prevent one. |
| C-035 | C | 95 | Short-write handling, synchronization and no nested locks provide the strongest durability contract. |
| C-036 | TIE | 85 | B/C restrict paths and permissions; C's exact Coordinator lookup still needs integration proof. |
| C-037 | B | 95 | Explicitly removes the contradictory fifteen-minute repeat rule; C only addresses shared writes. |
| C-038 | TIE | 85 | A adds concurrency load; B adds generated authority cases; C adds crash-boundary checks. |
| X-001 | C | 100 | C durably accepts empty lists without printing the forbidden empty notice. |
| X-002 | TIE | 85 | B/C keep ordinary direct-reply formatting; the exemption is for automated checks. |
| X-003 | C | 95 | A missing newline is not permission to commit uncertain answer bytes. |
| X-004 | TIE | 100 | B/C refuse oversized input rather than shorten the owner's verbatim answer. |
| X-005 | C | 90 | Acknowledged import before retirement combines local answer authority with retained Coordinator history. |
| X-006 | C | 95 | Existing filter checks text and metadata, not independent human-origin proof. |
| X-007 | C | 95 | A sole open question still does not make a context request an answer. |
| X-008 | C | 75 | Reuse watcher machinery, but prove ledger changes can pass its currently unseeded path. |
| X-009 | C | 90 | Owner-source evidence and preserved narrower routes are stronger than relay refusal or a name argument. |
| X-010 | C | 90 | Saving answers in a checkout does not authorize committing private answer text. |
| X-011 | TIE | 50 | C disputes taxonomy attribution; issue body was not independently checked in this round. |
| X-012 | TIE | 100 | B/C include new questions in the changed outstanding list. |
| X-013 | B | 90 | Smaller envelope and existing ask surface better fit minimal syntax. |
| X-014 | TIE | 95 | A/C avoid B's inconsistent fifth-versus-sixth sub-bullet wording. |
| X-015 | TIE | 95 | No variant actually specifies correcting a false historical closure. |
| X-016 | C | 90 | No automatic commit avoids A's tracked-but-never-staged source-file ambiguity. |
| X-017 | C | 90 | A single durable last-shown hash has an explicit consumer and confirmation rule. |
| X-018 | C | 90 | Existing watcher state carries project/Run scope instead of one global view-state filename. |
| X-019 | C | 95 | A mandatory prefix cannot prove an unprefixed record came from a person. |
| X-020 | TIE | 95 | Detector already suppresses marker copies; C must retain Dispatch identity, not marker identity. |
| X-021 | C | 90 | Registered worktrees locate sources without depending on corruptible delivery-index pointers. |
| A-001 | C | 85 | Local-disk boundary, short-write handling and sync qualify the shared append assumption. |
| A-002 | TIE | 85 | No variant proves identity stability through compaction; existing Dispatch suppression narrows the alleged gap. |
| A-003 | TIE | 95 | All lack an owner-authorized correction of the original false closure. |
| A-004 | C | 80 | Presentation receipts improve the contract, but actual output enforcement remains unproved. |
| A-005 | B | 90 | B explicitly requires a live silent-turn check before release. |
| A-006 | C | 95 | Missing or negative source times yield null and a reason rather than invented latency. |
| A-007 | TIE | 95 | None states an acceptable end-to-end answer-observation delay or proves immediate freshness. |

## Unique contributions worth keeping
U-001 - Keep Variant A's read-time authority validation so a future defective writer cannot silently close a question.
U-002 - Keep Variant A's separation of status-changing events from harmless annotations; unknown closing semantics must stop mutation.
U-003 - Keep Variant A's source-record lookup and exact-text check, with C's additional origin proof.
U-004 - Keep Variant A's default separation of recommendations from the human's outstanding-question view during comparison trials.
U-005 - Keep Variant A's separation between recorded evidence and scorer-computed agreement; do not store mutable scores as answers.
U-006 - Keep Variant A's refusal to overwrite divergent replicas, adapted to C's unchanged-event import contract.
U-007 - Keep Variant A's explicit integrity inspection and closure audit, without assuming the proposed command exists today.
U-008 - Keep Variant A's explicit owner-message route for resolving ambiguous matches, with full source evidence.
U-011 - Keep Variant B's end-to-end broken-link trace, after correcting any claim that contradicts current code.
U-012 - Keep Variant B's scoped replacement of the existing repeated-report rule, not a broad rewrite of worker approvals.
U-013 - Keep Variant B's existing-module budget constraint and measure the added work before release.
U-014 - Keep Variant B's concrete tests that would overturn each design choice.
U-015 - Keep Variant B's coordinator-text prefix only as an additional rejection signal, never proof of human origin.
U-016 - Keep Variant B's preservation of damaged delivery bytes, but combine it with C's refusal to relay from broken state.
U-017 - Keep Variant B's distinct damaged-versus-unchanged command outcomes; move last-shown advancement to confirmed presentation.
U-018 - Keep Variant B's generated automated-input tests and non-closing reader tests; add unprefixed injection and origin-proof cases.
U-019 - Keep Variant C's real-host human-origin release gate and explicit limit against hostile same-user processes.
U-020 - Keep Variant C's durable pending presentation and distinction between visible output and mailbox receipt.
U-021 - Keep Variant C's missing-source completeness warning; retain imported history rather than report empty success.
U-022 - Keep Variant C's retry identity and conflicting-body refusal, after defining flag keys and private conflict preservation.
U-023 - Keep Variant C's rule that a person's request for context is not an answer.
U-024 - Keep Variant C's missing-time and clock-skew warnings, together with a self-contained answer timing record.
U-025 - Keep Variant C's dashboard response identity, expected question hash and distinct refusal results; preserve client input on failure.
U-026 - Keep Variant C's failed-attempt history and missing-not-zero measurements as optional adapter data until external contracts settle.
U-027 - Keep Variant C's later, versioned classification without inventing category values.
U-028 - Keep Variant C's early size warning and explicit no-deletion rule; treat the proposed thresholds as unmeasured design choices.

Verification limits: This round read all requested source documents and checked selected detector, delivery, watcher and worker-contract code. It did not run tests, inspect live host receipts, confirm the external taxonomy issue, measure performance or exercise dashboard writes. The main release risk is enabling automatic closure or suppression before origin and visible-presentation evidence actually work.
