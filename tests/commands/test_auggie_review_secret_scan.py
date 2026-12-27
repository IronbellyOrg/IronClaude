"""The offline secret scan of /sc:auggie-review.

Every fake secret is built at run time from parts, so this file holds none.
"""

from __future__ import annotations

import base64
import random
import shutil
import string
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple

import pytest


def _rand(rng: random.Random, alphabet: str, size: int) -> str:
    return "".join(rng.choice(alphabet) for _ in range(size))


def fake_token(seed: int) -> str:
    rng = random.Random(seed)
    return "g" + "hp_" + _rand(rng, string.ascii_letters + string.digits, 36)


def _der(tag: int, content: bytes) -> bytes:
    size = len(content)
    if size < 128:
        return bytes([tag, size]) + content
    length = size.to_bytes((size.bit_length() + 7) // 8, "big")
    return bytes([tag, 0x80 | len(length)]) + length + content


def fake_key(seed: int) -> str:
    # The scanner checks the DER structure, so random base64 is not reported.
    rng = random.Random(seed)
    sizes = (1, 257, 3, 257, 129, 129, 129, 129, 129)  # the nine PKCS#1 integers
    integers = b"".join(
        _der(2, b"\x00" + rng.randbytes(size - 1) if size > 3 else b"\x00" * size)
        for size in sizes
    )
    text = base64.b64encode(_der(0x30, integers)).decode()
    body = "\n".join(text[i : i + 64] for i in range(0, len(text), 64))
    label = "RSA PRIVATE" + " KEY"
    return f"-----BEGIN {label}-----\n{body}\n-----END {label}-----"


class Case(NamedTuple):
    label: str
    data: bytes
    expected: tuple[tuple[int, bytes], ...]  # (first line, planted value)


def fixture_cases() -> list[Case]:
    one, two, key = fake_token(1), fake_token(2), fake_key(3)
    after_text, crlf = fake_token(4), fake_token(5)

    def case(label, text, *expected):
        return Case(label, text.encode(), tuple((ln, v.encode()) for ln, v in expected))

    return [
        case("two-on-one-line", f'a = "{one}"; b = "{two}"\n', (1, one), (1, two)),
        case("multiline-key", f'KEY = """\n{key}\n"""\n', (2, key)),
        case(
            "after-non-ascii",
            f'# héllo ✓\nname = "é" + "{after_text}"\n',
            (2, after_text),
        ),
        case("crlf", f'x = 1\r\ntoken = "{crlf}"\r\n', (2, crlf)),
        case(
            "harmless",
            'token = "<your-token-here>"\npassword = os.environ["PASSWORD"]\n'
            'sha = "' + "0" * 40 + '"\n# ghp_ tokens start with this prefix\n',
        ),
    ]


def measure() -> list[dict]:
    """Scan every case with the real library; labels and counts only, no value."""
    from kingfisher_sdk import Scanner

    scanner = Scanner()
    rows = []
    for case in fixture_cases():
        spans = []
        for finding in scanner.scan(case.data):
            found = finding.to_dict()
            location = found["location"]
            spans.append(
                (location["start_offset"], location["end_offset"], location["line"])
            )
        # A hit is the exact byte span and first line of a planted value.
        planted = {
            (case.data.find(value), case.data.find(value) + len(value), line)
            for line, value in case.expected
        }
        hits = len(planted & set(spans))
        rows.append(
            {
                "label": case.label,
                "expected": len(planted),
                "hits": hits,
                "missed": len(planted) - hits,
                "mistaken": len(set(spans) - planted),
            }
        )
    return rows


def test_real_library_reports_the_exact_span_of_every_planted_value():
    pytest.importorskip("kingfisher_sdk")
    for row in measure():
        assert (row["missed"], row["mistaken"]) == (0, 0), row


@pytest.mark.skipif(shutil.which("strace") is None, reason="strace is not installed")
def test_real_library_scan_opens_no_connection_and_starts_no_program(tmp_path):
    pytest.importorskip("kingfisher_sdk")
    program = tmp_path / "scan.py"
    # The fixture cases, so the code that handles a found value runs under the trace.
    program.write_text(
        f"import sys\nsys.path.insert(0, {str(Path(__file__).parent)!r})\n"
        f"from {Path(__file__).stem} import measure\n"
        "assert sum(row['hits'] for row in measure()) == 5\n"
    )
    trace = tmp_path / "trace.txt"
    done = subprocess.run(
        ["strace", "-f", "--seccomp-bpf", "-e", "trace=%network,execve"]
        + ["-o", str(trace)]
        + [sys.executable, str(program)],
        capture_output=True,
    )
    if done.returncode != 0 and b"ptrace" in done.stderr.lower():
        pytest.skip("tracing is not permitted here")
    assert done.returncode == 0, done.stderr
    lines = trace.read_text().splitlines()
    assert not [ln for ln in lines if "AF_INET" in ln]
    started = [ln for ln in lines if "execve" in ln and ln.rstrip().endswith("= 0")]
    assert len(started) == 1  # the interpreter itself


if __name__ == "__main__":  # the measurement run: labels and counts only
    import time

    import kingfisher_sdk

    began = time.monotonic()
    result = measure()
    print(f"library {kingfisher_sdk.__version__}")
    for row in result:
        print(row)
    print(f"elapsed {time.monotonic() - began:.2f} s, {len(result)} cases measured")
