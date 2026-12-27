start=9a22ec1e2e4378e5c7aaf54e6a26827c58c8b633 tree=6e2be7a7e4a3ad0d4a69256ff0548fa6cbae3f3c review=r2-1
T11.AC1 unmet docs/developer-guide/dev-archive.md:135 F2.1
T11.AC2 met docs/developer-guide/documentation-index.md:42
T11.AC3 met tests/dev_archive/test_docs.py:264

F2.1 sev=blocking trigger=B2 ac=T11.AC1 at=docs/developer-guide/dev-archive.md:135 anchor=src/superclaude/cli/dev_archive/core.py:242 chk=n,y,n,n family=keep-list fix=delete "(it does keep an item in `pack`)", or say that such a mention keeps nothing in `pack` either, because an item is always at least one level below a folder directly under `.dev` (the fixed entries in the code still count) first=A2 origin=fix-induced: The new sentence says a mention of a folder directly under `.dev`, such as `.dev/issues`, keeps an item in `pack`. It does not. `pack` keeps an item only when the mentioned path is the item itself or lies inside it (core.py:242). `.dev` itself is refused as a source folder (core.py:182-183), so every item is deeper than such a mention. A read-only check confirmed it: `tests/test_progress.py:1057` names `.dev/issues`, yet the keep check returns nothing for an item under `.dev/issues`. A maintainer who trusts the sentence would expect `pack --remove-originals` to leave those folders' items in place, and it would pack and remove them.

F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
