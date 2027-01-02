# The `.dev` repository

`.dev/` (working records: task plans, reviews, evidence) lives in its own private repository,
`IronbellyOrg/IronClaude-dev`, mounted here as a submodule at `.dev` (issue 1442).

To move another project's `.dev`, see [the migration guide](dev-repository-migration.md).

## Fetch it

After a clone, and in every new worktree:

    git submodule update --init --checkout .dev

You need read access to the private repository. `.gitmodules` sets `update = none` for `.dev`, so that
installing from a git address skips the private repository. Because of that setting a plain
`git submodule update` (with or without `--init`) prints `Skipping submodule '.dev'`, exits 0 and
neither fetches nor moves `.dev`: always pass `--checkout`.

## Without it

The code builds without `.dev`. Tests that need files from `.dev` skip and name the command
above. Hosted checks cannot fetch the private repository without an added credential, so
those tests are skipped there. `superclaude` commands refuse to write into an unfetched `.dev`.

## Staging records

Records stay always staged, inside the `.dev` repository:

    git -C .dev add tasks

Staging is not committing. A worker commits on a `.dev` branch named like its own feature
branch, and pushes it, only when its permission covers that; otherwise the coordinator does.
The coordinator merges the branch. Commit and push `.dev` records before removing a
worktree: a forced removal loses unpushed commits inside `.dev`.

## Worker in a worktree where `.dev` is not fetched

Run the fetch command before writing anything under `.dev`. Plain files written into an
unfetched `.dev` do not show in `git status`, and an unforced `git worktree remove` deletes
them.

If `.dev` already holds files, the fetch refuses and leaves them as they were. Move the
folder aside into a new folder of its own, fetch, then copy the files back without
overwriting a fetched one:

    aside=$(mktemp -d ../dev-aside.XXXXXX)
    mv .dev "$aside/dev"
    mkdir .dev
    git submodule update --init --checkout .dev
    cp -an "$aside/dev/." .dev/
    echo "$aside"

Compare anything that was not copied, and keep that folder until you have.

## A branch made before the move

Merging the development branch into a branch that changed tracked `.dev` files conflicts,
and git moves the submodule to `.dev~<branch>`. Take the `.dev` changes off the branch first.
Commit your work, then:

    git fetch origin
    base=$(git merge-base origin/integration HEAD)
    save=$(mktemp -d ../dev-branch.XXXXXX)
    git diff --name-status --no-renames $base HEAD -- .dev > "$save/changes.txt"
    git diff --name-only -z --no-renames --diff-filter=d $base HEAD -- .dev | tar --null -cf "$save/files.tar" -T -
    git diff --name-only -z --no-renames --diff-filter=d --relative=.dev/ $base HEAD > "$save/files.list"
    git restore --source=$base --staged --worktree -- .dev
    git commit -m "chore: take .dev changes off this branch before the move"
    git merge origin/integration

Then move the plain files that are left aside and fetch:

    mv .dev "$save/dev"
    mkdir .dev
    git submodule update --init --checkout .dev
    cp -an "$save/dev/." .dev/

Put the branch's changes into the `.dev` repository:

    tar -xf "$save/files.tar" --strip-components=1 -C .dev
    git -C .dev status
    git -C .dev diff

The extracted files replace the fetched ones, so read that output and keep any newer change
that was already in the `.dev` repository. For each line of `$save/changes.txt` that starts
with `D`, run `git -C .dev rm` on the path without its `.dev/` prefix, if the deletion is
still wanted. Then, on a `.dev` branch named like yours, stage every file the branch changed,
in any folder, and commit:

    git -C .dev switch -c "$(git branch --show-current)"
    git -C .dev --literal-pathspecs add -f --pathspec-from-file="$(realpath "$save/files.list")" --pathspec-file-nul
    git -C .dev commit -m "docs: carry over .dev changes from $(git branch --show-current)"

Push that branch as under "Staging records".

## Files from old branches

When `.dev` moved, `.dev` files that existed only on older branches were stored in one commit
with no parent, at `refs/archive/old-branches` in the `.dev` repository. A normal clone or
submodule fetch does not download it. To get it back:

    git -C .dev fetch origin refs/archive/old-branches
    git -C .dev show FETCH_HEAD:branches/INDEX.tsv

`branches/INDEX.tsv` lists each file, its branch and where the copy is. To read one:

    git -C .dev show FETCH_HEAD:branches/<branch name>/<path>
