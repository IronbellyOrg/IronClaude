# Reference searches made before removing the two shell scripts

Both searches ran on the unchanged tree (3584d954dd), before the files were deleted.

| Command | Result |
|---------|--------|
| `git grep -n -F 'githubhttps.sh' -- . ':!.dev' ':!.claude-audit'` | no hits (exit 1) |
| `git grep -n -F 'cleanup.sh' -- . ':!.dev' ':!.claude-audit'` | no hits (exit 1) |

No hit needed an update.
