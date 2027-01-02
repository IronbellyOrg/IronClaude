"""Local code the lock command could build, for the lock trust gate (issue 1774).

Pure: it reads the parsed ``pyproject.toml`` table and nothing else. It lives
outside ``conflicts`` because it has to name URL schemes and source keys that the
core modules may not spell.
"""

import re
from ipaddress import ip_address
from urllib.parse import urlsplit

try:
    from packaging.requirements import Requirement
except ImportError:  # without it every requirement counts as local
    Requirement = None

# The lock command builds the project when it cannot read a requirement, and reads
# an archive file name as a local file. Numbers longer than _LONG_NUMBER overflow it.
_LONG_NUMBER = re.compile(r"\d{19}")
_ARCHIVE_NAME = re.compile(r"\.(?:whl|zip|tar(?:\.\w+)?|tgz|tbz|txz|tlz)$", re.I)
_HOST = re.compile(r"(?:[a-z0-9_-]+\.)*[a-z][a-z0-9_-]*")
_IPV4 = re.compile(r"(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)")
# The endings the lock command reads in an address: case matters, and a name must
# come before the ending. _ARCHIVE_NAME above is broader on purpose.
_ARCHIVE_PATH = re.compile(
    r"/[^/.][^/]*\.(?:whl|zip|tar|tgz|tbz|txz|tlz|tar\.(?:gz|bz2|xz|zst|lz|lzma))$"
)
_REMOTE_TARGETS = ("https://", "git+https://", "git+ssh://")
_SCHEME = re.compile(r"\s*([a-z][a-z0-9+.-]*)://")
_UV_REQUIREMENT_LISTS = (
    "dev-dependencies",
    "override-dependencies",
    "constraint-dependencies",
    "build-constraint-dependencies",
)
_UV_INDEX_KEYS = ("find-links", "index-url", "extra-index-url", "index")


def _readable_url(url: str) -> bool:
    """Whether the lock command surely reads this address and fetches it remotely."""
    if not url.startswith(_REMOTE_TARGETS):
        return False
    parts = urlsplit(url)
    parts.port  # noqa: B018 -- raises ValueError on a bad port
    host = parts.hostname or ""
    if ":" in host:
        if "%" in host:
            return False
        ip_address(host)  # a bracketed IPv6 address
    elif not (_HOST.fullmatch(host) or _IPV4.fullmatch(host)) or "xn--" in host:
        return False
    # A plain https address is only readable as a file it can name by its ending.
    return parts.scheme != "https" or _ARCHIVE_PATH.search(parts.path) is not None


def _local_requirement(requirement: str) -> bool:
    if Requirement is None or "===" in requirement:
        return True
    try:
        parsed = Requirement(requirement)
        if _LONG_NUMBER.search(f"{parsed.specifier} {parsed.marker}"):
            return True
        if parsed.url is None:
            return _ARCHIVE_NAME.search(parsed.name) is not None
        return not _readable_url(parsed.url)
    except (ValueError, RecursionError):  # InvalidRequirement is a ValueError
        return True


def _local_location(value: str) -> bool:
    """Whether a source, index or find-links value is a plain path or ``file:``."""
    scheme = _SCHEME.match(value.lower())
    return scheme is None or scheme.group(1).split("+")[-1] == "file"


def _requirement_lists(data: dict) -> list[tuple[str, object]] | None:
    """``(field, value)`` for every place a requirement string can be written."""
    project = data.get("project", {})
    optional = project.get("optional-dependencies", {})
    groups = data.get("dependency-groups", {})
    if not isinstance(optional, dict) or not isinstance(groups, dict):
        return None
    uv = data.get("tool", {}).get("uv", {})
    grouped = []
    for value in groups.values():
        if isinstance(value, list):
            value = [
                v for v in value if not (isinstance(v, dict) and "include-group" in v)
            ]
        grouped.append(("dependency-groups", value))
    extra = uv.get("extra-build-dependencies", {})
    if not isinstance(extra, dict):
        return None
    for value in extra.values():
        if isinstance(value, list):
            value = [v.get("requirement") if isinstance(v, dict) else v for v in value]
        grouped.append(("tool.uv.extra-build-dependencies", value))
    return [
        ("project.dependencies", project.get("dependencies", [])),
        *(("project.optional-dependencies", v) for v in optional.values()),
        *grouped,
        ("build-system.requires", data.get("build-system", {}).get("requires", [])),
        *((f"tool.uv.{key}", uv.get(key, [])) for key in _UV_REQUIREMENT_LISTS),
    ]


def local_references(data: dict) -> list[str] | None:
    """The findings for local projects, folders and indexes; ``None`` when a value
    has an unexpected type."""
    uv = data.get("tool", {}).get("uv", {})
    findings = ["tool.uv.workspace"] if "workspace" in uv else []
    sources = uv.get("sources", {})
    for name in sorted(sources):
        entries = sources[name]
        entries = [entries] if isinstance(entries, dict) else entries
        if any(e.get("workspace") is True for e in entries):
            findings.append(f"tool.uv.sources.{name} (workspace)")
        targets = [e[key] for e in entries for key in ("git", "url") if key in e]
        if not all(isinstance(t, str) for t in targets):
            return None
        if any(_local_location(t) for t in targets):
            findings.append(f"tool.uv.sources.{name} (local reference)")
    lists = _requirement_lists(data)
    if lists is None:
        return None
    for field, value in lists:
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            return None
        finding = f"{field} (local reference)"
        if finding not in findings and any(map(_local_requirement, value)):
            findings.append(finding)
    for key in _UV_INDEX_KEYS:
        value = uv.get(key, [])
        values = [value] if isinstance(value, str) else value
        if key == "index" and isinstance(values, list):
            values = [v.get("url") if isinstance(v, dict) else v for v in values]
        if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
            return None
        if any(map(_local_location, values)):
            findings.append(f"tool.uv.{key} (local reference)")
    return findings
