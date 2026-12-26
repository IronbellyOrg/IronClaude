"""Tests for the /sc:handoff chunk plan, pages and waves.

Every log is synthetic. The 200-log property test uses seeded generators. Limits
(chunk, page, line, wave) come from ``Budget`` / ``roles``; the boundary tests build
a Budget with chosen values and read ``n_max()`` back from it.
"""

from __future__ import annotations

import hashlib
import json
import random
from math import ceil

import pytest

from superclaude.cli.review.handoff import chunking
from superclaude.cli.review.handoff.chunking import (
    CHUNKS_SCHEMA,
    WAVES_SCHEMA,
    Plan,
    content_key,
    load_lines,
    pages,
    plan,
    waves,
    write_chunks,
    write_waves,
)
from superclaude.cli.review.handoff.intake import capture, reduce
from superclaude.cli.review.handoff.roles import WAVE_SIZE, Budget
from superclaude.cli.review.handoff.runstate import read_json

# Fidelity tier limits of the design (text, tool result, tool input).
F1_TEXT, F2_TEXT = 1500, 500
MARKER_ROOM = 40  # room for the "[...N chars cut]" marker


def dump(rec: dict) -> str:
    return json.dumps(rec, ensure_ascii=False, separators=(",", ":"))


def text_line(ln: int, text: str, kind: str = "assistant") -> str:
    return dump({"ln": ln, "type": kind, "content": [{"type": "text", "text": text}]})


def human_line(ln: int, text: str) -> str:
    return text_line(ln, text, "user")


def use_line(ln: int, command: str = "ls") -> str:
    block = {"type": "tool_use", "name": "Bash", "input": {"command": command}}
    return dump({"ln": ln, "type": "assistant", "content": [block]})


def use2_line(ln: int, command: str = "ls") -> str:
    """One record that holds two parallel tool calls."""
    block = {"type": "tool_use", "name": "Bash", "input": {"command": command}}
    return dump({"ln": ln, "type": "assistant", "content": [block, block]})


def result_line(ln: int, content: str = "ok") -> str:
    block = {"type": "tool_result", "is_error": False, "content": content}
    return dump({"ln": ln, "type": "user", "content": [block]})


def numbers(chunk) -> list[int]:
    return [json.loads(line)["ln"] for line in chunk.lines]


# --- the 200-log property test ------------------------------------------------


def random_log(rng: random.Random) -> tuple[list[str], list[tuple[int, int]]]:
    """Frozen-shaped lines plus the 0-based (use, result) pairs inside them."""
    lines: list[str] = []
    pairs: list[tuple[int, int]] = []
    target = rng.randint(60, 500)
    while len(lines) < target:
        ln = len(lines) + 1
        roll = rng.random()
        size = rng.choice((10, 400, 3000, 6000, 7500))
        if roll < 0.10:
            lines.append(human_line(ln, "h" * size))
        elif roll < 0.15:
            lines.append(dump({"ln": ln, "x": "attachment"}))
        elif roll < 0.55:
            lines.append(text_line(ln, "a" * size))
        else:
            mode = rng.choice(("single", "parallel", "multi"))
            big = rng.choice((10, 600, 7500))
            if mode == "parallel":  # use a, use b, result a, result b
                lines.append(use_line(ln, "a" * big))
                lines.append(use_line(ln + 1, "b" * big))
                lines.append(result_line(ln + 2, "r" * big))
                lines.append(result_line(ln + 3, "r" * big))
                pairs += [(ln - 1, ln + 1), (ln, ln + 2)]
            elif mode == "multi":  # one line with two uses, then two result lines
                lines.append(use2_line(ln, "m" * (big // 2)))
                lines.append(result_line(ln + 1, "r" * big))
                lines.append(result_line(ln + 2, "r" * big))
                pairs += [(ln - 1, ln), (ln - 1, ln + 1)]
            else:  # a tool pair with 0 to 4 plain lines between use and result
                gap = rng.randint(0, 4)
                lines.append(use_line(ln, "c" * rng.choice((10, 600, 800))))
                for _ in range(gap):
                    lines.append(
                        text_line(len(lines) + 1, "b" * rng.choice((10, 2000)))
                    )
                lines.append(result_line(len(lines) + 1, "r" * rng.choice((10, 1200))))
                pairs.append((ln - 1, len(lines) - 1))
    return lines, pairs


def naive_splits(lines: list[str], pairs: list[tuple[int, int]], limit: int) -> int:
    """Pairs a plain greedy cut (no pair rule) would split."""
    chunk_of, chunk, total = [], 0, 0
    for line in lines:
        if total and total + len(line) + 1 > limit:
            chunk, total = chunk + 1, 0
        total += len(line) + 1
        chunk_of.append(chunk)
    return sum(chunk_of[i] != chunk_of[j] for i, j in pairs)


def check_plan(p: Plan, lines: list[str], budget: Budget) -> None:
    """Everything the plan promises, against the original frozen lines."""
    n = len(lines)
    assert p.frozen_lines == n
    first = p.skeleton.ln_end + 1 if p.skeleton else 1
    if p.skeleton:
        assert p.skeleton.ln_start == 1
    if p.chunks:
        assert p.chunks[0].ln_start == first
        assert p.chunks[-1].ln_end == n
    else:
        assert first == n + 1
    for left, right in zip(p.chunks, p.chunks[1:], strict=False):
        assert right.ln_start == left.ln_end + 1
    seen: set[int] = set()
    for c in p.chunks:
        assert c.chars <= budget.chunk_chars
        assert numbers(c) == list(range(c.ln_start, c.ln_end + 1))
        assert not seen & set(numbers(c))
        seen |= set(numbers(c))
        for page in pages(c, budget):
            assert page.chars <= budget.page_chars
    assert len(p.chunks) <= p.n_max
    ids = [c.id for c in p.chunks]
    flat = [i for wave in waves(p) for i in wave]
    assert flat == ids[::-1]
    assert all(len(wave) <= WAVE_SIZE for wave in waves(p))


def test_property_over_200_seeded_logs() -> None:
    budget = Budget()
    assert budget.line_cap < budget.chunk_chars and budget.line_cap < budget.page_chars
    split_by_naive = 0
    multi_chunk = 0
    for seed in range(200):
        lines, pairs = random_log(random.Random(seed))
        assert max(len(line) for line in lines) <= budget.line_cap
        p = plan(lines, budget)
        check_plan(p, lines, budget)
        assert p.skeleton is None and p.greedy_count == len(p.chunks)
        assert all(c.fidelity == "F0" for c in p.chunks)
        chunk_of = {n: i for i, c in enumerate(p.chunks) for n in numbers(c)}
        for use, result in pairs:  # tool pair within 5 lines is never split
            assert result - use <= chunking.PAIR_SPAN
            assert chunk_of[use + 1] == chunk_of[result + 1]
        split_by_naive += naive_splits(lines, pairs, budget.chunk_chars)
        multi_chunk += len(p.chunks) > 1
        for c in p.chunks:  # at F0 the lines are the frozen lines
            assert c.lines == tuple(lines[c.ln_start - 1 : c.ln_end])
    assert multi_chunk > 100  # the test is not trivially one chunk
    assert split_by_naive > 0  # and the pair rule did real work


def test_parallel_tool_calls_stay_with_their_results() -> None:
    """use a, use b, result a, result b: a cut after result a would split call b."""
    pair_lines = [
        use_line(2, "a" * 400),
        use_line(3, "b" * 400),
        result_line(4, "r" * 400),
        result_line(5, "r" * 400),
    ]
    lines = [text_line(1, "t" * 400)] + pair_lines
    limit = sum(len(line) + 1 for line in pair_lines) + 10
    assert len(lines[0]) + 1 > 10
    p = plan(lines, Budget(chunk_chars=limit))
    assert [(c.ln_start, c.ln_end) for c in p.chunks] == [(1, 1), (2, 5)]
    # one record with two calls, then two result lines
    multi = [text_line(1, "t" * 400), use2_line(2, "m" * 200)]
    multi += [result_line(3, "r" * 400), result_line(4, "r" * 400)]
    limit = sum(len(line) + 1 for line in multi[1:]) + 10
    p = plan(multi, Budget(chunk_chars=limit))
    assert [(c.ln_start, c.ln_end) for c in p.chunks] == [(1, 1), (2, 4)]


def test_prompt_in_last_fifth_ends_the_chunk() -> None:
    size = 1000  # characters of every line, newline included
    budget = Budget(chunk_chars=10 * size + size // 2)  # ten lines fit, 11 do not

    def sized(ln: int, make) -> str:
        return make(ln, "a" * (size - 1 - len(make(ln, ""))))

    lines = [sized(ln, text_line) for ln in range(1, 10)]  # 9 lines: past 80%
    lines.append(sized(10, human_line))
    lines += [sized(ln, text_line) for ln in range(11, 21)]
    assert {len(line) + 1 for line in lines} == {size}
    p = plan(lines, budget)
    assert p.chunks[0].ln_end == 9  # ends just before the prompt, not after it
    assert p.chunks[1].ln_start == 10
    plain = [sized(ln, text_line) for ln in range(1, 21)]
    assert plan(plain, budget).chunks[0].ln_end == 10  # without a prompt: full


def test_oversize_pair_may_split_and_oversize_line_stands_alone() -> None:
    budget = Budget(chunk_chars=1000)
    lines = [
        use_line(1, "c" * 700),
        result_line(2, "r" * 700),
        text_line(3, "t" * 2000),
    ]
    p = plan(lines, budget)
    assert [(c.ln_start, c.ln_end) for c in p.chunks] == [(1, 1), (2, 2), (3, 3)]


# --- n_max boundaries: fidelity tiers and skeleton ----------------------------

LINES_PER_CHUNK = 4
LINE_SIZE = 3000  # characters of one fixture line, newline included
TEXT = 2000  # compressible part of a fixture line


def tier_fixture(chunks: int) -> list[str]:
    """Lines of equal size: ``LINES_PER_CHUNK`` fill one chunk at full fidelity.

    The ``pad`` key is not shortened, so F2 does not shrink the lines by much.
    """
    out = []
    for ln in range(1, chunks * LINES_PER_CHUNK + 1):
        rec = {
            "ln": ln,
            "type": "assistant",
            "content": [{"type": "text", "text": "t" * TEXT}],
            "pad": "",
        }
        rec["pad"] = "p" * (LINE_SIZE - 1 - len(dump(rec)))
        out.append(dump(rec))
        assert len(out[-1]) + 1 == LINE_SIZE
    return out


def tier_budget(n_max: int) -> Budget:
    wall = {24: Budget().wall_s, 30: 3000}[n_max]
    budget = Budget(wall_s=wall, chunk_chars=LINES_PER_CHUNK * LINE_SIZE)
    assert budget.n_max() == n_max
    return budget


def lines_at(p: Plan, fidelity: str) -> int:
    return sum(len(c.lines) for c in p.chunks if c.fidelity == fidelity)


@pytest.mark.parametrize("n_max", [24, 30])
def test_at_n_max_chunks_nothing_is_shortened(n_max: int) -> None:
    budget = tier_budget(n_max)
    lines = tier_fixture(n_max)
    p = plan(lines, budget)
    assert p.greedy_count == n_max and len(p.chunks) == n_max
    assert all(c.fidelity == "F0" for c in p.chunks) and p.skeleton is None
    assert [c.lines for c in p.chunks] == [
        tuple(lines[i : i + LINES_PER_CHUNK]) for i in range(0, len(lines), 4)
    ]
    check_plan(p, lines, budget)


@pytest.mark.parametrize("n_max", [24, 30])
def test_one_chunk_over_n_max_applies_tiers_without_skeleton(n_max: int) -> None:
    budget = tier_budget(n_max)
    lines = tier_fixture(n_max + 1)
    p = plan(lines, budget)
    keep_f0, keep_f1 = ceil(n_max / 3), ceil(2 * n_max / 3)
    assert p.greedy_count == n_max + 1
    assert p.skeleton is None and len(p.chunks) <= n_max
    check_plan(p, lines, budget)
    fid = [c.fidelity for c in p.chunks]
    assert fid == sorted(fid, reverse=True)  # F2 first, then F1, then F0
    assert fid.count("F0") == keep_f0  # the newest ceil(n_max/3) stay whole
    assert lines_at(p, "F0") == keep_f0 * LINES_PER_CHUNK
    assert lines_at(p, "F1") == (keep_f1 - keep_f0) * LINES_PER_CHUNK
    assert lines_at(p, "F2") == len(lines) - keep_f1 * LINES_PER_CHUNK
    for c in p.chunks:
        limit = {"F0": TEXT, "F1": F1_TEXT, "F2": F2_TEXT}[c.fidelity]
        for line in c.lines:
            shown = json.loads(line)["content"][0]["text"]
            assert len(shown) <= limit + MARKER_ROOM
            assert (c.fidelity == "F0") == (len(shown) == TEXT)


@pytest.mark.parametrize("n_max", [24, 30])
def test_two_n_max_plus_one_chunks_leave_a_skeleton_of_the_oldest(n_max: int) -> None:
    budget = tier_budget(n_max)
    lines = tier_fixture(2 * n_max + 1)
    p = plan(lines, budget)
    keep_f0, keep_f1 = ceil(n_max / 3), ceil(2 * n_max / 3)
    assert p.greedy_count == 2 * n_max + 1 and len(p.chunks) == n_max
    check_plan(p, lines, budget)
    assert p.skeleton is not None and p.skeleton.ln_start == 1
    assert p.chunks[0].ln_start == p.skeleton.ln_end + 1  # only older than chunks
    fid = [c.fidelity for c in p.chunks]
    assert fid.count("F0") == keep_f0
    assert fid.count("F1") == keep_f1 - keep_f0
    assert fid.count("F2") == n_max - keep_f1
    assert p.chunks[0].fidelity == "F2" and p.chunks[-1].fidelity == "F0"


def test_n_max_zero_gives_the_skeleton_alone(tmp_path) -> None:
    budget = Budget(wall_s=700)
    assert budget.n_max() == 0
    edit = {"type": "tool_use", "name": "Edit", "input": {"file_path": "/a/b.py"}}
    lines = [
        human_line(1, "please fix the bug"),
        dump({"ln": 2, "type": "assistant", "content": [edit]}),
        result_line(3),
    ]
    p = plan(lines, budget)
    assert p.chunks == () and waves(p) == []
    assert p.n_max == 0 and p.greedy_count == 1
    assert (p.skeleton.ln_start, p.skeleton.ln_end) == (1, len(lines))
    assert p.skeleton.lines == ("L1 prompt: please fix the bug", "L2 path: /a/b.py")
    path = write_chunks(p, tmp_path, budget)
    written = read_json(path, CHUNKS_SCHEMA)
    assert written["chunks"] == [] and written["skeleton"] == {
        "ln_start": 1,
        "ln_end": 3,
    }


def test_skeleton_keeps_prompts_and_paths_only(tmp_path) -> None:
    budget = tier_budget(24)
    lines = tier_fixture(2 * 24 + 1)
    p = plan(lines, budget)
    assert p.skeleton.lines == ()  # the fixture has no prompt and no path
    lines[0] = human_line(1, "start " + "w " * 400)
    p = plan(lines, budget)
    (entry,) = p.skeleton.lines
    assert entry.startswith("L1 prompt: start w w")
    assert (
        len(entry) <= len("L1 prompt: ") + chunking.SKELETON_PROMPT_CHARS + MARKER_ROOM
    )


# --- pages, waves, keys, files -------------------------------------------------


def test_pages_split_on_line_boundaries() -> None:
    budget = Budget(page_chars=1000)
    lines = [text_line(i, "x" * 200) for i in range(1, 21)]
    (chunk,) = plan(lines, Budget()).chunks
    got = pages(chunk, budget)
    assert len(got) > 1
    assert [line for page in got for line in page.lines] == list(chunk.lines)
    assert got[0].ln_start == chunk.ln_start and got[-1].ln_end == chunk.ln_end
    for left, right in zip(got, got[1:], strict=False):
        assert right.ln_start == left.ln_end + 1
    assert all(page.chars <= budget.page_chars for page in got)


def test_waves_are_newest_first_with_at_most_three_ids() -> None:
    budget = tier_budget(24)
    p = plan(tier_fixture(10), budget)
    assert [c.id for c in p.chunks] == [f"c{n:02d}" for n in range(1, 11)]
    assert waves(p) == [
        ["c10", "c09", "c08"],
        ["c07", "c06", "c05"],
        ["c04", "c03", "c02"],
        ["c01"],
    ]


def test_same_frozen_bytes_give_same_chunks_json_sha256(tmp_path) -> None:
    budget = tier_budget(24)
    lines = tier_fixture(2 * 24 + 1)  # tiers and a skeleton in the plan
    digests = set()
    for name in ("one", "two"):
        run = tmp_path / name
        p = plan(list(lines), budget)
        path = write_chunks(p, run, budget)
        digests.add(hashlib.sha256(path.read_bytes()).hexdigest())
        write_waves(p, run)
    assert len(digests) == 1
    one = read_json(tmp_path / "one" / "chunks.json", CHUNKS_SCHEMA)
    two = read_json(tmp_path / "two" / "waves.json", WAVES_SCHEMA)
    assert list(one)[:2] == ["schema", "plan_sha256"]
    assert two["plan_sha256"] == one["plan_sha256"] == plan(lines, budget).plan_sha256
    assert one["n_max"] == budget.n_max() and one["greedy_count"] == 49
    assert one["skeleton"]["ln_start"] == 1
    first = one["chunks"][0]
    assert set(first) == {
        "id", "ln_start", "ln_end", "chars", "fidelity", "sha256", "pages",
    }  # fmt: skip
    assert first["pages"][0]["chars"] <= budget.page_chars
    assert two["waves"][0] == [c["id"] for c in one["chunks"][::-1]][:WAVE_SIZE]
    assert (tmp_path / "one" / "chunks.json").stat().st_mode & 0o777 == 0o600


def test_chunks_json_changes_when_a_line_changes(tmp_path) -> None:
    budget = tier_budget(24)
    lines = tier_fixture(6)
    changed = list(lines)
    changed[9] = changed[9].replace("t" * 5, "u" + "t" * 4, 1)
    first, second = plan(lines, budget), plan(changed, budget)
    assert first.plan_sha256 != second.plan_sha256


def test_content_key_changes_only_for_the_chunk_whose_lines_changed() -> None:
    budget = tier_budget(24)
    lines = tier_fixture(6)
    changed = list(lines)
    changed[9] = changed[9].replace("t" * 5, "u" + "t" * 4, 1)  # same size, chunk 3
    assert changed[9] != lines[9] and len(changed[9]) == len(lines[9])

    def keys(chunks):
        return [content_key(c, "brief", "model-a", "policy") for c in chunks]

    before, after = keys(plan(lines, budget).chunks), keys(plan(changed, budget).chunks)
    assert len(before) == len(after) == 6
    assert [a != b for a, b in zip(before, after, strict=True)] == [
        n == 2 for n in range(6)
    ]
    chunk = plan(lines, budget).chunks[0]
    base = content_key(chunk, "brief", "model-a", "policy")
    for other in (("b2", "model-a", "policy"), ("brief", "m2", "policy"),
                  ("brief", "model-a", "p2")):  # fmt: skip
        assert content_key(chunk, *other) != base


# --- reading frozen.jsonl, and the real reduced shape -------------------------


def test_load_lines_splits_on_newline_only(tmp_path) -> None:
    odd = "a\u2028b\u2029c\u0085d\x0be\x0cf\x1cg"
    lines = [text_line(1, odd), text_line(2, "plain")]
    path = tmp_path / "frozen.jsonl"
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    assert load_lines(path) == lines
    assert len(odd.splitlines()) > 1  # str.splitlines would have cut the line
    assert [c.ln_end for c in plan(load_lines(path), Budget()).chunks] == [2]
    path.write_bytes(b"")
    assert load_lines(path) == []
    assert plan([], Budget()).chunks == ()


def test_plan_reads_a_reduced_log_and_keeps_tool_pairs_whole(tmp_path) -> None:
    records = []
    for i in range(12):
        records.append(
            {"type": "user", "message": {"content": f"task {i} " + "w" * 90}}
        )
        use = {"type": "tool_use", "id": f"t{i}", "name": "Bash",
               "input": {"command": "pytest " + "x" * 90}}  # fmt: skip
        records.append({"type": "assistant", "message": {"content": [use]}})
        records.append(
            {
                "type": "user",
                "message": {
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": f"t{i}",
                            "content": "r" * 90,
                        }
                    ]
                },
            }
        )
    log = tmp_path / "session.jsonl"
    log.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    reduced = reduce(capture(log), tmp_path / "run")
    assert reduced.frozen_lines == len(records)
    assert load_lines(reduced.frozen_path) == reduced.lines
    budget = Budget(chunk_chars=1000)
    p = plan(reduced, budget)
    assert len(p.chunks) > 3 and p.skeleton is None
    check_plan(p, reduced.lines, budget)
    for c in p.chunks:  # every chunk holds whole use/result pairs
        kinds = [json.loads(line)["content"][0]["type"] for line in c.lines]
        assert kinds.count("tool_use") == kinds.count("tool_result")
    write_chunks(p, tmp_path / "run", budget)
    assert read_json(tmp_path / "run" / "chunks.json", CHUNKS_SCHEMA)["chunks"]


def test_shortening_never_makes_a_line_longer() -> None:
    line = text_line(1, "x" * (F1_TEXT + 3))  # cut saves less than the marker
    assert chunking._shorten(line, 1) == line
    assert len(chunking._shorten(text_line(1, "x" * 4000), 2)) < 700
    assert chunking._shorten("not json", 1) == "not json"
