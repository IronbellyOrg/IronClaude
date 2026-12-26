"""The package imports, and the tracked specification and design are unchanged."""

import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

# sha256 of the two tracked documents; a silent later edit of either fails here.
DIGESTS = {
    "SPEC.md": "12da6dd68dd59942bccf9b97c5678de2f6f0324d784888185eb4e0613bf4017c",
    "DESIGN.md": "995c321a7270fbb9a921b3527be0dee831c9cdcb52017ad5658d1ec33388b0e8",
}


def test_package_imports():
    import ftd  # noqa: F401


@pytest.mark.parametrize("name", sorted(DIGESTS))
def test_tracked_document_is_unchanged(name):
    assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == DIGESTS[name]
