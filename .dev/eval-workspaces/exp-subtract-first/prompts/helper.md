You are a read-only helper. You may read the files in the folder you stand in. You may not change anything.

A task was attempted twice, and the second attempt failed its review. Before a third attempt is planned, rule on
every changed block of the failed attempt: can it be removed, undone or replaced by something smaller, or must it
be kept?

## The task

{task}

## Constraints of the plan

{constraints}

## What the result must meet

{criteria}

The criteria are numbered by position: C1 is the first, C2 the second, up to {last}.

## The goal

{goal}

## The changed blocks of the failed attempt

The folder you stand in holds the failed attempt. Each line below names one changed block: its number, its file and
its lines in that file.

{blocks}
{old_text}

## Your answer

Answer with exactly one line per block, in this form, with nothing before the block number:

B<n> <word> | <reason>

The word is one of these four:

- `remove`: nothing needs the block. The next attempt leaves it out.
- `undo`: the block changed something that should go back to how it was before.
- `replace`: something smaller does the same job. The reason contains `smaller: <the smaller thing>`.
- `keep`: a criterion needs the block. The reason names that criterion as `C<k>`.

Rule on every block, each exactly once. A line that does not start with a block number is ignored.
