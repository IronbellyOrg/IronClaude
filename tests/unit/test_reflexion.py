"""
Unit tests for ReflexionPattern

Tests error learning and prevention functionality.
"""

import hashlib
import json
from datetime import datetime, timedelta

import pytest

from superclaude.pm_agent.reflexion import ReflexionPattern


class TestReflexionPattern:
    """Test suite for ReflexionPattern class"""

    def test_initialization(self):
        """Test ReflexionPattern initialization"""
        reflexion = ReflexionPattern()

        assert reflexion is not None
        assert hasattr(reflexion, "record_error")
        assert hasattr(reflexion, "get_solution")

    def test_record_error_basic(self):
        """Test recording a basic error"""
        reflexion = ReflexionPattern()

        error_info = {
            "test_name": "test_feature",
            "error_type": "AssertionError",
            "error_message": "Expected 5, got 3",
            "traceback": "File test.py, line 10...",
        }

        # Should not raise an exception
        reflexion.record_error(error_info)

    def test_record_error_with_solution(self):
        """Test recording an error with a solution"""
        reflexion = ReflexionPattern()

        error_info = {
            "test_name": "test_database_connection",
            "error_type": "ConnectionError",
            "error_message": "Could not connect to database",
            "solution": "Ensure database is running and credentials are correct",
        }

        reflexion.record_error(error_info)

    def test_get_solution_for_known_error(self):
        """Test retrieving solution for a known error pattern"""
        reflexion = ReflexionPattern()

        # Record an error with solution
        error_info = {
            "error_type": "ImportError",
            "error_message": "No module named 'pytest'",
            "solution": "Install pytest: pip install pytest",
        }

        reflexion.record_error(error_info)

        # Try to get solution for the same error
        found = reflexion.get_solution(
            {
                "error_type": "ImportError",
                "error_message": "No module named 'pytest'",
            }
        )

        assert found["solution"] == "Install pytest: pip install pytest"

    def test_unsolved_error_is_not_a_known_solution(self):
        """An error recorded without a solution is not reported as known"""
        reflexion = ReflexionPattern()
        error = {"error_type": "KeyError", "error_message": "missing key port"}

        reflexion.record_error(dict(error))
        assert reflexion.get_solution(error) is None

        reflexion.record_error({**error, "solution": ""})
        assert reflexion.get_solution(error) is None

        reflexion.record_error({**error, "solution": "Add port to the config"})
        assert reflexion.get_solution(error)["solution"] == "Add port to the config"

    def test_error_pattern_matching(self):
        """Test error pattern matching functionality"""
        reflexion = ReflexionPattern()

        # Record multiple similar errors
        errors = [
            {
                "error_type": "TypeError",
                "error_message": "expected str, got int",
                "solution": "Convert int to str using str()",
            },
            {
                "error_type": "TypeError",
                "error_message": "expected int, got str",
                "solution": "Convert str to int using int()",
            },
        ]

        for error in errors:
            reflexion.record_error(error)

        # Each lookup returns the solution of the matching record
        for error in errors:
            found = reflexion.get_solution(
                {
                    "error_type": error["error_type"],
                    "error_message": error["error_message"],
                }
            )
            assert found["solution"] == error["solution"]

    def test_reflexion_memory_persistence(self, temp_memory_dir):
        """Test that reflexion can work with memory directory"""
        reflexion = ReflexionPattern(memory_dir=temp_memory_dir)

        error_info = {
            "test_name": "test_feature",
            "error_type": "ValueError",
            "error_message": "Invalid input",
        }

        # Should not raise exception even with custom memory dir
        reflexion.record_error(error_info)

    def test_error_learning_across_sessions(self):
        """
        Test that errors can be learned across sessions

        Note: This tests the interface, actual persistence
        depends on implementation
        """
        reflexion = ReflexionPattern()

        # Session 1: Record error
        error_info = {
            "error_type": "FileNotFoundError",
            "error_message": "config.json not found",
            "solution": "Create config.json in project root",
            "session": "session_1",
        }

        reflexion.record_error(error_info)

        # Session 2: a new instance retrieves the solution
        found = ReflexionPattern().get_solution(
            {
                "error_type": "FileNotFoundError",
                "error_message": "config.json not found",
            }
        )

        assert found["solution"] == "Create config.json in project root"


def _solved(test_name):
    return {
        "test_name": test_name,
        "error_type": "ValueError",
        "error_message": "bad value",
        "solution": "fix it",
    }


def test_unsafe_test_names_stay_inside_mistakes_folder(tmp_path):
    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")
    digest = hashlib.sha256(b"a/b").hexdigest()
    # names that clean up alike, a safe name that looks like a cleaned one, and
    # two names whose hashes share their first 8 characters
    names = ["a/b", "a\\b", f"a-b-{digest}"[:100], "../../escape", "/abs/x"]
    names += ["x" * 300, 42, "x/%+!y", "x!`<!y"]

    for name in names:
        reflexion.record_error(_solved(name))

    written = list(tmp_path.rglob("*.md"))
    assert len(written) == len(names)
    assert {p.parent for p in written} == {reflexion.mistakes_dir}


def test_nothing_is_created_until_an_error_is_recorded(tmp_path):
    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")

    assert reflexion.get_solution(_solved("test_x")) is None
    assert reflexion.get_statistics()["total_errors"] == 0
    assert list(tmp_path.iterdir()) == []

    reflexion.record_error(_solved("test_x"))
    assert reflexion.solutions_file.exists()


def test_timestamp_is_utc(tmp_path):
    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")
    error = _solved("test_x")

    reflexion.record_error(error)

    stamp = datetime.fromisoformat(error["timestamp"])
    assert stamp.utcoffset() == timedelta(0)


def test_mistake_file_name_uses_the_utc_date(tmp_path, monkeypatch):
    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            # just after midnight UTC, while the local clock is a day behind
            if tz is None:
                return cls(2030, 1, 1, 23, 30)
            return cls(2030, 1, 2, 0, 30, tzinfo=tz)

    monkeypatch.setattr("superclaude.pm_agent.reflexion.datetime", Clock)
    reflexion = ReflexionPattern(memory_dir=tmp_path / "docs" / "memory")

    reflexion.record_error(_solved("test_x"))

    assert [p.name for p in reflexion.mistakes_dir.iterdir()] == [
        "test_x-2030-01-02.md"
    ]


def test_lookup_skips_a_line_that_is_not_an_object(tmp_path):
    memory_dir = tmp_path / "docs" / "memory"
    memory_dir.mkdir(parents=True)
    (memory_dir / "solutions_learned.jsonl").write_text(
        '[]\n"abc"\n' + json.dumps(_solved("test_x")) + "\n"
    )

    found = ReflexionPattern(memory_dir=memory_dir).get_solution(_solved("test_x"))

    assert found["solution"] == "fix it"


@pytest.mark.reflexion
def test_reflexion_marker_integration(reflexion_pattern):
    """
    Test that reflexion marker works with pytest plugin fixture

    If this test fails, reflexion should record the failure
    """
    # Test that fixture is properly provided
    assert reflexion_pattern is not None

    # Record a test error
    error_info = {
        "test_name": "test_reflexion_marker_integration",
        "error_type": "IntegrationTestError",
        "error_message": "Testing reflexion integration",
    }

    # Should not raise exception
    reflexion_pattern.record_error(error_info)


def test_reflexion_with_real_exception():
    """
    Test reflexion pattern with a real exception scenario

    This simulates how reflexion would be used in practice
    """
    reflexion = ReflexionPattern()

    try:
        # Simulate an operation that fails
        _ = 10 / 0  # noqa: F841
    except ZeroDivisionError as e:
        # Record the error
        error_info = {
            "test_name": "test_reflexion_with_real_exception",
            "error_type": type(e).__name__,
            "error_message": str(e),
            "traceback": "simulated traceback",
            "solution": "Check denominator is not zero before division",
        }

        reflexion.record_error(error_info)

    # Test should complete successfully
    assert True
