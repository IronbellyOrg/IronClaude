e76dd9b83444b9ae50b5894615abcab9ee6359a2
family: stale-out
defect form: a failure path of extract leaves an earlier --out file in place
command: grep -n -E "unlink|EXIT_BAD_INPUT|args.number|args.repo and args.body_file" src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
before: (see below, filled by the fixer)
coupled sites: main() argument checks; cmd_extract try/except; _atomic_write error mapping
51:EXIT_BAD_INPUT = 2
411:        raise CriteriaError(EXIT_BAD_INPUT, f"cannot read {path}: {exc}") from exc
440:            Path(temp).unlink(missing_ok=True)
443:        raise CriteriaError(EXIT_BAD_INPUT, f"cannot write {path}: {exc}") from exc
469:        raise CriteriaError(EXIT_BAD_INPUT, f"gh could not run: {exc}") from exc
472:            EXIT_BAD_INPUT, f"gh issue view failed (exit {result.returncode})"
480:        raise CriteriaError(EXIT_BAD_INPUT, "gh returned an unreadable answer") from exc
490:            body = _fetch_body(args.repo, args.number)
492:            raise CriteriaError(EXIT_BAD_INPUT, "extract needs --repo or --body-file")
494:        block = render_block(args.number, sha256_text(body), items)
497:        out.unlink(missing_ok=True)
502:                "issue": args.number,
580:    if args.command == "extract" and args.number < 1:
582:        return EXIT_BAD_INPUT
583:    if args.command == "extract" and args.repo and args.body_file:
585:        return EXIT_BAD_INPUT
after:
51:EXIT_BAD_INPUT = 2
411:        raise CriteriaError(EXIT_BAD_INPUT, f"cannot read {path}: {exc}") from exc
440:            Path(temp).unlink(missing_ok=True)
443:        raise CriteriaError(EXIT_BAD_INPUT, f"cannot write {path}: {exc}") from exc
469:        raise CriteriaError(EXIT_BAD_INPUT, f"gh could not run: {exc}") from exc
472:            EXIT_BAD_INPUT, f"gh issue view failed (exit {result.returncode})"
480:        raise CriteriaError(EXIT_BAD_INPUT, "gh returned an unreadable answer") from exc
487:        if args.number < 1:
488:            raise CriteriaError(EXIT_BAD_INPUT, "--number must be a positive integer")
492:            body = _fetch_body(args.repo, args.number)
494:            raise CriteriaError(EXIT_BAD_INPUT, "extract needs --repo or --body-file")
496:        block = render_block(args.number, sha256_text(body), items)
500:            out.unlink(missing_ok=True)
507:                "issue": args.number,
