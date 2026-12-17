"""Export service: pages rows out of the store and writes CSV."""
from export.writer import ExportWriter

PAGE_SIZE = 100


def export(store, query):
    """Return the CSV text for every row matching query."""
    writer = ExportWriter()
    offset = 0
    while True:
        page = store.fetch(query, offset=offset, limit=PAGE_SIZE)
        if not page:
            break
        writer.write_rows(page)
        offset += PAGE_SIZE
    return writer.getvalue()
