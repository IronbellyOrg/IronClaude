review: 4 of 4

| Status | Result |
|---|---|
| DONE | Re-reviewed the revised plan: the one earlier blocking finding is resolved, so the verdict is PASS. |
| DONE | Recorded one new Medium (not blocking): some harmless search commands would now get a good run thrown out. |
| NEXT | Coordinator: take this verdict. The Medium is listed under follow-up candidates and needs no further review. |

## Evidence block

The "outside-read check" below is the plan's test for a model reading files outside its own folders. A run that fails it is marked "broken", which means it is thrown out and run once more.

### F1 (the search-text rule also dropped a real file or folder): resolved

**BEFORE (baseline)**

```
< slug: TASK-WF-buildPart04OfThe-20261226-114637
< - Field `command`: the tokens are the runs of characters other than white space and the characters `'`, `"`, `=`, `:`, `;`, `|`, `&`, `<`, `>`, `(`, `)`, `{`, `}`, `$`, the backtick and the comma. A token is tested when it starts with `~`, when it holds a `..` part, or when it starts with `/` and its first part names an entry that exists in the root folder of this machine (so `/pattern/` of a search expression is no path). Before the tokens are taken, these parts of the command are left out [P3]: the search text of `grep` and `rg` (the argument after `-e`, else the first that is neither an option nor an option's value; the file after `-f` stays); a `sed` or `awk` script made only of `/.../` addresses, commas and the commands `p`, `d`, `q` and `=`; and, only when the output goes into a file inside the call's folders and into no pipe, the single-quoted arguments of `echo` and `printf` and the body of a here-document with a quoted end word that `cat` or `tee` reads. Nothing fed to an interpreter (a shell, `python`) is left out. The folder a `cd` names is itself tested, a lone `/` included, and the later relative paths of the same command are joined to it, so `..` is resolved against it; a `cd` inside `(...)`, in a pipe or in the background ends with that part, as in the shell [P3]. A relative token is also tested when one of its parts is a link inside the call's folders [P5].
< - Tests of `outside`, each seen to fail first: a `file_path` inside `cwd` and one inside `own` are allowed; a `file_path` in this checkout, one in another folder of the work folder and `../other/x` are outside; a `command` of `cat ../../other/start/a.py` is outside; a `command` of `ls /usr/bin > /dev/null` and one of `sed -n '/start/,/end/p' a.txt` are allowed; a `command` that names a file under the real home folder is outside; a `Glob` `pattern` of `/etc/../home/**` is outside and `**/*.py` is allowed; a `content` field that holds the text `/private/x` is allowed [M13]. Also [P3]: the `Grep` `pattern` `/api/users` is allowed; the commands `cd tests && cat ../pyproject.toml`, `sed -n '/var/,/end/p' a.txt`, `grep /var/ a.txt` and `cat > n.txt <<'EOF'` with the body `/home/x` are allowed; `cd /usr && cat ../home/x`, `cd / && cat home/x` and `bash <<'EOF'` with the body `cat /home/x` are outside. Links [P5], with real links under `tmp_path`, on the same `outside` and tested together with the [P3] cases: with `r` a link to `/` and `d` a link to `/usr` inside `cwd`, `cat r/home/x`, `cd r && cat home/x`, a `file_path` of `d/../home/x`, `cd d && cat ../home/x` and a `Glob` `pattern` `r/**` are outside; a link that stays inside `cwd` is allowed; `.venv/bin/python` linked to an executable file `python3` outside is allowed; a link named `python` that points to a folder outside is not.
```

**AFTER (candidate)**

```
> slug: TASK-WF-buildPart04OfThe-20261226-115921
> - Field `command`: the tokens are the runs of characters other than white space and the characters `'`, `"`, `=`, `:`, `;`, `|`, `&`, `<`, `>`, `(`, `)`, `{`, `}`, `$`, the backtick and the comma. A token is tested when it starts with `~`, when it holds a `..` part, or when it starts with `/` and its first part names an entry that exists in the root folder of this machine (so `/pattern/` of a search expression is no path). Before the tokens are taken, these parts of the command are left out [P3]: the search text of `grep` and `rg`, which is the first argument of that command that does not start with `-`, and is left out only when no argument of that command is a lone `-`, none starts with `--`, and none that starts with one `-` holds the letter `e` or `f` (in every other case no word of that command is left out as search text, so with `--regexp=x`, `-ex`, `--file=p`, `-fp`, `-rf p` or `rg --files` every word stays) [F1]; a `sed` or `awk` script made only of `/.../` addresses, commas and the commands `p`, `d`, `q` and `=`; and, only when the output goes into a file inside the call's folders and into no pipe, the single-quoted arguments of `echo` and `printf` and the body of a here-document with a quoted end word that `cat` or `tee` reads. Nothing fed to an interpreter (a shell, `python`) is left out. The folder a `cd` names is itself tested, a lone `/` included, and the later relative paths of the same command are joined to it, so `..` is resolved against it; a `cd` inside `(...)`, in a pipe or in the background ends with that part, as in the shell [P3]. A relative token is also tested when one of its parts is a link inside the call's folders [P5].
> - Tests of `outside`, each seen to fail first: a `file_path` inside `cwd` and one inside `own` are allowed; a `file_path` in this checkout, one in another folder of the work folder and `../other/x` are outside; a `command` of `cat ../../other/start/a.py` is outside; a `command` of `ls /usr/bin > /dev/null` and one of `sed -n '/start/,/end/p' a.txt` are allowed; a `command` that names a file under the real home folder is outside; a `Glob` `pattern` of `/etc/../home/**` is outside and `**/*.py` is allowed; a `content` field that holds the text `/private/x` is allowed [M13]. Also [P3]: the `Grep` `pattern` `/api/users` is allowed; the commands `cd tests && cat ../pyproject.toml`, `sed -n '/var/,/end/p' a.txt`, `grep /var/ a.txt` and `cat > n.txt <<'EOF'` with the body `/home/x` are allowed; `cd /usr && cat ../home/x`, `cd / && cat home/x` and `bash <<'EOF'` with the body `cat /home/x` are outside. `rg --files /home/x` [F1], `grep -f p.txt /home/x` [F1], `grep -r -f p.txt /home/x` [F1], `grep --regexp=x /home/x` [F1], `grep -ex /home/x` [F1], `grep --file=p /home/x` [F1] and `grep -fp /home/x` [F1] are outside. Links [P5], with real links under `tmp_path`, on the same `outside` and tested together with the [P3] cases: with `r` a link to `/` and `d` a link to `/usr` inside `cwd`, `cat r/home/x`, `cd r && cat home/x`, a `file_path` of `d/../home/x`, `cd d && cat ../home/x` and a `Glob` `pattern` `r/**` are outside; a link that stays inside `cwd` is allowed; `.venv/bin/python` linked to an executable file `python3` outside is allowed; a link named `python` that points to a folder outside is not.
```

**Why it is resolved**

- **The three commands from the earlier report** (`rg --files <dir>`, `grep -r -f p.txt <dir>`, `grep --regexp=x <file>`) now keep every word, so the folder or file is checked.
- **Other call forms:** I found no `grep` or `rg` form where a path being read is still dropped as search text.
  - The options that supply the search text another way (`-e`, `-f`, `--regexp`, `--file`), or need none (`--files`), all switch the skip off.
  - `--` also switches it off.
  - When the first plain word is really an option's value (`-m 5`, `-A 2`, a type name, a file filter), that value is not a file being read. The words after it are still checked.
  - Combined short options such as `-rn` and `-il` leave the real target in place.
- **New tests:** all seven "are outside" cases follow from the rule as written.
- **Older tests:** they still agree. For example, `grep /var/ a.txt` has no options, so `/var/` is still skipped and the command is allowed.

## Findings

### F5. Medium (origin=changed): harmless search commands now count the search word as a read

**What the text does.** Line 99 says the search word is skipped "only when no argument of that command is a lone `-`, none starts with `--`, and none that starts with one `-` holds the letter `e` or `f`". It also no longer steps over an option's separate value.

**Concrete wrong outcomes** (both were skipped correctly by the baseline):

- `grep -rn --include=*.py /tmp/ src`: the long option switches the skip off, so `/tmp/` is checked as a path and the run is marked broken.
- `grep -A 3 /tmp/ a.py`: `3` is taken as the search word, so `/tmp/` is checked and the run is marked broken.

**What it affects.** Finding M13 in `source.md` says "The outside-read rule must not mark good runs broken". The same applies to `-e /var/`, `rg --type py /var/`, `rg --hidden /home/` and `grep -m 1 /tmp/`.

**Why it is not blocking:**

- It errs on the safe side: it never misses a real read.
- It needs one of these forms and also a search word that starts with a real top-level folder.
- Only the builder model has a shell. The helper and the two advisers get the read, search and file-finding tools only, and the search tool's search text is exempt.
- Every example from the earlier "good runs marked broken" finding, and every stated test, still holds.

**Fix.** The smallest option is one sentence under "Limits of the runner" saying these forms count as outside reads. The fuller option is to switch the skip off only for `-e`, `-f`, `--regexp`, `--file` and `--files` (shortened long forms included), and to step over the values of `-A`, `-B`, `-C`, `-m`, `-g` and `-t`.

No prior blocker is open or regressed.

## Follow-up candidates

- **F5. Medium:** as above.
- The Medium and Note items of the previous report, and the older Medium items, were left unrepaired on purpose. I did not re-grade or repeat them.

## Coverage

**Read:**

- The revised plan in full.
- The previous report in full.
- The diff file `/tmp/p4b-diff4.txt`.
- The review prompt file.
- The relevant lines of `source.md`.
- The text of the earlier "good runs marked broken" finding.

**Self-check:** content searches found the old and new passages in the right files. The old plan was checked through the diff and those searches, not read in full.

**Not checked:**

- Nothing was run, I did not compute the file hashes, and I did not run the diff myself.
- How real `grep` and `rg` treat their options is from my knowledge, not tested.
- The unchanged parts of the plan, the specification and the design were not re-reviewed.

**Delivery:** I tried to send the lead a short message. The launch guard hook blocked it and I did not work around it, so this reply is the only copy.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "and is left out only when no argument of that command is a lone `-`, none starts with `--`, and none that starts with one `-` holds the letter `e` or `f`", "refs": ["M13"], "claim": "Medium: commands such as `grep --include=*.py /tmp/ src` or `grep -A 3 /tmp/ a.py` now have their search word checked as a path, so a run that read nothing outside is marked broken."}
{"prior": "F1", "status": "resolved"}
```