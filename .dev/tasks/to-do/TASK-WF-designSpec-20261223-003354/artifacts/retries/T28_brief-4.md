pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 28: Write the four briefs from the research and the output contract

Acceptance criteria:
- `uv run pytest tests/skills/test_handoff_protocol_skill.py -v` passes with the briefs present: the skill and its four refs exist; each ref the skill loads is named in it; the refs contain every `SECTIONS` heading of Task 8; the assembler brief asks for exactly the nine model section headings as document headings (the `## Fix map` heading of the revise-mode instruction and its example are not counted; G4); the reviewer brief's allowed key list equals `V1_FIELDS` plus `citations`; the reviewer brief states the `Read:` line form of Task 15 (F5); the research practices appear (a test checks the seven named phrases); none of the eval-only switch strings appears in the briefs; the assembler brief holds the strings `## Fix map` and `fixmap-v1` and the ledger row id form, and its example passes `findings.parse_fixmap` with `ok` true (F1).
- The research deliverable of the issue exists and is cited: the brief folder `.dev/brainstorms/20261222-2032-handoff-v2-review-panel/enrichment/research-light.md` lists at least 8 candidates with install lines, the star-floor note and a "what no candidate does" section (a one-time grep recorded in `./artifacts/t28-research-check.md` shows these three parts; no repository test reads the file; F16).
- Task result names the brainstorm folder that holds the agent roles, model choices, batching, quality, time and cost debate.

Ids in source order: T28.AC1 to T28.AC3 are the three bullets above, first to last.

Steps:
1. **Restore the base.** Restore the four refs and `tests/skills/test_handoff_protocol_skill.py` from tree `bdddfd161f89bfe0e56ef1e4912bf475b7dc7c93`. Change only what follows; I found no mismatch in `output-contract.md`.

2. **`reviewer-brief.md`, `anchor` bullet (`attempt-3.diff:198`), fixes F28.9.** Replace the whole bullet with:
   > - `anchor`: 12 to 200 characters copied exactly from the draft, a passage that occurs only once in it (only the first match counts). Every blocking finding carries one. A finding counts as fixed only when the anchored line changes or the new item is put directly after it, so anchor on the bullet the fix will change, never on a heading. For an omission, copy a passage of the bullet the missing item should follow (in an empty section, its `none` bullet): an item farther down the section does not count. For a credential value, copy a passage of the value's own line that does not contain the value; the closing mark and citation, such as `(observed) [L5]`, are long enough. If the passage occurs twice, let it start on the line above or run on into the next line, with one space for the line break.

   - **Short lines:** the shortest ending, `(unknown) [L1]`, has 14 characters, so every bullet that follows the format has a valid passage.
   - **Repeated endings:** a passage across a line break works because matching flattens whitespace and the span covers both lines (`findings.py:463-491`).

3. **`reviewer-brief.md`, `refs` bullet (`attempt-3.diff:199`): the reviser can lose a claim.**
   - **Mismatch:** the brief says the reviser sees "your claim and anchor" (`attempt-3.diff:197`). Findings without refs whose spans are within 3 lines are merged (`findings.py:563-568`). The row keeps only the first claim and anchor (`src/superclaude/cli/review/ledger.py:217-234`), and only that reaches the reviser (`src/superclaude/cli/review/handoff/assemble.py:267-279`).
   - **Why it works:** a plain number counts as a ref (`findings.py:521-523`), and different refs prevent the merge.
   - **Change:** replace the bullet with the text below, and add `"refs": ["131"]` to the example finding.
   > - `refs`: on every finding, one string: the log line number it is about, digits only, such as `["131"]`. If another of your findings has that number, write `131.2`. Nearby findings without different numbers are merged, and the reviser then sees only the first claim.
   > - `anchor2` (a second passage) is optional.

4. **All three model briefs: the credential rule can get the whole reply refused.**
   - **Mismatch:** the assembler must cut a quote "just before the value and add nothing in its place" (`attempt-3.diff:65`). For `password: abc123` that leaves `password: (observed) [L5]`. The password pattern accepts any 8 characters that are not spaces or quotes (`src/superclaude/cli/audit/credential_scanner.py:43`), so it matches `(observed)`. The reply is refused as `scan_hit` (`src/superclaude/cli/review/handoff_cmd.py:1048-1049`). This is the likely case, because the scan already redacts values of 8 or more characters.
   - **`assembler-brief.md`, `attempt-3.diff:55`,** append: "A secret scan refuses the whole reply when `password:`, `passwd:` or `pwd=` is directly followed by a word of 8 or more characters, and a status mark or a marker counts as one: write ` ; ` after it."
   - **`assembler-brief.md`, `attempt-3.diff:65`,** replace the "In a quote" and "Elsewhere" sentences with: "Remove it from every line that holds it. In a quote, cut that item's text just before the value and write ` ;` there. Elsewhere, replace the value with ` ;`."
   - **`chunk-brief.md` (`attempt-3.diff:122`) and `reviewer-brief.md` (`attempt-3.diff:202`),** append: "Do not write `password:` or `pwd=` directly before other text or a marker: a secret scan then refuses the whole reply."
   - The extra ` ;` is safe in Standing instructions, because punctuation is ignored there (`src/superclaude/cli/review/handoff/contract.py:135`).

5. **Two smaller mismatches.**
   - **Standing instructions (`attempt-3.diff:66`):** the reviser must reject a finding about a wrong mark or citation. A rejected row stays open (`ledger.py:380-382`) and still blocks (`ledger.py:125-130`). The check ignores marks and citations there (`contract.py:119`). Replace the line with: "In Standing instructions you may also correct a status mark or citation. Reject any other finding there. A rejected finding stays open and stops the handoff, so reject only what the input cannot fix."
   - **Chunk `quote` (`attempt-3.diff:109`):** it is compared with the raw JSON text (`src/superclaude/cli/review/handoff/accept.py:367`), so a decoded quotation mark or line break never matches. The quote is then dropped with a warning. Change the wording to "copied exactly from one record of your chunk, with no quotation mark, backslash or line break in it".

6. **Tests.** Import `ledger` from `superclaude.cli.review`. In the `cut_after_80` case (`attempt-3.diff:428`), use `("", " ;", ";", [])`. In the last test, also assert that `"directly above"` and `"full bullet"` are absent from `REVIEWER`. Then add:

```python
DRAFT = """## Goal and current status
- latest goal: ship the parser (observed) [L3]
- db login VALUE (observed) [L5]

## Open problems
- none: no open problems (unknown) [L1]
"""
GOAL, NONE = "latest goal: ship the parser", "none: no open problems"
NEW = "- new item (observed) [L4]"


def _merged(*pairs):
    lines = [
        json.dumps({"id": f"F{i}", "severity": "MAJOR", "blocking": True,
                    "category": "other", "anchor": a, "refs": r, "claim": f"c{i}"})
        for i, (a, r) in enumerate(pairs)
    ]
    text = engine.project_v1(_block("\n".join(lines) + "\n"))
    assert text
    book = ledger.new_ledger("draft-1.md", cap=2)
    ledger.merge_round(book, DRAFT, 1, [{"reviewer_id": "ra-1", "text": text}])
    return book


@pytest.mark.parametrize(
    ("anchor", "old", "new", "fixed"),
    [
        ("(observed) [L5]", "VALUE", ";", True),
        ("(observed) [L5] ## Open problems", "VALUE", ";", True),
        ("[L3] - db login", "VALUE", ";", True),
        (GOAL, "VALUE", ";", False),  # the bullet above the value
        (GOAL, "[L3]\n", f"[L3]\n{NEW}\n", True),
        (NONE, f"- {NONE} (unknown) [L1]", NEW, True),
    ],
)
def test_an_anchor_the_brief_allows_counts_as_fixed(anchor, old, new, fixed):
    out = ledger.apply_revision(
        _merged((anchor, ["5"])), DRAFT, DRAFT.replace(old, new),
        [{"id": "L1", "action": "applied"}],
    )
    assert out["resolved_check" if fixed else "named_not_touched"] == ["L1"]


def test_refs_keep_nearby_findings_apart():
    near = "(observed) [L5]"
    assert len(_merged((GOAL, []), (near, []))["rows"]) == 1
    assert len(_merged((GOAL, ["3"]), (near, ["5"]))["rows"]) == 2


def test_a_cut_credential_passes_the_secret_scan():
    assert accept.has_secret("- db password: (observed) [L5]")
    assert not accept.has_secret("- db password: ; (observed) [L5]")
    assert not any(accept.has_secret(text) for text in REFS.values())
```

7. **Verify.** Run `uv run pytest tests/skills/test_handoff_protocol_skill.py -v`, `make lint`, `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/tasks` paths.

differs-by: each repair the briefs allow is proved by running it through the real program (`ledger.merge_round`, then `ledger.apply_revision`, plus `accept.has_secret`), instead of pinning the sentence that describes it.
