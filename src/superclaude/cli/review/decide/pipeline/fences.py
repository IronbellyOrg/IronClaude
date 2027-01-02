"""The JSON body of a model reply that has a code fence or words around it."""

import json
import re

_BLOCK = re.compile(r"^```(?:json)?[ \t]*\n(.*?)\n```[ \t]*$", re.M | re.S)


def unfence(text: str) -> str:
    """The one fenced block of a reply; else the object a reply starts with, when no other
    object follows it; else the reply itself with a fence at either end removed."""
    blocks = _BLOCK.findall(text)
    if len(blocks) == 1:
        return blocks[0]
    body = re.sub(r"\A\s*```(?:json)?\s*|\s*```\s*\Z", "", text).lstrip()
    if body.startswith("{"):
        try:
            end = json.JSONDecoder().raw_decode(body)[1]
        except (ValueError, RecursionError):
            return body
        if "{" not in body[end:]:
            return body[:end]
    return body
