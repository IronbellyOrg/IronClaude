# The Pragmatic Output Style and Its Generated Helper

The Pragmatic output style exists in two files: the full style for the main session and a short helper copy that subagents receive. The helper is generated from the full style, and a build gate fails when it is out of date. This page is for an engineer who edits `pragmatic.md`.

Every line reference is to tag `v6.4.0` (commit `f06c16c61`).

## Why there are two files

Claude Code keeps only a 2,000-character preview of a SubagentStart hook's `additionalContext` when it is longer than 10,000 characters, so the hook sends a short helper style instead of the full one (`src/superclaude/cli/pragmatic_helper.py:3-5`). The helper is capped at 9,600 characters: the host allows 10,000 per hook string and the hook adds a 23-character header (`pragmatic_helper.py:20`; the header is `PRAGMATIC MODE ACTIVE` and two newlines, `src/superclaude/hooks/scripts/pragmatic-subagent.js:15`).

| File | Used by |
|---|---|
| `src/superclaude/output-styles/pragmatic.md` | The main session, through the `outputStyle` setting (`docs/developer-guide/technical-architecture.md:65`). About 36,000 characters at the tag (`wc -m`) |
| `src/superclaude/output-styles/pragmatic-helper.md` | Subagents, through the SubagentStart hook. 9,486 characters at the tag, so 114 characters of room under the cap (`wc -m`) |

The hook `pragmatic-subagent.js` reads `~/.claude/output-styles/pragmatic-helper.md`, removes the frontmatter, prefixes the header and prints the JSON; if the file is missing it prints an error on stderr and exits 1 (`pragmatic-subagent.js:7-22`). It is registered as a SubagentStart hook with a 5-second timeout (`src/superclaude/hooks/hooks.json:159,169-177`) and is one of the script names `install_hooks.py` deposits in `~/.claude/hooks/` (`src/superclaude/cli/install_hooks.py:31,66-68`). It needs `node`.

## How the helper is built

`pragmatic_helper.py` builds the helper from the blocks of `pragmatic.md` that sit between `<!-- helper:begin -->` and `<!-- helper:end -->` markers (`pragmatic_helper.py:21-22`). `pragmatic.md` holds 15 such blocks at the tag (`grep -c`). The builder:

1. Drops the frontmatter of `pragmatic.md` (`pragmatic_helper.py:35,40`).
2. Collects each marked block and joins the blocks with a blank line (lines 41-63).
3. Prefixes a fixed frontmatter whose description tells the reader not to edit the file (lines 29-34,64).
4. Raises `ValueError` for a nested begin marker, an end marker before a begin, a begin with no end, no markers at all, or a result over 9,600 characters (lines 47,51-53,59,61,65-68).

Two modes (lines 72-102):

```text
uv run python src/superclaude/cli/pragmatic_helper.py --write   # write the helper file
uv run python src/superclaude/cli/pragmatic_helper.py --check   # exit 1 when the file is not what --write would produce
```

`--check` also exits 1 when the file is missing or a marker error occurs, and prints the `--write` command (lines 91-102).

## The gates

| Gate | Behaviour | Evidence |
|---|---|---|
| `make sync-dev` | Copies the primitives to `.claude/`, then runs `--check`; on a stale helper it prints "src/superclaude/output-styles/pragmatic-helper.md is out of date. Run: ..." and exits 1. It does not regenerate the file | `Makefile:108-110,159-162` |
| `make verify-sync` | Runs `--check` in its "Output styles" section and counts a stale helper as drift; then compares each style file with its `.claude/output-styles/` copy | `Makefile:317-334` |
| Tests | The cap constant is 9,600; the checked-in helper fits the cap and equals the generator output; one changed character in a marked paragraph is caught; padding past the cap is caught; bad markers are rejected | `tests/cli/test_pragmatic_helper.py:71-127` |
| Hook test | The hook sends the helper inline, not the full style; a missing helper gives no stdout, a stderr message and exit 1 | `tests/hooks/test_pragmatic_subagent.py:72-93` |

After the check passes, `make sync-dev` copies `src/superclaude/output-styles/*.md` to `.claude/output-styles/` (`Makefile:163-166`).

## When you edit `pragmatic.md`

1. Edit the full style. If the change is inside a marked block, or adds or moves a marker, the helper changes too.
2. Run `uv run python src/superclaude/cli/pragmatic_helper.py --write`. If it reports the helper is over 9,600 characters, shorten the marked text or move text out of the markers; do not raise the cap, which comes from the host limit.
3. Run `make sync-dev` and `make verify-sync`, then `uv run pytest tests/cli/test_pragmatic_helper.py tests/hooks/test_pragmatic_subagent.py`.
4. Never edit `pragmatic-helper.md` by hand; the next `--write` replaces it and `--check` fails until it matches.

Other tests read `pragmatic.md` as text (for example `tests/skills/test_review_severity_rule.py` pins the review rule S1 to S5 and its 3-cycle cap); see [Test Suite Layout and CI](test-suite-and-ci.md).
