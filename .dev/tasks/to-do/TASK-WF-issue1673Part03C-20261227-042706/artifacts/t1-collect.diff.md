# Task 1: the change of `collect.py`

`git diff --numstat` gives `2 2`: two changed lines, both inside `_event_fields`.

```diff
@@ -385,8 +385,8 @@ def _event_fields(raw):
         "kind": get("event"),
         "at": get("created_at"),
         "who": get("assignee", "login"),
-        "blocker": get("blocking_issue", "number"),
-        "blocker_repo": repo_of("blocking_issue"),
+        "blocker": get("blocked_by", "number"),
+        "blocker_repo": repo_of("blocked_by"),
         "number": get("source", "issue", "number"),
         "is_pull": isinstance(source, dict) and "pull_request" in source,
         "repo": repo_of("source", "issue"),
```
