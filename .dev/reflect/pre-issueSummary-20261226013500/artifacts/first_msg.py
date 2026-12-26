"""Print the first user message of each helper transcript given (the brief it was started with)."""
import json
import sys

for path in sys.argv[1:]:
    for line in open(path):
        row = json.loads(line)
        if row.get("type") == "user":
            c = row["message"]["content"]
            if not isinstance(c, str):
                c = "\n".join(b.get("text", "") for b in c if isinstance(b, dict))
            print("#### " + path.rsplit("/", 1)[1])
            print(c)
            break
