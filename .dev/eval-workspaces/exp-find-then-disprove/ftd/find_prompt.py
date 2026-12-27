"""The find prompt of arm B: the filling of its three slots. A pure function over text."""

import re

from .arm_a_prompt import PromptError

SLOTS = ("task_brief", "global_constraints", "diff")
_SLOT = re.compile("{(" + "|".join(SLOTS) + ")}")


def fill(template, brief, constraints, diff):
    """Fill the three slots in one pass, so a slot name inside a filled text stays as written."""
    if any(template.count("{" + name + "}") != 1 for name in SLOTS):
        raise PromptError("slots", "the template does not hold each of the three slots exactly once")
    values = dict(zip(SLOTS, (brief, constraints, diff)))

    def put(match):
        value = values[match.group(1)]
        return "\n" + value.rstrip("\n") if "\n" in value else value  # as arm A fills a slot

    return _SLOT.sub(put, template)
