"""Answering packet and proof check of the finding follow-ups experiment (issue 1674, part 3).

build_packet writes the question file the answering model gets for one package.
No model is started here.
"""

import pathlib
import re
import subprocess

import issues
import notes
import schema

ANSWERS = ("fixed", "refuted", "put off", "needs a decision")
REPLY = schema.ANSWER_FIELDS[2:14]  # the reply fields a row copies: answer ... issue_quote
PROMPT = pathlib.Path(__file__).resolve().parent / "prompts" / "answer.md"
WINDOW = 12
MAX_COMMITS, PER_COMMIT, PER_FINDING = 10, 80, 400
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"  # what a commit without a parent is compared with


def data_block(label, text):
    """Text from notes, issues, commits or code between two marker lines; every data line starts with "| "."""
    return "\n".join([f"BEGIN DATA {label}", *(f"| {line}" for line in text.splitlines() or [""]), f"END DATA {label}"])


def _file(repo, commit, path):
    """The text of the file at the commit; None when it is not a file there or cannot be read as UTF-8 text."""
    if not path or not commit or path not in notes._tree(repo, commit):
        return None
    try:  # git fails here for an entry that is a link to another repository, which the tree also lists
        return notes._git(repo, "cat-file", "blob", f"{commit}:{path}")
    except (UnicodeDecodeError, subprocess.CalledProcessError):
        return None


def _rows(text):
    """The lines of a file as git numbers them: split at the newline character only."""
    return text.removesuffix("\n").split("\n")


def _span(lines):
    """(first, last) of a finding's cited lines, N or N-M; None when it cites none."""
    if not lines:
        return None
    first, _, last = lines.partition("-")
    return int(first), int(last or first)


def cited_path(repo, finding):
    """The resolved path; for a file deleted after landing, its path at the landing commit; or ""."""
    landing = finding["landing_commit"]
    if finding["path"] or not landing:
        return finding["path"]
    return notes.resolve_path(repo, landing, finding["package"], finding["path_raw"], landing)[0]


def code_window(repo, pool, path, lines):
    """The cited lines at the pool commit with 12 lines on each side, each with its line number."""
    text = _file(repo, pool, path)
    if text is None:
        return f"(not {'readable as UTF-8 text' if path in notes._tree(repo, pool) else 'present'} at the pool commit)"
    rows = _rows(text)
    first, last = _span(lines) or (1 + WINDOW, 25 - WINDOW)  # no cited lines: the first 25 lines
    return "\n".join(
        f"{number}: {rows[number - 1]}" for number in range(max(1, first - WINDOW), min(last + WINDOW, len(rows)) + 1)
    )


def landing_text(repo, landing, path, lines):
    """The cited lines of the file at the landing commit, or "" when they are not there."""
    text, span = _file(repo, landing, path), _span(lines)
    return "\n".join(_rows(text)[span[0] - 1:span[1]]) if text is not None and span else ""


def candidates(repo, landing, pool, path):
    """Up to 10 commits after landing (not reachable from it) that touch the path, newest first: (hash, subject)."""
    if not path or not landing:
        return []
    log = notes._git(repo, "log", f"--max-count={MAX_COMMITS}", "--format=%H%x09%s", f"{landing}..{pool}", "--", path)
    return [tuple(line.split("\t", 1)) for line in log.split("\n") if line]


def changed_lines(repo, commit, path):
    """The lines the commit added or removed in the path against its first parent: (sign, new line number or 0, text).

    None when the changed lines are not UTF-8 text.
    """
    parents = notes._git(repo, "rev-list", "--parents", "-n", "1", commit).split()[1:]
    try:
        diff = notes._git(
            repo, "diff", "--unified=0", "--inter-hunk-context=0", "--no-renames", "--no-ext-diff", "--no-textconv",
            "--no-color", parents[0] if parents else EMPTY_TREE, commit, "--", path,
        )
    except UnicodeDecodeError:
        return None
    found, new = [], None
    for line in diff.split("\n"):
        if line.startswith("diff --git "):  # a second section for the path (a file that became a link): headers again
            new = None
        elif line.startswith("@@"):
            new = int(re.match(r"@@ -\S+ \+(\d+)", line)[1])
        elif new is not None and line[:1] == "+":
            found.append(("+", new, line[1:]))
            new += 1
        elif new is not None and line[:1] == "-":
            found.append(("-", 0, line[1:]))
    return found


def shown_commits(repo, pool, finding):
    """The commits a packet shows for a finding: the landing commit, then the candidates."""
    landing = finding["landing_commit"]
    if not landing:
        return []
    subject = notes._git(repo, "show", "-s", "--format=%s", landing).rstrip("\n")
    return [(landing, subject), *candidates(repo, landing, pool, cited_path(repo, finding))]


def _quoted(quote, text):
    """The quote rule of part 2 against any text: word for word, 20 characters or one full line."""
    return issues.quote_ok(quote, {"title": "", "body": text})


def _still(landed, now):
    """Is a cited line of 20 or more characters (or, without one, any cited line) still a line of the file?"""
    cited = [line.strip() for line in landed.split("\n") if line.strip()]
    return bool(set([line for line in cited if len("".join(line.split())) >= 20] or cited)
                & {line.strip() for line in _rows(now)})


def check_fixed(repo, pool, finding, item):
    """("passed", kind) or ("failed:<reason>", "") for one reply item that answers `fixed`; its values are text."""
    path, landing = cited_path(repo, finding), finding["landing_commit"]
    kind, commit, quote = item.get("fix_kind", ""), item.get("commit", ""), item.get("quote", "")
    if not path:
        return "failed:unresolved path", ""
    if not item.get("how", "").strip():
        return "failed:no sentence", ""
    if kind not in ("after-landing", "before-landing", "code-removed"):
        return "failed:no kind", ""
    # the named commit goes to git only after it was found among the commits of the packet
    known = [landing] if kind == "before-landing" else [each for each, _ in candidates(repo, landing, pool, path)]
    if not commit or commit not in known:
        return "failed:not the landing commit" if kind == "before-landing" else "failed:commit not shown", ""
    span, now = _span(finding["lines"]) or (0, -1), _file(repo, pool, path)
    wanted = {"after-landing": "+-", "before-landing": "+", "code-removed": "-"}[kind]
    changed = "\n".join(
        text for sign, number, text in changed_lines(repo, commit, path) or []
        if sign in wanted and not (kind == "before-landing" and span[0] <= number <= span[1])
    )
    if not _quoted(quote, changed):
        return "failed:quote", ""
    if kind == "before-landing" and not _quoted(quote, now or ""):
        return "failed:gone at the pool commit", ""
    if kind == "code-removed":
        landed = landing_text(repo, landing, path, finding["lines"])
        if not _quoted(quote, landed):
            return "failed:not the cited code", ""
        # a file that is there but is not UTF-8 text cannot be shown to be free of the cited code
        if path in notes._tree(repo, pool) and (now is None or quote.strip() in now or _still(landed, now)):
            return "failed:still present", ""
    return "passed", kind


def _in_pool_file(repo, pool, item):
    """Does the quote pass against the file `quote_path` at the pool commit? An empty, `/...` or `..` path never does."""
    path = item.get("quote_path", "")
    return not path.startswith("/") and ".." not in path and _quoted(item.get("quote", ""), _file(repo, pool, path) or "")


def check_reply(repo, pool, findings, reply, issue_rows, stage):
    """One answer row per finding, in the order of `findings`; `reply` is the parsed reply or None.

    The rows hold the reply text unmasked: mask and scan them before they are written outside local/.
    """
    answers = reply.get("answers") if isinstance(reply, dict) else None
    items = [
        {key: "" if value is None else str(value) for key, value in each.items()}
        for each in (answers if isinstance(answers, list) else []) if isinstance(each, dict)
    ]
    packages = {finding["id"]: finding["package"] for finding in findings}
    by_number = {str(issue["number"]): issue for issue in issue_rows}
    rows = []
    for finding in findings:
        mine = [item for item in items if item.get("finding_id") == finding["id"]]
        item = mine[0] if len(mine) == 1 else {}
        row = schema.make_row("answer", finding_id=finding["id"], stage=stage, **{key: item.get(key, "") for key in REPLY})
        row["serious_model"] = "yes" if any(each.get("serious", "").lower() == "true" for each in mine) else ""
        word, reason, kind, proof = row["answer"], row["reason"], "", ""
        own = _quoted(row["quote"], finding["text"])
        if word not in ANSWERS:
            word, reason = "unanswered", "unknown answer" if item else "answered twice" if mine else "no reply"
        elif word == "fixed":
            proof, kind = check_fixed(repo, pool, finding, item)
        elif word == "refuted":
            passed = _in_pool_file(repo, pool, item) or reason.startswith("no-problem") and own
            proof = "passed" if passed else "failed:quote"
            if not reason.startswith(("not-true", "no-problem")):
                proof = "failed:no reason word"
        elif word == "put off":
            passed = _in_pool_file(repo, pool, item) or reason.startswith("missing") and own
            proof = "passed" if passed else "failed:quote"
        failed = proof.startswith("failed:")
        row["issue_number"] = row["issue_number"].removeprefix("#")
        issue = by_number.get(row["issue_number"])
        if not (word == "put off" and not failed and issue and issues.quote_ok(row["issue_quote"], issue)):
            row["issue_number"] = row["issue_quote"] = ""
        if row["same_as"] == finding["id"] or packages.get(row["same_as"]) != finding["package"]:
            row["same_as"] = ""
        row.update(
            answer=word, fix_kind=kind, proof=proof, final_answer="needs a decision" if failed else word,
            reason="proof failed" if failed else reason or ("no reason given" if word == "needs a decision" else ""),
        )
        rows.append(row)
    return rows


def build_packet(repo, pool, package, findings, issue_rows, export):
    """The packet text of one package: the prompt, then one section per finding in the order given."""
    parts = [PROMPT.read_text(encoding="utf-8").replace("{export}", str(export)), f"\n# Package {package}\n"]
    for finding in findings:
        path, lines = cited_path(repo, finding), finding["lines"]
        parts += [f"\n## Finding {finding['id']}", data_block(f"finding {finding['id']}", finding["text"])]
        if path:
            window = code_window(repo, pool, path, lines)
            if window[:1].isdigit():  # real lines start with their number; the "(not ...)" notes stay our own bare line
                window = data_block(f"code {finding['id']}", window)
            parts += [
                f"Cited path: {path}" + (f", lines {lines}" if lines else ""),
                "Code at the pool commit:", window,
                data_block(f"landing text {finding['id']}", landing_text(repo, finding["landing_commit"], path, lines)),
            ]
        else:
            parts.append("Cited path: unresolved")
        budget = PER_FINDING
        for commit, subject in shown_commits(repo, pool, finding):
            changed = changed_lines(repo, commit, path) if path else []
            parts += [f"Commit {commit}", data_block(f"subject {commit} for {finding['id']}", subject)]
            if changed is None:
                parts.append("(the changed lines of this commit are not UTF-8 text)")
            show = (changed or [])[:min(PER_COMMIT, budget)]
            budget -= len(show)
            if show:
                shown = "\n".join(f"{sign}{text}" for sign, _, text in show)
                parts.append(data_block(f"changes {commit} for {finding['id']}", shown))
            if changed and len(changed) > len(show):
                parts.append(f"(cut: {len(changed) - len(show)} more changed lines)")
        parts.append("Issues that may already record this:")
        for entry in issues.shortlist(finding, issue_rows):
            parts.append(f"Issue #{entry['number']} ({entry['state']})")
            parts.append(data_block(f"issue {entry['number']} for {finding['id']}", f"{entry['title']}\n{entry['body']}"))
    return "\n".join(parts) + "\n"
