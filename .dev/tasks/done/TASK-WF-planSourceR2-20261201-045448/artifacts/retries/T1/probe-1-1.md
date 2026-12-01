0f14d030021d47cc44d208467d1fec2186a9f35a
## Family paths-named-github-prefix (from review r1-1, finding F1.1)
defect form: a character-strip call whose character set contains "." is applied to both ends of a token, so a leading dot of a repository path is removed.
command: grep -n -F -e 'strip(' -- scripts/complexity_facts.py
before:
43:    parts = [p for p in path.strip().removeprefix("./").split("/") if p]
70:        token = token.strip("`'\"()[]{}<>,;.!?*")
71:        token = _LINE_SUFFIX.sub("", token).rstrip(".,;)")
173:        first = (done.stderr.strip().splitlines() or ["gh failed"])[0]
coupled sites: scripts/complexity_facts.py:70 (the strip), :71 (the line-suffix and rstrip, same token), :31 (_PATH_ROOTS holding .github/), :73 (the startswith test that depends on the first character).
after:
43:    parts = [p for p in path.strip().removeprefix("./").split("/") if p]
71:        token = token.lstrip("`'\"([{<*").rstrip("`'\")]}>,;.!?*:")
72:        token = _LINE_SUFFIX.sub("", token).rstrip("`'\")]}>,;.!?*:")
174:        first = (done.stderr.strip().splitlines() or ["gh failed"])[0]
