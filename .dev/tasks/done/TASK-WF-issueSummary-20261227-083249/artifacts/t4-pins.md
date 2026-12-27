# Action pins (issue 1788, task 4)

Each commit was read with `git ls-remote https://github.com/<action> refs/tags/<tag> 'refs/tags/<tag>^{}'`. None printed a `^{}` line, so each tag points straight at the commit.

| Action | Tag | Commit |
|---|---|---|
| actions/checkout | v4 | 11d5960a326750d5838078e36cf38b85af677262 |
| actions/download-artifact | v4 | d3f86a106a0bac45b974a628896c90dbdf5c8093 |
| actions/setup-node | v4 | 49933ea5288caeca8642d1e84afbd3f7d6820020 |
| actions/upload-artifact | v4 | ea165f8d65b6e75b540449e92b4886f43607fa02 |
| astral-sh/setup-uv | v10.3.2 | 07a047e608db84b3d8c06cd9a7c7dcc9c355c18e |
