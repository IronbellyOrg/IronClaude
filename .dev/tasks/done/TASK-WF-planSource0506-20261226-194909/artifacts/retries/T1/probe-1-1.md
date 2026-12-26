f6791b65da2bd848b050f1b28101febab6194be9
family: docstring-times
defect form: a sentence in collect.py says that only `assistant` lines are used for the times, while the code takes the first and last time from every line that has one (as the task text asks).
command: grep -n -F -e 'assistant' -e 'timestamp' -- .dev/eval-workspaces/exp-finding-followups/collect.py
before:
18:    """Reply, served models, tokens, times and tool calls of one record; only `assistant` lines are used for them."""
27:    said = [line for line in lines if line.get("type") == "assistant" and isinstance(line.get("message"), dict)]
45:    stamps = [line["timestamp"] for line in lines if line.get("timestamp")]
coupled sites: none in collect.py besides line 18 (the module docstring at lines 1-4 names no line type). test_collect.py:86 asserts a time taken from a `user` line and agrees with the code.
after:
18:    """Reply, served models, tokens and tool calls from the `assistant` lines of one record; times from every line."""
27:    said = [line for line in lines if line.get("type") == "assistant" and isinstance(line.get("message"), dict)]
45:    stamps = [line["timestamp"] for line in lines if line.get("timestamp")]
