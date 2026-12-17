"""Display keys and canonical issue identities (design section 7 "Identity", REQ 2.2).

The only code that builds or parses `<KEY>-<number>` keys and (repository node id, issue number) identities.
A display key is a nickname for people and file names. It never picks an API target: the target is derived from the
repository node id of the identity, through the configured repositories.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

RE_KEY = re.compile(r"^([A-Z][A-Z0-9]{1,7})-([1-9][0-9]{0,8})$")


class KeysError(Exception):
    """A key or identity rule was broken. Callers report it as a failed check (exit 1)."""

    def __init__(self, message: str):
        self.message = message
        self.exit_code = 1
        super().__init__(message)


@dataclass(frozen=True)
class Identity:
    repo_node_id: str
    number: int
    issue_node_id: str | None = None

    @property
    def canonical(self) -> str:
        return f"{self.repo_node_id}#{self.number}"


def format_key(key: str, number: int) -> str:
    if not re.fullmatch(r"[A-Z][A-Z0-9]{1,7}", key or ""):
        raise KeysError(f"not a repository key: {key!r}")
    if isinstance(number, bool) or not isinstance(number, int) or number < 1:
        raise KeysError(f"not an issue number: {number!r}")
    return f"{key}-{number}"


def parse_key(text: str) -> tuple[str, int]:
    """Split a display key. A bare number, an offset number and a key with leading zeros are refused."""
    m = RE_KEY.fullmatch(text or "")
    if not m:
        raise KeysError(f"not a display key (<KEY>-<number>): {text!r}")
    return m.group(1), int(m.group(2))


# A blocker in a repository the team file does not list is named `<owner>/<name>#<number>` (snapshot.py); it has no display key.
RE_EXTERNAL = re.compile(r"^([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)#([1-9][0-9]{0,8})$")


def sort_key(text: str) -> tuple:
    """The sort key of a display key or an external identity: display keys first, in key order, then external ones by repository and number."""
    ext = RE_EXTERNAL.fullmatch(text or "")
    if ext:
        return (1, ext.group(1).lower(), int(ext.group(2)))
    prefix, number = parse_key(text)
    return (0, prefix, number)


class KeyTable:
    """The keys of one run: display key <-> identity, checked on build.

    repos: the configured repositories as [{"key": ..., "repo": "owner/name", "node_id": ...}], node ids from `facts.json`.
    rows: dicts with key, repo_node_id, number, issue_node_id (the columns of keys.tsv).
    """

    def __init__(self, repos: list[dict], rows: list[dict]):
        self._repo_by_key = {r["key"]: r for r in repos}
        self._repo_by_node = {r["node_id"]: r for r in repos}
        if len(self._repo_by_node) != len(repos):
            raise KeysError("two configured repositories share one node id")
        self._by_key: dict[str, Identity] = {}
        self._by_identity: dict[tuple[str, int], str] = {}
        for row in rows:
            key = row["key"]
            prefix, number = parse_key(key)
            if prefix not in self._repo_by_key:
                raise KeysError(f"unknown repository key in {key}")
            ident = Identity(
                str(row["repo_node_id"]),
                int(row["number"]),
                row.get("issue_node_id") or None,
            )
            if ident.repo_node_id not in self._repo_by_node:
                raise KeysError(
                    f"{key}: the repository node id belongs to no configured repository"
                )
            if self._repo_by_node[ident.repo_node_id]["key"] != prefix:
                raise KeysError(
                    f"{key}: the node id belongs to a different repository than the key says"
                )
            if ident.number != number:
                raise KeysError(
                    f"{key}: the number in the key differs from the number of the issue"
                )
            if key in self._by_key and self._by_key[key] != ident:
                raise KeysError(f"{key}: the key maps to two issues")
            other = self._by_identity.get((ident.repo_node_id, ident.number))
            if other is not None and other != key:
                raise KeysError(f"{key} and {other}: two keys for one issue")
            self._by_key[key] = ident
            self._by_identity[(ident.repo_node_id, ident.number)] = key

    def resolve(self, text: str) -> Identity:
        """The identity of a display key; an unknown key or a bare number is refused. Never touches GitHub."""
        parse_key(text)
        if text not in self._by_key:
            raise KeysError(f"unknown key {text}")
        return self._by_key[text]

    def key_of(self, ident: Identity) -> str:
        try:
            return self._by_identity[(ident.repo_node_id, ident.number)]
        except KeyError:
            raise KeysError(f"no key for {ident.canonical}") from None

    def repo_of(self, ident: Identity) -> dict:
        """The configured repository an identity belongs to, by its node id (never by a key prefix)."""
        try:
            return self._repo_by_node[ident.repo_node_id]
        except KeyError:
            raise KeysError(
                f"{ident.repo_node_id} is not a configured repository"
            ) from None

    def api_target(self, ident: Identity) -> tuple[str, int]:
        """(owner/name, number) for a read or a write; derived from the node id, so a display key cannot redirect it."""
        return self.repo_of(ident)["repo"], ident.number

    def keys(self) -> list[str]:
        return sorted(self._by_key, key=lambda k: (parse_key(k)[0], parse_key(k)[1]))
