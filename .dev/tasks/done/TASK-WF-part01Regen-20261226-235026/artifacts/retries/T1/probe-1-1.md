0ae6c387d6f31a7083b789bd45d879b1c1ad2371

## family read-back-errors
defect form: an error raised while a part is read back or written is not turned into a PackError that names the member, and the temporary part stays
command: grep -n -E "except \(|except [A-Za-z]" src/superclaude/cli/dev_archive/core.py
before:
  286:                except (KeyError, zipfile.BadZipFile, OSError, EOFError) as error:
  297:    except zipfile.BadZipFile as error:
  478:            except PackError:
  492:            except PackError:
  576:    except (PackError, OSError) as error:
  586:    except OSError as error:
coupled sites: the except clause in _pack_part that deletes the temporary part
after:
  287:                except (
  304:    except zipfile.BadZipFile as error:
  487:            except PackError:
  501:            except PackError:
  585:    except Exception as error:  # whatever failed, the half-written part goes
  595:    except OSError as error:
  618:        except OSError as error:

## family skip-modified
defect form: a tracked file whose mode alone differs from the index is not treated as differing
command: grep -n -E "diff-files|hash-object|st_mode" src/superclaude/cli/dev_archive/core.py
before:
  291:                    and _executable(info) == bool(original.stat().st_mode & 0o100)
  309:            info.external_attr = (source.stat().st_mode & 0xFFFF) << 16
  419:    ``diff-files`` also lists files whose times alone changed, so each one is hashed.
  423:        for n in git(root, "diff-files", "--name-only", "-z", "--", path).split("\0")
  430:        if git(root, "hash-object", "--", name).strip() != staged:
coupled sites: verify_members compares the executable bit at read-back
after:
  298:                    and _executable(info) == bool(original.stat().st_mode & 0o100)
  316:            info.external_attr = (source.stat().st_mode & 0xFFFF) << 16
  426:    ``diff-files`` also lists files whose times alone changed, so each one is hashed.
  430:        for n in git(root, "diff-files", "--name-only", "-z", "--", path).split("\0")
  437:        if git(root, "hash-object", "--", name).strip() != staged:
  439:        if mode != ("100755" if (root / name).stat().st_mode & 0o100 else "100644"):

## family written-list
defect form: an index file changed by the run is missing from result.written
command: grep -n -F "result.written" src/superclaude/cli/dev_archive/core.py
before:
  582:    result.written.append(f"{ARCHIVE_DIR}/{final.name}")
  590:        _add(result.written, f"{ARCHIVE_DIR}/{index.name}")
  613:        _add(result.written, f"{ARCHIVE_DIR}/{item.part}")
  619:                _add(result.written, f"{ARCHIVE_DIR}/{index.name}")
coupled sites: _pack_part adds its index files; _finish adds them only on removal
after:
  591:    result.written.append(f"{ARCHIVE_DIR}/{final.name}")
  599:        _add(result.written, f"{ARCHIVE_DIR}/{index.name}")
  622:            _add(result.written, f"{ARCHIVE_DIR}/{index.name}")
  627:        _add(result.written, f"{ARCHIVE_DIR}/{item.part}")
  633:                _add(result.written, f"{ARCHIVE_DIR}/{index.name}")

## family finish-errors
defect form: a failed index write on the rerun path is a raw OSError that names no row
command: grep -n -E "append_rows\(|find_rows\(" src/superclaude/cli/dev_archive/core.py
before:
  355:def append_rows(root: Path, week: str, rows: list[str]) -> list[Path]:
  369:def find_rows(root: Path, rows: list[str]) -> None:
  585:        used = append_rows(root, week, rows)
  588:    find_rows(root, rows)
  607:        append_rows(root, item.week or "", [row])
  608:        find_rows(root, [row])
coupled sites: _pack_part wraps append_rows in PackError
after:
  362:def append_rows(root: Path, week: str, rows: list[str]) -> list[Path]:
  376:def find_rows(root: Path, rows: list[str]) -> None:
  594:        used = append_rows(root, week, rows)
  597:    find_rows(root, rows)
  617:            used = append_rows(root, item.week or "", [row])
  620:        find_rows(root, [row])

## family keep-scan
defect form: the string scan trusts the output of a search whose colour setting and exit code are not controlled
command: grep -n -E "check=False|check: bool" src/superclaude/cli/dev_archive/core.py
before:
  122:def git(root: Path, *args: str, check: bool = True) -> str:
  124:        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
  186:        root, "grep", "-n", "-I", "-F", "-e", ".dev/", "--", *KEEP_SOURCES, check=False
coupled sites: none; collected_strings is the only search call
after:
  125:        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False

## family keep-file
defect form: KeepList.file is unused, untested and wrong for a file directly under .dev
command: grep -n -E "def file|\.file\(|pattern_may_be_longer" src/superclaude/cli/dev_archive/core.py tests/dev_archive/test_core.py
before:
  src/superclaude/cli/dev_archive/core.py:203:def _parts_match(pattern: str, path: str, *, pattern_may_be_longer: bool) -> bool:
  src/superclaude/cli/dev_archive/core.py:205:    if len(want) > len(have) and not pattern_may_be_longer:
  src/superclaude/cli/dev_archive/core.py:222:            if _parts_match(pattern, path, pattern_may_be_longer=True):
  src/superclaude/cli/dev_archive/core.py:226:    def file(self, path: str) -> str | None:
  src/superclaude/cli/dev_archive/core.py:232:            if _parts_match(pattern, path, pattern_may_be_longer=False):
coupled sites: _parts_match has a flag only that method uses
after:
