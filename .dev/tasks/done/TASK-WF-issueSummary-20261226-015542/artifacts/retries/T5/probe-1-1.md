bb22bdfec862ad06cc0ab607275970a28a9ba25f
family: topfive-reason
defect form: a sentence in a reason under 'The five to do first' that states something the source of that entry does not bear out
command: grep -n '^- P-[0-9]* (' docs/designs/decide-call-sites.md
before:
5 hits, the five reason lines
P-11: reason checked against the entry (the three cases of line 19 of issue.md); the last sentence is a judgement: not a site
P-33: says a wrong fix shows up in the next review round; at monitor level 1 nothing is edited or pushed (state-machine.md:78). SITE
P-68: reason restates the entry: not a site
P-50: names the rule that would have to change, as the entry's Cost line does: not a site
P-54: says a recommendation would be new help although the cited line says "Do not pick a side". SITE
coupled sites: the order of the top five, the group column and the ranks of the table
family: group-placement
defect form: a table row whose short setting or group differs from what its entry says, because the entry's Gain or Decide setting line has an unusual wording
command: grep for every 'Decide setting:' line that is not one of the six standard wordings, and every 'Gain:' line that does not start with high, small, none, little, 'Decide could' or 'as for' (the two greps are in /tmp/ic919/fix-t5.py)
before:
39 hits
P-6 (line 321): "the quick mode of issue 1140; the basic setting would also do" was shown as quick mode, group 5. SITE
P-49 (line 827): "Gain: already taken where the rules allow it" was placed in group 2. SITE
P-1, P-13, P-18, P-56, P-100 (deeper runs with a clause), P-27 (quick mode or deeper runs): shown as a setting that does not run today, which is what the entry says: not sites
P-4, P-7, P-25, P-35, P-49 (setting), P-58 (basic with a clause): shown as basic, which is what the entry says: not sites
P-15, P-24, P-28, P-31, P-75, P-79, P-81, P-89 ("none is suitable; the quick mode of issue 1140 at most"): shown as none is suitable: not sites
the other Gain hits state a gain in a full sentence and stay where the setting and the kind put them; P-13 says a further recommendation "adds little" and sits in group 5 for its setting: not sites
coupled sites: the ranks of every row after a moved row; the sentence on group 7
family: plain-english
defect form: an internal name in the ranking table that is explained only further down the file, in the entries
command: read of the 131 place titles in the table (lines 62 to 192)
before:
the titles use names of commands and tools that the entries explain at their first use: debate, brainstorm, ClickUp, iteration plan, recommender, audit, release split, release test and candidate, technical design, stop-rule variant, swarm, checking level, diagnosis, worktree, research run, business panel, monitor level 1, session, confidence, repair chain, worker (explained in 'Decide today'), crash, submodule, post-release run, plugin, reflect, release preparation, sweep report, classification tests. SITE (the whole table)
coupled sites: a column that names the command or skill of each row; a list above the table that explains each command in the words of its entry, and the other names in one paragraph
after (the three families, same commands, run after the fix):
topfive-reason: the five reason lines are now P-11, P-33, P-68, P-50 and P-65. The P-33 reason says the run makes no edit and no push at monitor level 1, so nothing later catches a wrong answer. P-54 left the five (it is in group 2) and P-65 took its place, with a reason drawn from its entry.
group-placement: the same hits; P-6 is shown as basic in group 2 and P-49 is in group 7 (gain already taken). The sentence on group 7 names both cases, and the sentence on group 6 says a script prompt with no gain is in group 7.
plain-english: the table has a column 'Command or skill'; above it a list explains each of 30 commands in the words of its entry, and one paragraph explains the other names.
