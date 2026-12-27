"""The saved-reply sum computed apart from the recorder (issue 1666, part 02)."""

import ast
from pathlib import Path

import builders as b
import pytest
from expcost import savedsum

KINDS = ("tokens_in", "tokens_cache_read", "tokens_cache_write", "tokens_out")


def four(a, c, d, e):
    return dict(zip(KINDS, (a, c, d, e)))


def test_the_main_file_is_summed_per_requested_model(tmp_path):
    path = b.write_session(
        tmp_path,
        "s",
        [
            b.reply("r1", served="other-name", tokens=(1, 2, 3, 4)),
            b.reply("r2", tokens=(10, 20, 30, 40)),
            b.reply("r3", requested="model-b", tokens=(5, 0, 0, 0)),
            b.total({"model-a": (1, 1, 1, 1)}),
        ],
    )
    assert savedsum.saved_sum(path) == {"model-a": four(11, 22, 33, 44), "model-b": four(5, 0, 0, 0)}


def test_helper_files_are_summed_nested_ones_included(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r2", tokens=(2, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h2", [b.reply("r3", tokens=(3, 3, 3, 3))], depth=2)
    assert savedsum.saved_sum(path) == {"model-a": four(6, 6, 6, 6)}


def test_the_last_line_of_a_reply_counts(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(1, 1, 1, 1)), b.reply("r1", tokens=(1, 1, 1, 9))])
    assert savedsum.saved_sum(path) == {"model-a": four(1, 1, 1, 9)}


def test_a_reply_id_in_two_files_counts_once_with_the_larger_copy(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(2, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r1", tokens=(2, 2, 2, 7))])
    assert savedsum.saved_sum(path) == {"model-a": four(2, 2, 2, 7)}


def test_crossed_counts_raise(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(3, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r1", tokens=(2, 3, 2, 2))])
    with pytest.raises(savedsum.SavedSumError, match="r1"):
        savedsum.saved_sum(path)


def test_copies_that_name_different_models_raise(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(2, 2, 2, 2))])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r1", requested="model-b", tokens=(2, 2, 2, 2))])
    with pytest.raises(savedsum.SavedSumError, match="r1"):
        savedsum.saved_sum(path)


def test_a_synthetic_line_is_not_a_reply(tmp_path):
    path = b.write_session(tmp_path, "s", [b.synthetic(), b.reply("r1")])
    assert savedsum.saved_sum(path) == {"model-a": four(1, 1, 1, 1)}


@pytest.mark.parametrize("broken", ['{"type": "assistant", "x": "' + b.MARKER, '["' + b.MARKER + '"]'])
def test_a_broken_line_raises_naming_file_and_line_only(tmp_path, broken):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    path.write_text(path.read_text() + broken + "\n")
    with pytest.raises(savedsum.SavedSumError) as caught:
        savedsum.saved_sum(path)
    assert "s.jsonl:2" in str(caught.value) and b.MARKER not in str(caught.value)
    error = caught.value
    assert error.__cause__ is None and (error.__context__ is None or error.__suppress_context__)


@pytest.mark.parametrize("field", ["requestedModel", "output_tokens"])
def test_a_reply_without_a_model_or_a_count_raises(tmp_path, field):
    line = b.reply("r1")
    del (line if field == "requestedModel" else line["message"]["usage"])[field]
    path = b.write_session(tmp_path, "s", [line])
    with pytest.raises(savedsum.SavedSumError, match="s.jsonl:1"):
        savedsum.saved_sum(path)


def test_the_module_imports_nothing_from_the_recorder():
    tree = ast.parse(Path(savedsum.__file__).read_text())
    names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
    from_imports = [n for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
    assert not [n for n in names if n.split(".")[0] == "expcost"]
    assert not [n for n in from_imports if n.level or (n.module or "").split(".")[0] == "expcost"]
