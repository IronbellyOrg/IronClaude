f1d859c1b67f36cd8a6b6aa4f925882c7bbca7c9
## review r1-1 (A1): blocking family worker-flipped-status (F1.1)
defect form: a checker trusts a first line of Status: complete without knowing that the checker itself wrote it, so a worker can skip the quiet check
command: grep -n -E 'Status: complete|Status: incomplete|quiet_status' src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
before-output:
iterplan.py (_check_cards): if ctx.run.p(rel).read_text().split("\n",1)[0] == "Status: complete": continue
iterplan.py (_check_cards): if text.split("\n", 1)[0] == "Status: incomplete": ... write complete
iterplan.py (_check_buckets): if text.split("\n", 1)[0] == "Status: incomplete": quiet_status(...) then flip
coupled sites: _check_cards, _check_buckets, themes.check_file and cards.check_batches (flipped_ok), the tests of both checks
after:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:327:    code, label = state.quiet_status(target, started_at=ctx.args.started_at)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:606:    """Judge every batch file; only when all pass and each file is quiet does the first line flip to `Status: complete`."""
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:613:        done, label = cards.flip_when_quiet(ctx.run, rel, _started_epoch(ctx, rel))
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:666:    """Judge buckets.md; only when it passes and the file is quiet does its first line flip to `Status: complete`."""
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:675:    done, label = cards.flip_when_quiet(ctx.run, rel, _started_epoch(ctx, rel))
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:282:def flip_when_quiet(run: state.Run, rel: str, started_at: float | None) -> tuple[bool, str]:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:283:    """Flip a checked stub to `Status: complete`, only after `quiet` exits 0, and remember what the checker wrote.
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:285:    A first line of `Status: complete` is trusted only when the file is byte for byte what this checker flipped before; a worker that
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:286:    sets the line itself (or edits a flipped file) has it put back to `Status: incomplete` and must wait out the quiet time again.
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:292:    if head == "Status: complete":
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:295:        f.write_text("Status: incomplete" + sep + rest, encoding="utf-8")   # not the checker's own flip: back to a stub, mtime restarts
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:297:    code, label = state.quiet_status(f, started_at=started_at)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:300:    flipped = "Status: complete" + sep + rest
