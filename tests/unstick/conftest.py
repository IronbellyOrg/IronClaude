"""The sweep's join-path fixture, imported once for this folder.

Imported into two test modules with paths of equal length it makes ``pytest --fixtures`` crash:
the two definitions tie in its sort.
"""

from tests.sweep.test_classify import path_b  # noqa: F401  (a fixture, used by name)
