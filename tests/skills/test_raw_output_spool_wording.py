"""Raw output of reflect, troubleshoot and post-release goes to the spool.

The files a run decides from stay in its output folder.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "src/superclaude"


def _text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_reflect_verification_logs_go_to_the_spool():
    text = _text("skills/sc-reflect-protocol/SKILL.md")
    (rule,) = [line for line in text.splitlines() if line.startswith("- **(g) ")]
    assert "`stdout_path` and `stderr_path` name are raw output" in rule
    assert "spool `.dev/evidence/<run>/`, never under `<output>/`" in rule
    assert "`invocations.yaml` itself stays in `<output>/verify-logs/`" in rule
    assert "`.dev/evidence/.gitignore`" in rule
    assert "A spool file never holds a secret" in rule and "`[REDACTED]`" in rule


def test_troubleshoot_job_log_goes_to_the_spool_and_cards_point_at_it():
    text = _text("skills/sc-troubleshoot-protocol/SKILL.md")
    assert (
        "superclaude evidence capture --kind command --from "
        '"<output-dir>/job-<id>.log" --out "<output-dir>/job-<id>.md" --owner "<run>"'
        in text
    )
    assert "It moves the log into `.dev/evidence/<run>/`" in text
    assert "`<output-dir>/REPORT.md.draft`" in text
    card = _text("skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md")
    assert "`<output-dir>/job-<id>.md`" in card
    assert "`raw:` line, the pointer to the full log" in card
    assert "With no summary" in card
    # The agent file defines no job-log input, so the path goes into its prompt in words.
    (spawn,) = [
        ln
        for ln in text.splitlines()
        if "`evidence-validator`" in ln and "Task" in ln and "report_draft_path" in ln
    ]
    assert "write this sentence, with the real path, into the spawn prompt" in spawn
    assert "read that file wherever your instructions say to find `job-*.log`." in spawn
    assert "the copy named on the `raw:` line of `job-<id>.md`" in spawn
    assert "job_log_path" not in text


def test_post_release_transcript_goes_to_the_spool():
    text = _text("skills/sc-post-release-protocol/SKILL.md")
    assert (
        'superclaude evidence capture --kind transcript --from "<that file>" '
        '--out "<output-dir>/e2e-transcript.md" --owner "post-release-<version>"'
        in text
    )
    assert "`.dev/evidence/post-release-<version>/`" in text
    assert "under a file name that nothing in that folder has yet" in text
    assert "`post-release-report.md` + `post-release-manifest.json` written" in text
    report = _text("skills/sc-post-release-protocol/templates/post-release-report.md")
    assert "its `raw:` line (the pointer to the full copy)" in report
    assert "Never the full transcript" in report
