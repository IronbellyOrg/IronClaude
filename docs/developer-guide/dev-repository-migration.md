# Move a project's `.dev` into its own repository

## In plain words

Background: `.dev` holds working records. `scripts/dev_repo_migrate.py` prepares their move into a
private repository mounted as a submodule (a separate repository shown as the folder `.dev`).
What each answer does: No answer needed.
Risks: a removed worktree can lose unpushed `.dev` commits and new or ignored `.dev` files. The old
history stays in the code repository, so a public repository stays public.

Which projects move, and in what order, is the owner's decision. The script changes nothing in the
project, never uses the network, and only prints the commands that create, push or untrack. It comes
from the IronClaude repository; run it from a checkout of that repository and point `--repo` at the
project. It needs git 2.40 or newer.

## Before you start

- Get the owner's go for this project, including for a private repository.
- Remove any `.dev/.github/` folder on the base branch: in the new repository it would be a live
  workflow. The script refuses it.
- Fetch every branch: `git fetch --all --prune`.
- Check open pull requests by hand with `gh pr list`, including those from forks: a fork's branch is
  not in your clone, so the script cannot see its `.dev` changes.
- In every checkout, commit on a branch or move out every uncommitted `.dev` file, ignored ones
  included, and every stash that holds `.dev` work. The script carries none of it.
- Try creating and removing a worktree on a throwaway copy that has a `.dev` submodule. **Removing a
  worktree can lose unpushed commits inside `.dev`, and `git worktree remove` deletes new and ignored
  `.dev` files even without `--force`.**

## Dry run

`--base` is the branch whose `.dev` moves, often the development branch, not the default one.

```sh
python3 scripts/dev_repo_migrate.py --repo <project> --base origin/<development branch>
```

It prints the base commit and its `.dev` tree, branches ahead of the base that change `.dev`, and
these entries:

| Entry | Meaning |
|---|---|
| `local:<checkout>:<path>` | uncommitted, ignored or hidden `.dev` work; blocks `--write` |
| `stash:<id>` | a stash holding `.dev` work; blocks `--write` |
| `branch:<ref>` | a branch with `.dev` changes; needs a line in the handling file |

## The handling file

One `KEY-or-pattern<TAB>handling` line per branch entry; `*` matches any text, `#` starts a comment.
The handling `archive` copies the branch's changed files to `refs/archive/old-branches` in the new
repository. Any other text only records what you decided.

```text
branch:origin/feature-a	archive
branch:origin/old-*	nothing to keep, checked by <name>
```

## Build the new repository

```sh
python3 scripts/dev_repo_migrate.py --repo <project> --base origin/<development branch> \
  --write --handling <file> --out <new folder outside the project> --dev-repo <OWNER/NAME>
```

This builds `<out>/dev-repo`, compares it with the base `.dev` and writes `<out>/next-steps.md`.
Keep `<out>`: the steps keep old folders there.

## The steps a person runs

Follow `<out>/next-steps.md` in order: check again, review the copied ignore rules and checks, create
and push the private repository, stop tracking and add the submodule, update each checkout.

Review before the push: ignore rules in the project's top-level files do not follow (a `.gitignore`
already inside `.dev` is kept), and `evidence-guard.yml` checks out and runs
`IronbellyOrg/IronClaude` at one pinned commit. To update the pin, review the newer commits, then
replace the `ref:` value with their full commit SHA, never a branch name.

## Get `.dev` in a clone or a new worktree

<!-- run:clone -->

```sh
git clone <project url> <folder> &&
git -C <folder> submodule update --init --checkout .dev
```

In a new worktree, or a clone made without that second command:

<!-- run:fetch -->

```sh
git submodule update --init --checkout .dev
```

## Recover a missing, empty or unfetched `.dev`

Missing or empty folder:

<!-- run:missing -->

```sh
git submodule sync .dev && git submodule update --init --checkout .dev
```

The folder already holds files and the fetch refuses. This keeps them, fetches, copies back only
what is missing, and lists what differs for you to compare:

<!-- run:holding -->

```sh
aside=$(mktemp -d ../dev-aside.XXXXXX) &&
mv .dev "$aside/dev" &&
mkdir .dev &&
git submodule update --init --checkout .dev &&
{ cp -an "$aside/dev/." .dev/; diff -rq -x .git "$aside/dev" .dev; echo "kept: $aside"; }
```

## Undo

The exact commands are under "Undo" in `<out>/next-steps.md`. In short: before the push to the new
repository, delete `<out>`. After it, commit and push the `.dev` records, move each `.dev` folder
aside and keep it, then `git revert <move commit>`. Do not copy newer records back into the code
checkout, where a public commit could pick them up.

Never use `git submodule deinit` for this: it deletes ignored files without a warning.

## After the move

- Fix checks and tests that read `.dev`: without the submodule fetched they see an empty folder.
- Reword the project's own "always staged" rule: records are staged with `git -C .dev add`.
- Remove top-level ignore rules for `.dev` paths that now live in the new repository.
- Commit and push `.dev` before removing any worktree.

## A branch made before the move

Merging the development branch into a branch that changed tracked `.dev` files conflicts. Take the
`.dev` changes off the branch first. Commit your work, then:

<!-- run:old-branch -->

```sh
git fetch origin &&
base=$(git merge-base origin/<development branch> HEAD) &&
save=$(mktemp -d ../dev-branch.XXXXXX) &&
git diff --name-status --no-renames $base HEAD -- .dev > "$save/changes.txt" &&
git diff --name-only -z --no-renames --diff-filter=d $base HEAD -- .dev | tar --null -cf "$save/files.tar" -T - &&
git diff --name-only -z --no-renames --diff-filter=d --relative=.dev/ $base HEAD > "$save/files.list" &&
git restore --source=$base --staged --worktree -- .dev &&
git commit -m "chore: take .dev changes off this branch before the move" &&
git merge origin/<development branch>
```

Then move what is left aside and fetch:

<!-- run:old-fetch -->

```sh
mkdir -p .dev && mv .dev "$save/dev" && mkdir .dev && git submodule update --init --checkout .dev
```

Copy back only what the new folder lacks, and compare the rest by hand. Never copy an older file over
a newer one:

<!-- run:old-copy -->

```sh
mkdir "$save/branch" && tar -xf "$save/files.tar" -C "$save/branch" &&
{ cp -an "$save/branch/.dev/." .dev/; cp -an "$save/dev/." .dev/; diff -rq -x .git "$save/branch/.dev" .dev; }
```

For each line of `$save/changes.txt` that starts with `D`, run `git -C .dev rm` on the path without
its `.dev/` prefix, if the deletion is still wanted. Then stage every file the branch added or changed
on a `.dev` branch named like yours, commit and push it:

<!-- run:old-commit -->

```sh
! grep -qz "^\.github/" "$save/files.list" &&
git -C .dev switch -c "$(git branch --show-current)" &&
git -C .dev --literal-pathspecs add -f --pathspec-from-file="$(realpath "$save/files.list")" --pathspec-file-nul &&
git -C .dev commit -m "docs: carry over .dev changes from $(git branch --show-current)" &&
git -C .dev push -u origin HEAD
```

Run these blocks in one shell (they share `$base` and `$save`), and keep `$save` until you have
compared everything.

## What does not move

The old history of `.dev` stays in the code repository. A public repository stays public: moving
`.dev` hides nothing already published.
