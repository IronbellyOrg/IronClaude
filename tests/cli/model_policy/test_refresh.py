"""Edition refresh evidence, offline. Names and numbers are synthetic or already in
the tier page."""

from __future__ import annotations

import functools
import json
from pathlib import Path

import httpx
import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.model_policy import lookup, policy, refresh

TIER_PAGE = (
    Path(__file__).resolve().parents[3]
    / "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md"
)
BASE = lookup.PAGE_BASE

PAGE = f"""
### 2a. Scoreboard, Intelligence Index v5.0.2

| Model | Provider | Status | Intelligence (v5.0.2) | HLE |
|---|---|---|---|---|
| Muse Wonder (Max) [h] | p | **Tier 2** | 44 | 1 |
| Example Alpha 1.5 (High) [a] | p | Candidate (not placed) | 40 (v5.1) | 1 |
| Example Beta [b] | p | Excluded | 19 | 1 |
| Example Old [a] | p | Removed (replaced) | 40 (v4.0) | 1 |

- **[a]** See {BASE}example-from-note for this row.
  A second line of the note.
- **[b]** Two pages: {BASE}example-one
  and {BASE}example-two.
- **[h]** Also {BASE}not-used here.
"""


def entry(effort, window=1000000, price=2.0, **scores):
    values = dict.fromkeys(policy.BENCHMARKS, "n/a")
    values.update(scores)
    prices = {"input": price, "cached_input": "n/a", "output": "n/a"}
    return lookup.Entry(effort, values, prices, window)


def page(*entries, edition="v5.1"):
    by_effort = {e.effort: e for e in entries}
    return lookup.ModelPage(edition, "s", "2027-01-05", entries[0], by_effort)


def reader(pages, seen=None):
    def read_page(slug):
        if seen is not None:
            seen.append(slug)
        if slug not in pages:
            raise lookup.LookupFailed("HTTP 404")
        return pages[slug]

    return read_page


PAGES = {
    "muse-wonder": page(entry("max", intelligence_index=44)),
    "example-from-note": page(
        entry("max", intelligence_index=50),
        entry("high", window="n/a", price="n/a", intelligence_index=45),
    ),
    "example-beta": page(entry("default")),
}


def test_rows_keys_statuses_links_and_history():
    seen = []
    document = refresh.build(PAGE, reader(PAGES, seen), "2027-01-05")
    assert list(document) == [
        "schema",
        "parent",
        "read",
        "table_editions",
        "page_editions",
        "rows",
        "historical",
        "complete",
    ]
    assert document["schema"] == "model-edition-refresh/1"
    assert document["historical"] == [{"name": "Example Old", "row_edition": "v4.0"}]
    assert seen == ["muse-wonder", "example-from-note", "example-beta"]
    wonder, alpha, beta = document["rows"]
    for row in document["rows"]:
        assert list(row) == [
            "name",
            "model_id",
            "status",
            "row_edition",
            "lookup",
            "edition",
            "effort",
            "scores",
            "price_per_million",
            "context_window_tokens",
        ]
    assert (wonder["name"], wonder["model_id"], wonder["status"]) == (
        "Muse Wonder (Max)",
        "muse-wonder-1.0",
        "placed",
    )
    assert (alpha["name"], alpha["status"]) == ("Example Alpha 1.5 (High)", "candidate")
    assert beta["status"] == "excluded"
    assert [r["lookup"]["link_source"] for r in document["rows"]] == [
        "published",
        "footnote",
        "derived",  # its footnote names two pages
    ]
    # The named effort's scores; price and window as the page publishes them.
    assert (alpha["effort"], alpha["scores"]["intelligence_index"]) == ("high", 45)
    assert alpha["price_per_million"]["input"] == 2.0
    assert alpha["context_window_tokens"] == 1000000
    assert alpha["price_per_million"]["output"] == "n/a"
    assert "input price from the page's own effort" in alpha["lookup"]["note"]
    assert "context window from another effort" in alpha["lookup"]["note"]
    assert wonder["scores"]["hle_diamond"] == "n/a"
    assert document["table_editions"] == ["v5.0.2", "v5.1"]
    assert document["page_editions"] == ["v5.1"]
    assert document["complete"] is True


def test_the_named_efforts_own_price_and_window_are_reported():
    high = entry("high", window=200000, price=9.0, intelligence_index=45)
    pages = dict(PAGES, **{"example-from-note": page(entry("max"), high)})
    alpha = refresh.build(PAGE, reader(pages), "2027-01-05")["rows"][1]
    assert alpha["price_per_million"]["input"] == 9.0
    assert alpha["context_window_tokens"] == 200000
    assert alpha["lookup"]["note"] == ""


def test_a_name_without_its_effort_writes_spaces_and_dots_as_hyphens():
    seen = []
    refresh.build(PAGE.replace(" [a]", ""), reader({}, seen), "2027-01-05")
    assert seen[1] == "example-alpha-1-5"


def test_an_unreadable_page_has_null_values_and_is_not_complete():
    pages = {k: v for k, v in PAGES.items() if k != "example-beta"}
    document = refresh.build(PAGE, reader(pages), "2027-01-05")
    beta = document["rows"][2]
    assert beta["lookup"]["outcome"] == "unreadable"
    assert beta["lookup"]["note"] == "HTTP 404"
    for key in ("edition", "effort", "scores", "price_per_million"):
        assert beta[key] is None
    assert beta["context_window_tokens"] is None
    assert document["complete"] is False


def test_two_page_editions_are_not_complete():
    pages = dict(PAGES, **{"example-beta": page(entry("max"), edition="v5.0.2")})
    document = refresh.build(PAGE, reader(pages), "2027-01-05")
    assert document["page_editions"] == ["v5.0.2", "v5.1"]
    assert document["complete"] is False


def test_the_real_tier_page_lists_every_current_row_with_placed_ids():
    text = TIER_PAGE.read_text(encoding="utf-8")
    document = refresh.build(text, reader({}), "2027-01-05")
    lines = text.split("### 2a.")[1].split("\n### ")[0].splitlines()
    cells = [[c.strip() for c in x.split("|")] for x in lines if x.startswith("|")][2:]
    current = [c for c in cells if not c[3].startswith("Removed")]
    assert len(document["rows"]) == len(current)
    assert len(document["historical"]) == len(cells) - len(current)
    names = [row["name"] for row in document["rows"]]
    assert len(names) == len(set(names))
    placed = [row for row in document["rows"] if row["status"] == "placed"]
    assert placed and all(row["model_id"] for row in placed)
    assert document["complete"] is False


@pytest.mark.parametrize(
    "text", ["no table here", PAGE.replace("Excluded", "Something else")]
)
def test_an_unusable_table_is_an_error(text):
    with pytest.raises(policy.TierPageError):
        refresh.build(text, reader(PAGES), "2027-01-05")


def model_html(slug):
    model = {"slug": slug, "effort": {"label": "max"}, "intelligenceIndex": 44}
    data = json.dumps({"initialModels": [model]})
    text = "Artificial Analysis Intelligence Index v5.1 incorporates 9 evaluations"
    return f"<p>{text}</p><script>self.__next_f.push([1,{json.dumps(data)}])</script>"


@pytest.fixture
def requests(monkeypatch):
    seen = []

    def handle(request):
        seen.append(request)
        slug = request.url.path.rsplit("/", 1)[-1]
        return httpx.Response(200, text=model_html(slug))

    client = functools.partial(httpx.Client, transport=httpx.MockTransport(handle))
    monkeypatch.setattr(httpx, "Client", client)
    monkeypatch.delenv("MODEL_WATCH_GATEWAY_URL", raising=False)
    monkeypatch.delenv("MODEL_WATCH_API_KEY", raising=False)
    return seen


def refresh_command(tiers, out):
    args = ["model-policy", "refresh-evidence", "--tiers-page", str(tiers)]
    return CliRunner().invoke(main, [*args, "--out", str(out)])


def test_the_command_reads_public_pages_and_writes_the_document(tmp_path, requests):
    tiers, out = tmp_path / "tiers.md", tmp_path / "evidence.json"
    tiers.write_text(PAGE)
    result = refresh_command(tiers, out)
    assert result.exit_code == 0, result.output
    assert "3 rows, 0 unreadable: complete" in result.output
    assert json.loads(out.read_text())["schema"] == "model-edition-refresh/1"
    assert [r.method for r in requests] == ["GET"] * 3
    assert not any("authorization" in r.headers for r in requests)
    assert tiers.read_text() == PAGE
    assert sorted(p.name for p in tmp_path.iterdir()) == ["evidence.json", "tiers.md"]


@pytest.mark.parametrize(
    ("text", "name"), [("no table here", "evidence.json"), (PAGE, "tiers.md")]
)
def test_a_bad_page_or_an_out_path_on_it_writes_nothing(tmp_path, requests, text, name):
    tiers = tmp_path / "tiers.md"
    tiers.write_text(text)
    assert refresh_command(tiers, tmp_path / name).exit_code != 0
    assert tiers.read_text() == text
    assert [p.name for p in tmp_path.iterdir()] == ["tiers.md"]
    assert requests == []
