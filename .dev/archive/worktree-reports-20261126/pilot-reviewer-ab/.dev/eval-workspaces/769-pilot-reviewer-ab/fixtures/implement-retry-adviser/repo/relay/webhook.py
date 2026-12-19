"""Webhook delivery for relay."""
import json
import urllib.error
import urllib.request


def send_webhook(url, payload):
    """POST payload as JSON to url. Returns the HTTP status code."""
    body = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        return resp.status
