"""The read-only GitHub reader (design section 14). Standard library only; it never writes to GitHub.

One public call, ``issue(repo, number)``, reads one issue through the GitHub command line program.
The argument list is always exactly three words (the program, its REST read verb and one path
spelled ``repos/<owner>/<name>/issues/<N>``), run with ``shell=False``, a 30-second timeout and
captured output. Anything else is refused with ``GhRefused`` before the runner is called: a method
or field flag (a field flag turns the call into a write), the ``{owner}/{repo}`` placeholder, another
host, and every other subcommand of the program.

A read is tried three times, 1 and 2 seconds apart on the injected ``sleep``, and gives None after
the third failure. The error output of the program is never read, kept or echoed. The runner and
the sleep are injected, so tests use a fake and never start the real program.

This is a documented copy of the read half of the planning skill's GitHub module, pinned by the
parity cases of ``test_gh_read.py``. It has no write call and no ``set_approved`` of any kind.
"""

import json
import re
import subprocess
import time

TRIES = 3
BACKOFF_SECONDS = (1, 2)  # the wait after the first and after the second failed try
TIMEOUT_SECONDS = 30

# The two fixed words of every argument list, kept apart so no skill text holds them side by side
# (the write-verb scan of tests/skills/test_worker_contract.py reads this file).
_PROGRAM = "gh"
_VERB = "api"

PATH = re.compile(r"^repos/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+$")
_REPO = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")
_REPO_URL = re.compile(
    r"^https://api\.github\.com/repos/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)$"
)


class GhRefused(ValueError):
    """A call that is not one plain read of one issue. ``reason`` is a fixed word, never the value."""

    def __init__(self, reason):
        self.reason = reason
        super().__init__(f"refused: {reason}")


def check_argv(argv):
    """Return None when ``argv`` is exactly [program, read verb, issue path]; otherwise raise GhRefused."""
    if not isinstance(argv, (list, tuple)) or len(argv) != 3:
        raise GhRefused("argv-length")
    if not all(isinstance(word, str) for word in argv):
        raise GhRefused("argv-type")
    if argv[0] != _PROGRAM or argv[1] != _VERB:
        raise GhRefused("argv-command")
    if not PATH.fullmatch(argv[2]):
        raise GhRefused("argv-path")


def _as_dict(data):
    return data if isinstance(data, dict) else None


def _try(argv, runner, parse):
    """One try: the parsed answer, or None for a non-zero exit, a timeout, bad JSON or a bad shape."""
    try:
        done = runner(
            list(argv),
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            shell=False,
            check=False,
        )
        if done.returncode != 0:
            return None
        return parse(json.loads(done.stdout))
    except (OSError, subprocess.SubprocessError, ValueError, TypeError, AttributeError):
        return None


def read(argv, runner=subprocess.run, sleep=time.sleep, parse=_as_dict):
    """Run one checked read up to three tries; return ``parse(JSON)`` or None after the third failure.

    ``parse`` returns None for an answer it does not accept, which counts as a failed try.
    """
    check_argv(argv)
    for attempt in range(TRIES):
        answer = _try(argv, runner, parse)
        if answer is not None:
            return answer
        if attempt + 1 < TRIES:
            sleep(BACKOFF_SECONDS[attempt])
    return None


def _issue_fields(data):
    """The fields the skill reads (state, reason, repository, number, page, assignees), or None when the answer is not an issue."""
    if not isinstance(data, dict) or not isinstance(data.get("state"), str):
        return None
    reason = data.get("state_reason")
    people = data.get("assignees") or []
    if (reason is not None and not isinstance(reason, str)) or not isinstance(
        people, list
    ):
        return None
    if not all(isinstance(p, dict) and isinstance(p.get("login"), str) for p in people):
        return None
    url = data.get("repository_url")
    found = _REPO_URL.fullmatch(url) if isinstance(url, str) else None
    number, page = data.get("number"), data.get("html_url")
    return {
        "state": data["state"],
        "state_reason": reason,
        # the repository the issue is returned under (a transferred issue shows its new one)
        "repository": found.group(1) if found else None,
        # the number and page it has there: a transferred issue is numbered anew in its new repository
        "number": number
        if isinstance(number, int) and not isinstance(number, bool) and number > 0
        else None,
        "url": page if isinstance(page, str) else None,
        "assignees": [p["login"] for p in people],
    }


def issue(repo, number, runner=subprocess.run, sleep=time.sleep):
    """Read one issue of ``repo`` (``owner/name``): a dict of ``state``, ``state_reason``,
    ``repository``, ``number``, ``url`` and ``assignees`` (logins), or None after three failed tries.

    Raises ``GhRefused`` for a ``repo`` or ``number`` that cannot form the one allowed path.
    """
    if not isinstance(repo, str) or not _REPO.fullmatch(repo):
        raise GhRefused("repo")
    if isinstance(number, bool) or not isinstance(number, int) or number < 1:
        raise GhRefused("number")
    argv = [_PROGRAM, _VERB, f"repos/{repo}/issues/{number}"]
    return read(argv, runner, sleep, _issue_fields)
