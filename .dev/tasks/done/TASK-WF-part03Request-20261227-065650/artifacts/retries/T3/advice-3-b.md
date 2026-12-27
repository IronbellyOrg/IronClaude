model: claude-sonnet-5-6 family: claude rung: top launch: sonnet family-fallback: no GPT adviser path; the owner ruled sonnet for retry advisers
outcome: ready

| AC | why missed or "held" | change |
|---|---|---|
| T3.AC1 | held (review-2.md:2) | Keep the word list as it was (attempt-2.md:242-280). Match it against the cleaned word copy in step 4. |
| T3.AC2 | held (review-2.md:3) | Keep the rule that lets a word start after a prefix or at a capital letter (attempt-2.md:41-42, 74-78). The cleaned copy also covers `access_control` and `access **control**`. |
| T3.AC3 | held (review-2.md:4) | Keep the three separate signals (attempt-2.md:92-98). The word list and the existing destructive-word scan both read the same cleaned copy. |
| T3.AC4 | held (review-2.md:5) | Remove only the path at the start of the first `at=` value on the first line (attempt-2.md:67-71). Remove paths before cleaning the text. |
| T3.AC5 | held (review-2.md:6) | Keep the path patterns (attempt-2.md:38-40). |
| T3.AC6 | The patterns named which formatting marks to skip, and underscore was not on the list. The end-of-value check also rejected a following underscore (attempt-2.md:31-32, review-2.md:10). The reply reader does treat underscore as a bold mark (.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:16). The second-safety-tag pattern uses the same list (attempt-2.md:37). | Stop naming marks. Delete every character the patterns do not read, then match plain patterns (step 3). |
| T3.AC7 | held (review-2.md:8) | Keep the single line that starts with the finding's id (attempt-2.md:96-97). |
| T3.AC8 | Marked met (review-2.md:9), but test cases added during the repair had no saved failing run, which blocked the task (review-2.md:11, attempt-2.md:222-233). | Write every case before any code. Any case added later gets its own saved failing run first. |

differs-by: match on a cleaned copy of the text that keeps only the characters the patterns read, so no pattern holds a list of formatting marks that could be incomplete.

steps:

1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`, write `tests/test_protect.py` first. Include the earlier cases (attempt-2.md:131-233) and these new ones.
   - Build the mark cases in a loop. For each of `*`, `**`, `_`, `__`, a backtick, `"`, `'`, `~~`, a curly quote and `[`, wrap the mark around each of these: `harm=n` as a whole, the `n` alone, the name `harm` alone, one answer inside `chk=y,n,n,n`, and the name in a second `safety=y`. Each must give `tag`.
   - `access **control**` and `access_control` must give `wordlist`.
   - `__chmod__` must give `scan`.
   - `chk=None` must still give no signal.

2. Run that file while `ftd/protect.py` does not exist. Save this attempt's failing run to `./artifacts/t3-red.md` in the task folder, replacing any run left from the earlier attempt. Then write `wordlist.txt` and `ftd/protect.py`.

3. Find answers and safety tags this way. `_CHK` is the reply reader's existing four-answer pattern.

   ```python
   _NOISE = re.compile(r"[^A-Za-z0-9=:,]+")  # keep only what the patterns read
   _ONE = re.compile(r"(?:(?:amiss|false|harm|constraint) ?[=:]|chk ?=) ?(?:yes|no|y|n)(?![A-Za-z0-9])", re.I)
   _CHK_KEY = re.compile(r"chk[=:]", re.I)
   _SAFETY = re.compile(r"safety ?=", re.I)

   def readable_answer(text):
       if _ONE.search(_NOISE.sub(" ", text)):  # spaces kept, so "None" is not read as "n"
           return True
       tight = _NOISE.sub("", text)            # four answers, however they are separated
       return any(_CHK.match(tight, key.end()) for key in _CHK_KEY.finditer(tight))
   ```

   For the second safety tag, count `_SAFETY.findall(_NOISE.sub(" ", raw)) > 1` by length. Keep the step that first cuts out the finding's own four answers (attempt-2.md:57-64). If it cannot cut them, the finding is protected, which is the safe direction.

4. Match words this way.
   - Define one helper: `_view = lambda s: re.sub(r"[^A-Za-z0-9./]+", " ", s).strip()`. It keeps `../` and capital letters.
   - The scanned text is `_view(_PATH_LINE.sub(" ", _without_leading_path(raw)))`.
   - Pass each list word through `_view` too.
   - Give `scan_text` the finding's id, a space and that same text. This also stops underscores from hiding `chmod`, `wipe` or `force`, which are not in the word list.

5. Run the tests for the whole experiment folder with `uv run pytest`, then `uv run ruff check` on it. Save the passing run to `./artifacts/t3-green.md`. If anything then needs a new or changed case, run it against the current code first and save that failure as `./artifacts/t3-red-2.md` before fixing.

6. Limits to tell the implementer. I ran no code, so the patterns above are untested. The cleaned copy protects a few more findings than before (for example `harm = n/a`), which the plan allows. HTML tags such as `<b>n</b>` are still not seen through. A first word after `at=` that ends in a period or holds a slash is still treated as a path (attempt-2.md:38); I did not change that.
