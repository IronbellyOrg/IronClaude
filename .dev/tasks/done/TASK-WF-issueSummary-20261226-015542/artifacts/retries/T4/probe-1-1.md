abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
family: same-stop-both-files
defect form: a command entry that the shared-stop table lists, whose "File and step" line names no file of the skill, although the section says "its command entry names the skill's file as well"
command: grep -n -e 'The skill holds the same stop' docs/designs/decide-call-sites.md
before:
118, 148, 158, 168, 188, 198, 208, 218: the entries P-1, P-4, P-5, P-6, P-8, P-9, P-10 and P-11 name the skill's file with this sentence
no hit for the entries P-12 (line 228), P-13 (238), P-15 (258), P-16 (268), P-17 (278), P-18 (288), P-23 (338), P-24 (348), P-25 (358), P-26 (368), P-27 (378) and P-28 (388), all listed in the shared-stop table: 12 SITE lines (the review named 11; P-13 is the same form)
no hit for P-14, P-29 and P-33, which name a skill file in other words: not sites
coupled sites: the shared-stop table rows of the 12 entries (lines 515 to 527), which hold the skill line each entry will name; the sentence at line 502
family: coverage-never-asks
defect form: a coverage row that says a skill folder "never asks the user anything" although a file of the folder puts a question to a person or shows a person two or more ways on
command: grep -n -e 'never asks the user anything' docs/designs/decide-call-sites.md
before:
487: sc-release-pipeline-protocol. SKILL.md line 79 "Keep testing's decision question last on escalation" and line 60 "Preserve its escalation for the person": the pipeline shows the question of entry P-18 again. SITE. Line 73 (the Coder request) tells the person to merge one named request and waits: one action, no question, no options: not a site
488: sc-release-prep-protocol. SKILL.md line 107 "Stop at the owner's hand merge" is a wait for a merge with no question; line 115 forbids asking; line 114 says the owner may type another version, which is the owner's own input and no question of the skill: not a site
489: sc-release-protocol. SKILL.md line 45 (stop `NOT_ANCESTOR`) tells the person two ways on: "merge it back into the development branch, promote again and test again, or take it to the owner". SITE. Lines 30, 47, 91 and 110 are waits for an approval or the owner's merge with no question and no options: not sites
494: sc-sweep-protocol. Read of SKILL.md found no question and no options: not a site
497: sc-validate-tests-protocol. Lines 92 and 268 use "escalate" for a change of tier, not for a person: not a site
the other hits (lines 60 to 105) are rows of the command table of Task 2, which speak of the command file itself: not in this family
coupled sites: the shared-stop table row of P-18 (line 521); the places ledger, which has no row for the two release folders' lines; the command table rows of `release-pipeline.md` and `release.md` (lines 90 and 94), which speak of the command file only and stay
family: citation-same-sentence
defect form: an entry that says a second file holds the same sentence or rule as the cited line when the second file states it in other words
command: grep -n -e 'same sentence' -e 'same rule' -e 'says the same' -e 'holds it' docs/designs/decide-call-sites.md
before:
502: the section sentence of family same-stop-both-files ("holds it" is about the table): not a site
994: entry P-81, "The same rule is in" surface-enumeration.md lines 53 and 64. Line 53 reads "Uncertain same-name custom ownership needs clarification, not blanket rejection/deletion" and line 64 "Ask one targeted clarification": the same rule: not a site
1054: entry P-87, remediation-handoff.md "holds it in lines 69 and 177". Line 70 of deviation-taxonomy.md holds the sentence; lines 69 and 177 state the choice in other words. SITE
1124: entry P-94, "The same rule is in" adversarial-integration.md line 117, which reads "if `--interactive`, prompt user to confirm or abort": not a site
1224: entry P-104, run-monitor-summarize.md line 91 "says the same". Line 91 reads "Then offer: re-run with different settings, or run the recommended next command", the same offer in other words. SITE (reworded to "states the same offer")
coupled sites: the rows of these entries in artifacts/t4-claims.md
after (all three families, same commands, run after the fix):
same-stop-both-files: 20 hits, lines 118, 148, 158, 168, 188, 198, 208, 218, 228, 238, 258, 268, 278, 288, 338, 348, 358, 368, 378 and 388: the 12 SITE entries now name the skill's file and the line that their shared-stop table row gives.
coverage-never-asks: in the skill table three hits remain, lines 488 (sc-release-prep-protocol), 494 (sc-sweep-protocol) and 497 (sc-validate-tests-protocol); the hits at lines 465 to 478 are folders of Task 3. The row of sc-release-pipeline-protocol now holds P-18 and the row of sc-release-protocol holds the new entry P-112. The P-18 row of the shared-stop table names the pipeline file, lines 79 and 60. The ledger has ten new rows for the three release folders (two P-18, one P-112, seven ruled out with reasons), and a paragraph under the skill table says that a wait for a merge or an approval in the three release skills is not counted. The command table hits (lines 62 to 104) are unchanged.
citation-same-sentence: hits at lines 504, 996, 1056 and 1126. Line 1056 (entry P-87) keeps "The same sentence is in" for deviation-taxonomy.md line 70 only and now says remediation-handoff.md "states the same choice in other words"; entry P-104 no longer matches and says "states the same offer in other words". Lines 504, 996 and 1126 are the non-sites listed above.
