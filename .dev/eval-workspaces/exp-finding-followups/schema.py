"""Row shapes of the finding follow-ups experiment (issue 1674, design spec section 4).

Rows are plain dictionaries; make_row is the only way the parts build one.
"""

FINDING_FIELDS = (
    "id", "package", "task", "line", "grade", "text", "path_raw", "path",
    "path_rule", "lines", "landing_commit", "owner",
)
ISSUE_FIELDS = ("number", "title", "state", "body", "url")
ANSWER_FIELDS = (
    "finding_id", "stage", "answer", "reason", "fix_kind", "commit",
    "quote_path", "quote", "how", "problem", "consequence", "same_as",
    "issue_number", "issue_quote", "serious_list", "serious_model", "proof",
    "final_answer", "group_id",
)
DRAFT_FIELDS = (
    "draft_id", "stage", "package", "source_ids", "title", "problem",
    "consequence", "path", "line", "quote", "owner", "due", "scan",
)
RATING_FIELDS = (
    "item_id", "stage", "reader", "kind", "real", "real_path", "real_quote",
    "worth_filing", "serious", "concern", "trigger", "serious_quote",
    "repeats_issue", "repeats_quote", "secret_text", "minutes",
    "check_answer", "check_quote", "check_reason",
)
USAGE_FIELDS = (
    "call_id", "stage", "role", "packet", "requested_model", "served_model",
    "input_tokens", "cache_read_tokens", "cache_write_tokens",
    "output_tokens", "first_ts", "last_ts", "status",
)

FIELDS = {
    "finding": FINDING_FIELDS,
    "issue": ISSUE_FIELDS,
    "answer": ANSWER_FIELDS,
    "draft": DRAFT_FIELDS,
    "rating": RATING_FIELDS,
    "usage": USAGE_FIELDS,
}


def make_row(kind, /, **values):
    """Return a row of type `kind` with every field in the fixed order.

    `kind` is position-only so that a field called `kind` (rating rows) can be
    passed by name. A field not given is the empty string.
    """
    if kind not in FIELDS:
        raise ValueError(f"unknown row type: {kind}")
    fields = FIELDS[kind]
    for key in values:
        if key not in fields:
            raise ValueError(f"{key} is not a field of a {kind} row")
    return {field: values.get(field, "") for field in fields}
