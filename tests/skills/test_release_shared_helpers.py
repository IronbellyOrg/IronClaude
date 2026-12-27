"""The helpers written out twice (issue 1782, C-0865) stay alike.

``release.sh`` of sc-release-protocol and ``common.sh`` of sc-release-testing-protocol each
reduce the origin URL and each run ``release_prep.py`` in a private checkout of a commit.
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "skills"
RELEASE_SH = SKILLS / "sc-release-protocol" / "scripts" / "release.sh"
COMMON_SH = SKILLS / "sc-release-testing-protocol" / "scripts" / "common.sh"
BASH = shutil.which("bash")

pytestmark = pytest.mark.skipif(BASH is None, reason="bash is needed")


def function(script: Path, name: str) -> str:
    """The text of one shell function, from ``name() {`` to its closing brace."""
    found = re.search(
        rf"^{name}\(\) \{{.*?^\}}$", script.read_text(), re.MULTILINE | re.DOTALL
    )
    assert found, f"{script.name} has no function {name}"
    return found[0]


FORK = "ironbellyorg/ironclaude"
RELEASE_ACCEPTS = (
    f'{function(RELEASE_SH, "is_fork_url")}\nFORK_LC={FORK}\nis_fork_url "$1"'
)
# `git` is replaced, so origin_repo reads the URL of the table and nothing else.
TESTING_ACCEPTS = (
    f"{function(COMMON_SH, 'origin_repo')}\n"
    'git() { printf "%s\\n" "$URL"; }\nrefuse() { exit 1; }\n'
    "UPSTREAM=superclaude-org/superclaude_framework\nURL=$1\norigin_repo\n"
    f'[ "${{R,,}}" = {FORK} ]'
)


def accepts(body: str, url: str) -> bool:
    return subprocess.run([BASH, "-c", body, "_", url], timeout=30).returncode == 0


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/IronbellyOrg/IronClaude",
        "https://github.com/IronbellyOrg/IronClaude.git",
        "ssh://git@github.com/IronbellyOrg/IronClaude",
        "ssh://git@github.com/IronbellyOrg/IronClaude.git",
        "git@github.com:IronbellyOrg/IronClaude",
        "git@github.com:IronbellyOrg/IronClaude.git",
    ],
)
def test_both_origin_reductions_accept_every_plain_url_of_the_fork(url: str) -> None:
    assert accepts(RELEASE_ACCEPTS, url)
    assert accepts(TESTING_ACCEPTS, url)


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/IronbellyOrg/IronClaude/",
        "https://someone@github.com/IronbellyOrg/IronClaude",
    ],
)
def test_known_difference_only_the_release_script_takes_these_forms(url: str) -> None:
    assert accepts(RELEASE_ACCEPTS, url)
    assert not accepts(TESTING_ACCEPTS, url)


# The two copies cannot be compared to each other line for line: they differ on purpose in
# what a failure does, in the environment switch and in what they print. So each is pinned
# whole, and a change to either one has to be made here too, next to its twin.
PREP_CHECK = r"""
prep_check() {
local tmp line="" why
tmp=$(mktemp -d "${TMPDIR:-/tmp}/release-prep.XXXXXXXX" 2>/dev/null) || prep_stop checkout_failed
if git worktree add --detach "$tmp/checkout" "$RC_COMMIT" >/dev/null 2>&1; then
line=$(cd "$tmp/checkout" && env -u GH_TOKEN -u GITHUB_TOKEN uv run --no-project python scripts/release_prep.py check "$VERSION" --at "$RC_COMMIT" "$@" </dev/null 2>/dev/null | tail -n 1)
git worktree remove "$tmp/checkout" >/dev/null 2>&1 || printf 'warning: the prep checkout %s stays; remove it with git worktree remove\n' "$tmp/checkout" >&2
fi
rmdir "$tmp" 2>/dev/null
case "$line" in
"RELEASE_PREP CHECKED_OK "*) pass prep "commit=${RC_COMMIT:0:8}" ;;
*)
why=$(sed -n 's/.* \(leg\|token\)=\([a-z_]*\) .*/\2/p' <<<"$line")
prep_stop "${why:-no_result}"
;;
esac
}
"""
PREP_AT = r"""
prep_at() {
local commit=$1 tmp line=""
local -a envp=(env -u GH_TOKEN -u GITHUB_TOKEN)
shift
[ "${PREP_WITH_GH:-}" != 1 ] || envp=(env)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/release-prep.XXXXXXXX" </dev/null 2>/dev/null) || return 0
if git worktree add --detach "$tmp/checkout" "$commit" </dev/null >/dev/null 2>&1; then
line=$(cd "$tmp/checkout" && "${envp[@]}" uv run --no-project python scripts/release_prep.py "$@" </dev/null 2>/dev/null | tail -n 1)
git worktree remove "$tmp/checkout" </dev/null >/dev/null 2>&1 || printf 'warning: the prep checkout %s stays; remove it with git worktree remove\n' "$tmp/checkout" >&2
fi
rmdir "$tmp" 2>/dev/null
printf '%s\n' "$line"
}
"""


def code_lines(text: str) -> list[str]:
    """The lines of a function, without comments, blank lines and indentation."""
    lines = [x.strip() for x in text.splitlines()]
    return [x for x in lines if x and not x.startswith("#")]


@pytest.mark.parametrize(
    "script,name,pinned",
    [(RELEASE_SH, "prep_check", PREP_CHECK), (COMMON_SH, "prep_at", PREP_AT)],
    ids=["prep_check", "prep_at"],
)
def test_each_prep_checkout_is_as_pinned(script: Path, name: str, pinned: str) -> None:
    assert code_lines(function(script, name)) == code_lines(pinned)
