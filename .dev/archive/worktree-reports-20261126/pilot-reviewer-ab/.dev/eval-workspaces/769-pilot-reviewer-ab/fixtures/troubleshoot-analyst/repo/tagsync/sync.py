"""Upload new tags to the remote."""
from tagsync.cache import SeenCache


def normalize(tag):
    """Canonical form of a tag: trimmed and lower-case."""
    return tag.strip().lower()


def run(client, tags, cache_path):
    """Upload every tag the cache has not seen. Returns the number uploaded."""
    cache = SeenCache(cache_path)
    uploaded = 0
    for tag in tags:
        if cache.has(tag):
            continue
        client.upload(normalize(tag))
        cache.add(normalize(tag))
        uploaded += 1
    cache.save()
    return uploaded
