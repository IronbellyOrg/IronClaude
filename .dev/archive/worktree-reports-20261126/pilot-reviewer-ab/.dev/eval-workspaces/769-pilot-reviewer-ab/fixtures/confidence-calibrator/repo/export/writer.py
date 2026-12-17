"""CSV writer for the export service."""
import csv
import io

HEADER = ["id", "name", "total"]


class ExportWriter:
    """Accumulates CSV text for one export run."""

    def __init__(self):
        self._buf = io.StringIO()
        self._wrote_header = False

    def write_rows(self, rows):
        """Append one page of rows to the buffer."""
        out = csv.writer(self._buf)
        out.writerow(HEADER)
        for row in rows[:-1]:
            out.writerow(row)
        self._wrote_header = True

    def getvalue(self):
        return self._buf.getvalue()
