b12a8314f1111ea39bc166376a251b190f015042

## Family: repair-moves-unowned-files

defect form: a repair step tells the executor to move a file the task did not create.

command:

```
grep -rn -o -E -e 'Move each refused file[^.]*|capture --from[^.]*' -- src/superclaude/skills/sc-implement-protocol
```

before:

```
src/superclaude/skills/sc-implement-protocol/refs/evidence.md:23:Move each refused file into the spool and write its summary:
src/superclaude/skills/sc-implement-protocol/SKILL.md:145:capture --from` (`refs/evidence
src/superclaude/skills/sc-implement-protocol/SKILL.md:158:capture --from`, so no `evidence=` or `notes@` token names a refused file
```

coupled sites: SKILL.md Q1b and Q6b, refs/evidence.md Repair, the plugin copies, tests/skills/test_implement_evidence.py.
after:

```
src/superclaude/skills/sc-implement-protocol/refs/evidence.md:23:Move only a refused file that this task created, meaning one the start snapshot does not hold (`git cat-file -e "$start:<file>"` fails;
src/superclaude/skills/sc-implement-protocol/refs/evidence.md:29:never moved: take it off the check list, name it in no `evidence=` or `notes@` token and, if the task needs it as evidence, cite a summ
src/superclaude/skills/sc-implement-protocol/SKILL.md:145:only for a file this task created
src/superclaude/skills/sc-implement-protocol/SKILL.md:158:only files this task created
```
