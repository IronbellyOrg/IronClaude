"""Render collected items as Markdown."""
from .collector import collect

HEADER = "# Daily digest"


def render_item(item):
    return "- [{title}]({url})".format(**item)


def render(items=None):
    items = collect() if items is None else items
    lines = [HEADER, ""]
    for item in items:
        lines.append(render_item(item))
    return "\n".join(lines) + "\n"


def write_digest(path):
    with open(path, "w") as fh:
        fh.write(render())
