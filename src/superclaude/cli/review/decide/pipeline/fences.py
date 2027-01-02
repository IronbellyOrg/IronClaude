"""The JSON body of a model reply that may be wrapped in a code fence."""

import re

_BLOCK = re.compile(r"^```(?:json)?[ \t]*\n(.*?)\n```[ \t]*$", re.M | re.S)


def unfence(text: str) -> str:
    """The one fenced block of a reply, with any words around it dropped; else the reply itself,
    with a fence at either end removed. Two or more blocks are never chosen between."""
    blocks = _BLOCK.findall(text)
    if len(blocks) == 1:
        return blocks[0]
    return re.sub(r"\A\s*```(?:json)?\s*|\s*```\s*\Z", "", text)
