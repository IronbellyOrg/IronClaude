56232d7a9cb7f78f052aeb2e2bfd04a53b0b120f

## family shell-cd-prefix
defect form: the command name of a command part is read as its first word, so a cd (and the search text of grep, a sed script, an echo) behind {, then, do, else, !, command, builtin or a NAME=value word is not recognised
command: grep -n -E name, skip, moved|name in \(|name == |bare\[1:\]|range\(1, len\(words\)\) .dev/eval-workspaces/exp-subtract-first/sides.py ; grep -n -F -e { cd  -e then cd  -e command cd  -e ! cd  .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
before:
205:            name, skip, moved = (bare[0] if bare else ""), set(), base
206:            args = [i for i in range(1, len(words)) if not bare[i].startswith(("-", "<", ">"))]
207:            if name in ("grep", "rg"):  # its search text, unless an option could take a word as its value
209:                                    for a in bare[1:]):
211:            elif name in ("sed", "awk") and args and "/" in bare[args[0]] and SCRIPT.fullmatch(bare[args[0]]):
213:            elif name in ("echo", "printf") and "|" not in (before, after):
217:            elif name == "cd":
363:                               else "" for name in ("stdout.jsonl", "stderr.log"))
coupled sites: every branch of shell() in sides.py that reads `name`, `args` or `bare[1:]` (grep and rg, sed and awk, echo and printf, cd); the lists ALLOWED and OUTSIDE of tests/test_sides.py
after:
207:            name, skip, moved = (bare[lead] if lead < len(bare) else ""), set(), base
209:            if name in ("grep", "rg"):  # its search text, unless an option could take a word as its value
213:            elif name in ("sed", "awk") and args and "/" in bare[args[0]] and SCRIPT.fullmatch(bare[args[0]]):
215:            elif name in ("echo", "printf") and "|" not in (before, after) and after != "(":  # `>(...)` is a program
219:            elif name == "cd":
365:                               else "" for name in ("stdout.jsonl", "stderr.log"))
350:    ("Bash", {"command": "if [ -d tests ]; then cd tests; cat ../a.py; fi"}), ("Bash", {"command": "{ cd tests; cat ../a.py; }"}),
351:    ("Bash", {"command": "A=1 command cd tests && cat ../a.py"}), ("Bash", {"command": "if true; then grep /var/ a.txt; fi"}),
372:    ("Bash", {"command": "{ cd /usr; cat ../home/x; }"}), ("Bash", {"command": "if true; then cd /usr; cat ../home/x; fi"}),
373:    ("Bash", {"command": "command cd /usr && cat ../home/x"}), ("Bash", {"command": "! cd /usr ; cat ../home/x"}),
375:    ("Bash", {"command": "{ cd /; cat home/x; }"}), ("Bash", {"command": "for f in a b; do cd /usr; cat ../home/x; done"}),

## family process-substitution
defect form: text is left out as written content although its target is a >(...) process substitution, which a program reads
command: grep -n -E targets .dev/eval-workspaces/exp-subtract-first/sides.py ; grep -n -F -e >( .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
before:
189:            targets = [w.lstrip(">") for w in words[1:] if not w.startswith("-") and w.lstrip(">")]
190:            fits = (found.group(2) and words and words[0] in ("cat", "tee") and "|" not in line and targets
191:                    and (words[0] == "tee" or ">" in line) and not any(bad(t, str(cwd), allowed=()) for t in targets))
214:                targets = [bare[i + 1] for i, word in enumerate(words[:-1]) if word in (">", ">>")]
215:                if targets and not any(bad(target, base, allowed=()) for target in targets):
coupled sites: the two places of shell() in sides.py that build `targets` (the here-document rule in here(), the echo and printf rule); the lists ALLOWED and OUTSIDE of tests/test_sides.py
after:
190:            targets = [w.lstrip(">") for w in words[1:] if not w.startswith("-") and w.lstrip(">")]
191:            fits = (found.group(2) and words and words[0] in ("cat", "tee") and "|" not in line and "(" not in line and targets
192:                    and (words[0] == "tee" or ">" in line) and not any(bad(t, str(cwd), allowed=()) for t in targets))
216:                targets = [bare[i + 1] for i, word in enumerate(words[:-1]) if word in (">", ">>")]
217:                if targets and not any(bad(target, base, allowed=()) for target in targets):
376:    ("Bash", {"command": "cat > >(bash) <<'EOF'\ncat /home/x\nEOF"}), ("Bash", {"command": "tee >(bash) <<'EOF'\ncat /home/x\nEOF"}),
377:    ("Bash", {"command": "echo '/home/x' > >(xargs cat)"}), ("Bash", {"command": "echo '/home/x' > n.txt > >(xargs cat)"}),
