3bdd52c763fdfb0268c9d4b337b6b1277312a976
family=refusal-name-cap
form: request text repeated uncut in a refusal reason
search: grep -n -E "ValueError\(.*\{(family|name)" src/superclaude/skills/ccsession-tag/models.py src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
before:
src/superclaude/skills/ccsession-tag/models.py:490:        raise ValueError(f"{name} is missing or not a number of tokens (got {raw!r})")
src/superclaude/skills/ccsession-tag/models.py:669:                raise ValueError(f"{slot} is not set (needed by {name})")
src/superclaude/skills/ccsession-tag/models.py:730:            raise ValueError(f"{name} is not defined")
src/superclaude/skills/ccsession-tag/models.py:814:        raise ValueError(f"no slot holds a {family} model")
coupled: the slot spelled in "is not a slot of any tier" is bounded by its pattern; unavailable() names a tier from the data file, not request text
after:
src/superclaude/skills/ccsession-tag/models.py:490:        raise ValueError(f"{name} is missing or not a number of tokens (got {raw!r})")
src/superclaude/skills/ccsession-tag/models.py:669:                raise ValueError(f"{slot} is not set (needed by {name})")
src/superclaude/skills/ccsession-tag/models.py:730:            raise ValueError(f"{name} is not defined")
src/superclaude/skills/ccsession-tag/models.py:815:        raise ValueError(f"no slot holds a {family[:128]} model")
