"""Context readiness does not depend on a project index file (issue 1788)."""

from superclaude.execution.reflection import ReflectionEngine


def test_complete_context_scores_full_without_an_index_file(tmp_path):
    result = ReflectionEngine(tmp_path)._reflect_context(
        "task", {"current_branch": "b", "git_status": "clean"}
    )
    assert result.score == 1.0
    assert result.concerns == []


def test_missing_essential_key_still_lowers_the_score(tmp_path):
    result = ReflectionEngine(tmp_path)._reflect_context(
        "task", {"git_status": "clean"}
    )
    assert result.score < 0.7
    assert result.concerns
