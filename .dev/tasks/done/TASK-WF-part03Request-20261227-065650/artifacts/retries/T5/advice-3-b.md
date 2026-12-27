model: claude-sonnet-5-6 family: claude rung: top launch: sonnet family-fallback: no GPT adviser path; the owner ruled sonnet for retry advisers
outcome: ready

| AC | why missed or "held" | change |
|---|---|---|
| T5.AC1 | held (review-2.md:2) | Keep the cases at attempt-2.md:170-177. Rebuild the check from attempt-2.md:49-55. |
| T5.AC2 | held (review-2.md:3) | Keep the cases at attempt-2.md:183-188. |
| T5.AC3 | held in code, but the test does not prove it. The digit `2` is in no sent line, and `y` is only in an unchanged line (attempt-2.md:142-143, attempt-2.md:186-187). | Make the added line `two == keep or 2`, and test the single quotes `2` and `t`. |
| T5.AC4 | held (review-2.md:5) | none |
| T5.AC5 | held (review-2.md:6) | The new reader must still give the last quoted field everything up to the line's last quote mark. |
| T5.AC6 | Missed: one pattern with three optional fields lets the trigger text absorb any key form or separator it does not list (attempt-2.md:101-104, review-2.md:12). | Split at the keys, require every piece to have its exact form, and refuse the rest (step 3). |
| T5.AC7 | held (review-2.md:8) | Rebuild from attempt-2.md:68-80. |
| T5.AC8 | held in code, but the test does not prove it. Its disproved finding is graded `note`, not `blocking`, because its own place is not an added line (attempt-2.md:244, `.dev/eval-workspaces/exp-find-then-disprove/ftd/grade.py:50-53`). | Give that finding `covers="the count is saved"`, and assert it grades `blocking` before asserting `cannot-verify`. |
| T5.AC9 | held (review-2.md:10) | Rebuild from attempt-2.md:83-86. |
| T5.AC10 | held (review-2.md:11) | Save new failing and passing runs for this attempt. |

differs-by: the reader does not try to recognise every bad separator or key spelling. Each piece between keys must be exactly its value. A `kept` line missing any of its three keys is also refused if a value holds a quote mark, because a swallowed later field always leaves the earlier field's closing quote inside that value.

steps:

1. Write `tests/test_disprove.py` first, starting from attempt-2.md:130-272, with the changes for T5.AC3 and T5.AC8. Add these cases, each written after `F1.1 kept `.
   - Must be refused:
     - `trigger="a",path=a.py:2,wrong="w"`
     - `trigger="a"; path: a.py:2; wrong: "w"`
     - `trigger="a" file=a.py:2 result="w"`
     - `trigger="a" path="a.py:2" wrong="w"`
     - `trigger="a" wrong="w" path="a.py:2"`
     - `trigger="a", path=a.py:2, wrong="w"`
   - Must give `kept`:
     - `**trigger**="a" **path**=a.py:2 **wrong**="w"`
     - `__trigger__="a" __path__=__a.py:2__ __wrong__="w"`
   - Must keep the path unchanged: `path=__init__.py:2` reads as `__init__.py:2`.

2. Run the tests, see them fail, and save the run to `artifacts/t5-red.md` in the task folder.

3. In `ftd/reply.py`, keep `_RULING` as at attempt-2.md:97 and replace the per-ruling patterns with one splitter.

```python
_RULED = {"kept": ("trigger", "path", "wrong"), "disproved": ("quote",), "unproven": ()}
_AROUND = " \t\r*_`"  # white space and marks that may stand around a key or a quoted value
_PATH_VALUE = re.compile(r'[*`]*(_*)([^\s"=,;]*?)\1[*`]*')  # \1: underscore bold, never the one in __init__.py


def _ruled_fields(rest, names):
    """{key: value or None} of the text after a ruling word, or None when any of it is not accounted for."""
    keys = []
    for key in re.finditer(rf"(?<=\s){_RUN}({'|'.join(names) or '(?!)'}){_RUN}=", rest):
        keys.append(key)
        if key[1] == names[-1]:  # the last field runs to the end of the line
            break
    order = [names.index(key[1]) for key in keys]
    if rest[: keys[0].start() if keys else None].strip(_AROUND) or order != sorted(set(order)):
        return None
    fields = dict.fromkeys(names)
    for key, end in zip(keys, [key.start() for key in keys[1:]] + [len(rest)]):
        value = rest[key.end() : end].strip()
        if key[1] == "path":
            bare = _PATH_VALUE.fullmatch(value)
            if not bare:
                return None
            fields["path"] = bare[2]
        else:
            value = value.strip(_AROUND)
            if len(value) < 2 or not value[0] == value[-1] == '"':
                return None
            fields[key[1]] = value[1:-1]
    # a field that swallowed a later one still holds its own closing quote
    if None in fields.values() and any('"' in (value or "") for value in fields.values()):
        return None
    return fields
```

4. Write `parse_disprove` as at attempt-2.md:110-123, with `fields = _ruled_fields(ruling[3], _RULED[ruling[2]]) if ruling else None`. Test `if fields is None`, not `if not fields`: an `unproven` line gives an empty dictionary. Each ruling record then holds only the keys of its own form, which is all the check reads.

5. Rebuild `ftd/disprove.py` from attempt-2.md:17-86. In the `kept` check, use `reply.place(ruling["path"])`, because the reader now removes the marks.

6. Run `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider` and save the passing run to `artifacts/t5-green.md`. Run ruff on the same folder.

I have not run this code; I only traced it by hand. It asks again for some replies that were otherwise honest, such as a trigger containing ` path=` after a space, or an incomplete `kept` whose text holds a quote mark.
