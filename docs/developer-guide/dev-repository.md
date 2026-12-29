# The `.dev` repository

`.dev/` (working records: task plans, reviews, evidence) lives in its own private repository,
`IronbellyOrg/IronClaude-dev`, mounted here as a submodule at `.dev` (issue 1442).

## Fetch it

After a clone, and in every new worktree:

    git submodule update --init .dev

You need read access to the private repository.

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
folder aside, fetch, then copy the files back without overwriting a fetched one:

    mv .dev ../dev-aside
    mkdir .dev
    git submodule update --init .dev
    cp -an ../dev-aside/. .dev/

Compare anything that was not copied, and keep `../dev-aside` until you have.

## Files from old branches

When `.dev` moved, `.dev` files that existed only on older branches were stored in one commit
with no parent, at `refs/archive/old-branches` in the `.dev` repository. A normal clone or
submodule fetch does not download it. To get it back:

    git -C .dev fetch origin refs/archive/old-branches
    git -C .dev show FETCH_HEAD:branches/INDEX.tsv

`branches/INDEX.tsv` lists each file, its branch and where the copy is. To read one:

    git -C .dev show FETCH_HEAD:branches/<branch name>/<path>
