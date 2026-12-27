6d0083aa4077db8df280184a433920be51f738ed

## family summary-rewrite-not-atomic
defect form: a write that replaces a whole existing file whose earlier content must survive a failed write
command: grep -n -E "write_bytes\(|write_text\(|\.open\(|open\(" src/superclaude/cli/dev_archive/clean.py
before:
  197:        with tarfile.open(path, "r:gz") as tar:
  527:    target.write_text("".join(lines), encoding="utf-8")
  545:    target.write_text("".join(lines), encoding="utf-8", errors="surrogateescape")
  633:            target.write_bytes(new)
coupled sites: append_summary in clean.py; write_list and write_hits write new files of a dry run and replace nothing that must survive
after:
  197:        with tarfile.open(path, "r:gz") as tar:
  527:    target.write_text("".join(lines), encoding="utf-8")
  545:    target.write_text("".join(lines), encoding="utf-8", errors="surrogateescape")
  641:            with target.open("ab") as handle:

## family cut-before-redact
defect form: text that is cut or picked before the redactor runs, so that a token crossing the cut is no longer recognised
command: grep -n -E "redact\(|\[:200\]|\[:80\]|\[-5:\]" src/superclaude/cli/dev_archive/clean.py
before:
  578:                    counts[f"{key}={str(record[key])[:80]}"] += 1
  589:        tail = [line.strip()[:200] for line in lines if line.strip()][-5:]
  591:    return redact(out)
coupled sites: summarize in clean.py, both the jsonl branch and the log branch
after:
  568:    text = redact(data.decode("utf-8", "replace"))
  579:                    counts[f"{key}={str(record[key])[:80]}"] += 1
  590:        tail = [line.strip()[:200] for line in lines if line.strip()][-5:]
  592:    return redact(out)

## family summary-of-failed-item-not-reported
defect form: a file the real run wrote that is missing from the result when a later step for the same item fails
command: grep -n -E "summaries|result\.changed" src/superclaude/cli/dev_archive/clean.py src/superclaude/cli/dev_archive/cli.py
before:
  src/superclaude/cli/dev_archive/clean.py:556:    summaries: list[str] = field(default_factory=list)  # the summary files written
  src/superclaude/cli/dev_archive/clean.py:562:        return [c.path for c in self.deleted] + self.summaries
  src/superclaude/cli/dev_archive/clean.py:711:        if name not in result.summaries:
  src/superclaude/cli/dev_archive/clean.py:712:            result.summaries.append(name)
  src/superclaude/cli/dev_archive/cli.py:145:        ("changed since the dry run", result.changed),
  src/superclaude/cli/dev_archive/cli.py:516:    for name in result.summaries:
  src/superclaude/cli/dev_archive/cli.py:520:            root, result.changed, no_stage_under=no_stage_under, label="clean"
coupled sites: run_clean in clean.py; the staging and the summary file lines of _clean_write in cli.py
after:
  src/superclaude/cli/dev_archive/clean.py:556:    summaries: list[str] = field(default_factory=list)  # the summary files written
  src/superclaude/cli/dev_archive/clean.py:562:        return [c.path for c in self.deleted] + self.summaries
  src/superclaude/cli/dev_archive/clean.py:714:            summary = append_summary(root, item, data, result.summaries)
  src/superclaude/cli/dev_archive/cli.py:145:        ("changed since the dry run", result.changed),
  src/superclaude/cli/dev_archive/cli.py:516:    for name in result.summaries:
  src/superclaude/cli/dev_archive/cli.py:520:            root, result.changed, no_stage_under=no_stage_under, label="clean"
