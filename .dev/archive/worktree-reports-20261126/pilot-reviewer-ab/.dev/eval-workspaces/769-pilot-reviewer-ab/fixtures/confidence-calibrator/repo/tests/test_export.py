from export.service import export


class FakeStore:
    def __init__(self, n):
        self.rows = [(i, f"n{i}", i * 2) for i in range(n)]

    def fetch(self, query, offset, limit):
        return self.rows[offset:offset + limit]


def test_last_row_kept():
    out = export(FakeStore(3), "all")
    assert "2,n2,4" in out
