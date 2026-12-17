"""The approval digest ``lib/approvals.py`` (design 10.1 and 10.2, the C-1 part).

Every test works in ``tmp_path``. Each negative sits beside the case it breaks. ``parse``, ``record`` and ``current``
are a later increment: a static test pins that this module does not define them.
"""

import ast
import hashlib
import json

import pytest

from .loader import SCRIPTS, load_lib

approvals = load_lib("approvals")

RUN = "icu-demo-run"
BLOCK = f"{approvals.BLOCK_BEGIN}\nTo approve, send one of these lines.\n{approvals.BLOCK_END}\n"
# The digest of the fixed inputs of ``make_run`` below, pinned so a later increment cannot drift the recipe.
GOLDEN_PUSH = "09527e0105c195fb694ba6dedbb2d247aa57f8d757b285862399b8a93ef93fa2"
MACHINE = {"items": [{"name": "Alpha", "list": "90010"}], "total": 1}


def make_run(
    folder,
    preview_md="Preview body\n",
    rollover_md="Rollover body\n",
    handmade_md="Handmade body\n",
):
    """Write the seven files of a made-up run and return the folder."""
    folder.mkdir(exist_ok=True)
    for name in ("preview.json", "changes.json", "handmade.json"):
        (folder / name).write_text(
            json.dumps(MACHINE, sort_keys=True), encoding="utf-8"
        )
    for name, body in (
        ("preview.md", preview_md),
        ("rollover.md", rollover_md),
        ("handmade.md", handmade_md),
    ):
        (folder / name).write_text(body + BLOCK, encoding="utf-8")
    return folder


def args(folder, kind):
    machine, owners = approvals.BINDS[kind]
    return kind, RUN, folder / machine, {n: folder / n for n in owners}


def run_digest(folder, kind):
    return approvals.digest(*args(folder, kind))


# ---------------------------------------------------------------- markers and strip_block
def test_block_markers_are_the_two_design_lines():
    assert approvals.BLOCK_BEGIN == "<!-- approval-lines -->"
    assert approvals.BLOCK_END == "<!-- /approval-lines -->"


def test_strip_block_cuts_both_marker_lines_and_nothing_else():
    text = f"head\r\n\ntail line\n{BLOCK}after\n"
    assert approvals.strip_block(text) == "head\r\n\ntail line\nafter\n"
    assert approvals.strip_block(text.encode()) == b"head\r\n\ntail line\nafter\n"


def test_strip_block_refuses_no_block_two_blocks_and_a_lone_marker():
    for bad in (
        "no block here\n",
        BLOCK + BLOCK,
        approvals.BLOCK_BEGIN + "\n",
        approvals.BLOCK_END + "\n",
    ):
        with pytest.raises(approvals.ApprovalError) as err:
            approvals.strip_block(bad)
        assert err.value.code == "E-CLK-APPROVAL-STALE"
    with pytest.raises(
        approvals.ApprovalError
    ):  # the end line comes before the begin line
        approvals.strip_block(f"{approvals.BLOCK_END}\n{approvals.BLOCK_BEGIN}\n")


def test_a_marker_inside_a_longer_line_is_not_a_block():
    with pytest.raises(approvals.ApprovalError):
        approvals.strip_block(
            f"text {approvals.BLOCK_BEGIN}\nmore {approvals.BLOCK_END}\n"
        )


# ---------------------------------------------------------------- digest
def test_digest_of_fixed_inputs_equals_the_golden_value(tmp_path):
    full = run_digest(make_run(tmp_path / "run"), "push")
    assert len(full) == 64 and set(full) <= set("0123456789abcdef")
    assert full == GOLDEN_PUSH
    assert approvals.code(full) == GOLDEN_PUSH[:12]
    assert len(approvals.code(full)) == 12


def test_digest_recipe_is_the_canonical_projection(tmp_path):
    folder = make_run(tmp_path / "run")
    body = hashlib.sha256(b"Preview body\n").hexdigest()
    projection = {
        "kind": "push",
        "run": RUN,
        "machine": MACHINE,
        "owner_files": {"preview.md": body},
    }
    canonical = json.dumps(
        projection, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    assert run_digest(folder, "push") == hashlib.sha256(canonical.encode()).hexdigest()


def test_re_rendering_only_the_block_keeps_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = {k: run_digest(folder, k) for k in approvals.BINDS}
    for name in ("preview.md", "rollover.md", "handmade.md"):
        path = folder / name
        path.write_text(
            path.read_text().replace(
                "To approve", "A different block text, with a code 0123456789ab"
            )
        )
    assert {k: run_digest(folder, k) for k in approvals.BINDS} == before


def test_a_changed_machine_file_changes_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = run_digest(folder, "push")
    (folder / "preview.json").write_text(json.dumps({**MACHINE, "total": 2}))
    assert run_digest(folder, "push") != before


def test_the_same_machine_value_laid_out_differently_keeps_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = run_digest(folder, "push")
    (folder / "preview.json").write_text(json.dumps(MACHINE, indent=4))
    assert run_digest(folder, "push") == before


def test_an_owner_file_changed_outside_its_block_changes_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    before = run_digest(folder, "push")
    (folder / "preview.md").write_text("Preview body, edited\n" + BLOCK)
    assert run_digest(folder, "push") != before
    # a trailing space is a change too: no whitespace is normalised
    folder = make_run(tmp_path / "run2")
    (folder / "preview.md").write_text("Preview body \n" + BLOCK)
    assert run_digest(folder, "push") != run_digest(make_run(tmp_path / "run3"), "push")


def test_a_file_with_no_block_or_two_blocks_cannot_be_hashed(tmp_path):
    for body in ("Preview body\n", "Preview body\n" + BLOCK + BLOCK):
        folder = make_run(tmp_path / f"run{len(body)}")
        (folder / "preview.md").write_text(body)
        with pytest.raises(approvals.ApprovalError) as err:
            run_digest(folder, "push")
        assert err.value.code == "E-CLK-APPROVAL-STALE"
    # the same holds for the other owner file of a kind
    folder = make_run(tmp_path / "runr")
    (folder / "rollover.md").write_text("no block\n")
    with pytest.raises(approvals.ApprovalError):
        run_digest(folder, "rollover")
    assert run_digest(
        folder, "push"
    )  # a kind that does not bind rollover.md is not affected


def test_preview_md_is_bound_by_every_kind_and_rollover_md_by_the_rollover_kind_only(
    tmp_path,
):
    folder = make_run(tmp_path / "base")
    base = {k: run_digest(folder, k) for k in approvals.BINDS}
    assert len(set(base.values())) == 3  # the kind is part of the projection

    edited_preview = make_run(tmp_path / "p", preview_md="Preview body, edited\n")
    changed = {k: run_digest(edited_preview, k) != base[k] for k in approvals.BINDS}
    assert changed == {"push": True, "rollover": True, "handmade": True}

    edited_rollover = make_run(tmp_path / "r", rollover_md="Rollover body, edited\n")
    changed = {k: run_digest(edited_rollover, k) != base[k] for k in approvals.BINDS}
    assert changed == {"push": False, "rollover": True, "handmade": False}

    edited_handmade = make_run(tmp_path / "h", handmade_md="Handmade body, edited\n")
    changed = {k: run_digest(edited_handmade, k) != base[k] for k in approvals.BINDS}
    assert changed == {"push": False, "rollover": False, "handmade": True}


def test_the_run_id_and_the_kind_are_in_the_digest(tmp_path):
    folder = make_run(tmp_path / "run")
    kind, _, machine, owners = args(folder, "push")
    assert approvals.digest(kind, "icu-other-run", machine, owners) != run_digest(
        folder, "push"
    )


def test_a_wrong_file_set_or_kind_is_refused(tmp_path):
    folder = make_run(tmp_path / "run")
    with pytest.raises(ValueError):
        approvals.digest(
            "push",
            RUN,
            folder / "preview.json",
            {
                "preview.md": folder / "preview.md",
                "rollover.md": folder / "rollover.md",
            },
        )
    with pytest.raises(ValueError):
        approvals.digest(
            "push", RUN, folder / "changes.json", {"preview.md": folder / "preview.md"}
        )
    with pytest.raises(ValueError):
        approvals.digest(
            "probe-delete",
            RUN,
            folder / "preview.json",
            {"results.md": folder / "preview.md"},
        )


def test_a_missing_or_unreadable_machine_file_is_refused(tmp_path):
    folder = make_run(tmp_path / "run")
    (folder / "preview.json").write_text("not json")
    with pytest.raises(approvals.ApprovalError) as err:
        run_digest(folder, "push")
    assert err.value.code == "E-CLK-STATE-INVALID"
    (folder / "preview.json").unlink()
    with pytest.raises(approvals.ApprovalError):
        run_digest(folder, "push")


# ---------------------------------------------------------------- codes stay out
@pytest.mark.parametrize(
    "bad",
    [
        {"code": "0123456789ab"},
        {"items": [{"approval_code": "x"}]},
        {"push_codes": []},
        {"items": ["approved ap-icu-demo-run-push-0123456789ab"]},
        {"note": "ap-icu-demo-run-rollover-0123456789ab"},
    ],
)
def test_a_machine_file_holding_a_code_is_refused(tmp_path, bad):
    folder = make_run(tmp_path / "run")
    (folder / "preview.json").write_text(json.dumps(bad))
    with pytest.raises(approvals.ApprovalError) as err:
        run_digest(folder, "push")
    assert err.value.code == "E-CLK-STATE-INVALID"
    with pytest.raises(approvals.ApprovalError):
        approvals.check_machine(bad)


def test_a_machine_value_with_words_that_only_look_close_is_accepted():
    approvals.check_machine(
        {"decode": 1, "barcode_scan": "x", "items": [{"name": "Encode the codec"}]}
    )


def test_a_code_found_outside_the_block_fails_the_check(tmp_path):
    line = "approved ap-icu-demo-run-push-0123456789ab"
    inside = f"Body\n{approvals.BLOCK_BEGIN}\n{line}\n{approvals.BLOCK_END}\n"
    approvals.check_codes_only_in_block(inside)  # the passing case
    approvals.check_codes_only_in_block(inside, codes=["0123456789ab"])

    outside = f"Body mentions {line}\n{approvals.BLOCK_BEGIN}\n{line}\n{approvals.BLOCK_END}\n"
    with pytest.raises(approvals.ApprovalError) as err:
        approvals.check_codes_only_in_block(outside)
    assert err.value.code == "E-CLK-STATE-INVALID"

    bare = f"Body shows ap-icu-demo-run-handmade-0123456789ab\n{approvals.BLOCK_BEGIN}\n{approvals.BLOCK_END}\n"
    with pytest.raises(approvals.ApprovalError):
        approvals.check_codes_only_in_block(bare)

    with pytest.raises(
        approvals.ApprovalError
    ):  # a known code printed on its own, outside
        approvals.check_codes_only_in_block(
            f"Code 0123456789ab\n{BLOCK}", codes=["0123456789ab"]
        )

    with pytest.raises(approvals.ApprovalError):  # no block at all cannot be judged
        approvals.check_codes_only_in_block("nothing\n")


# ---------------------------------------------------------------- what C-1 does not build
def test_this_module_has_no_parse_or_record_and_imports_little():
    tree = ast.parse((SCRIPTS / "lib" / "approvals.py").read_text(encoding="utf-8"))
    defined = {
        n.name
        for n in ast.walk(tree)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    assert not defined & {"parse", "record", "current"}
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module.split(".")[0])
    assert imports <= {"hashlib", "json", "re", "pathlib", "lib"}
    assert not hasattr(approvals, "parse") and not hasattr(approvals, "record")
