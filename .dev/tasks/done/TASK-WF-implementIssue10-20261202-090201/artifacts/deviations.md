# Recorded deviations from the plan (issue 1006)

## D-1: Task 1, acceptance criterion 1 (accepted by the owner, 2026-12-02)

- Wording: `validate_record` returns `[]` for a record carrying any one of the five groups or all five.
- Behavior kept: a record whose only new group is `reconciliation`, with a claim such as `match`, is rejected, because Task 2 requires a stored result to equal the recomputation and there is no token lane to recompute from. The same record with `unknown` and a null delta is accepted. Code: `src/superclaude/cli/review/telemetry.py`, the recompute check in `_optional_group_errors`.
- Owner ruling: the owner typed "accept" in the coordinator chat on 2026-12-02, in answer to the coordinator's explanation of this gap; the coordinator relayed it with the quoted word. Scope: accept T1.AC1 as explained (keep the code, record the wording as a deviation). Per the owner, a relayed answer counts (issue 1078 records this; the WC-3 text is not yet updated).
- Ledger record: the `T1: Ruling:` line of `progress.md`.

## D-2: label pattern of the `formats` group (decided by the owner, 2026-12-02)

- Plan wording: the Constraints say every new string is a short label matching the existing run-id pattern, and Task 1 says labels must match it. That pattern is `[A-Za-z0-9._-]{1,64}`.
- Why it had to change: the ledger schema that issue 1002 shipped, `review-ledger/1` (and `review-capture/1`), contains a slash, so a record naming the real schema was invalid.
- Owner ruling: the owner typed "yes to slash" in the coordinator chat on 2026-12-02; the coordinator relayed it. Scope: allow one optional version suffix in the `formats` group only (`finding_format`, `parser`, `ledger_schema`): a name in `[A-Za-z0-9._-]{1,64}`, then optionally `/` and 1 to 4 digits. Not allowed, each pinned in a test: `../x`, `a/b/c`, a leading slash, free text. Every other label check (run id, `served_model`, context) stays as it was.
- Code: `_FORMAT_LABEL` and `_is_format_label` in `src/superclaude/cli/review/telemetry.py`. Tests: `test_formats_take_the_shipped_names_and_one_optional_version_suffix`, and the format placeholders in the tests now use the shipped names (`findings-v1`, `findings-v2`, `findings.parse_block`, `review-ledger/1`).
- Ledger record: the second `T1: Ruling:` line of `progress.md`.
