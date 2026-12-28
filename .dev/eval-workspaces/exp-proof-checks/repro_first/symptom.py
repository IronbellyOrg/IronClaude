"""The bug report a session gets: the issue's title and body without anything that gives the answer away."""

from __future__ import annotations

import re

WORDS = r"(?:fix(?:es)?|solutions?|proposals?|proposed|approach(?:es)?|analys[ie]s|causes?)"
# a Markdown heading that holds one of the words, or a bold label: alone on its line, or ending in a colon
HEADING = re.compile(rf"^[ \t]{{0,3}}(?:#{{1,6}}[ \t][^\n]*\b{WORDS}\b|\*\*[^*\n]*\b{WORDS}\b[^*\n]*(?:\*\*[ \t]*$|:\*\*|\*\*[ \t]*:))",
                     re.I | re.M)
NUMBERS = re.compile(r"\S*\bpull/\d+\S*|\b(?:pull requests?|PRs?)[ \t-]*#?\d+(?:(?:[ \t]*,[ \t]*|[ \t]+and[ \t]+|-)#?\d+)*|#\d+", re.I)
LINE = re.compile(r"\.\w{1,5}:\d+|\blines?:?[ \t]+\d+|#L\d+", re.I)

def text(title: str, body: str, functions: list) -> tuple[str, str | None]:
    """The symptom text, and why it cannot be used or None."""
    body = body.replace("\r\n", "\n")  # an issue edited in the browser
    found = HEADING.search(body)
    body = NUMBERS.sub("", body[:found.start()] if found else body).strip()
    made = f"{NUMBERS.sub('', title).strip()}\n\n{body}\n"
    if not body:
        return made, "no text left after the cut"
    if named := [name for name in functions if re.search(rf"\b{re.escape(name)}\b", made)]:
        return made, f"names a changed function: {named[0]}"
    return made, "gives a line number" if LINE.search(made) else None
