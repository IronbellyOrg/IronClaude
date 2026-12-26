0e9be9c8464e14224af8001b77531a42e1af130f
family: field-read-twice
defect form: a field name of a GitHub reply (`errors`, `data`) is read in more than one place of collect.py
command: grep -n -E -e 'parsed\.get\("errors"\)|parsed\["data"\]' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
165:        if parsed.get("errors"):
167:        node = parsed["data"]
184:        if parsed.get("errors"):
186:        return parsed["data"]
coupled sites: none. `nodes`, `pageInfo`, `hasNextPage` and `endCursor` are each read once (in `_page_items`); no test reads `errors` or `data` through collect.py names.
after:
161:    if parsed.get("errors"):
163:    return parsed["data"]
