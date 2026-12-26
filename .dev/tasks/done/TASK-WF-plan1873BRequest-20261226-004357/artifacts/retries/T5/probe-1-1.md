e934c7a0a655b09f6b3965ce35645570738b0ef6
family: uncaught-recursion-error
defect form: an error that the list reader passes on is not among the errors the command turns into one error line and exit code 2, so a traceback is printed
command: grep -n -F -e 'except ' -- .dev/eval-workspaces/exp-find-then-disprove/check_cases.py
before (the same search over the file of the reviewed tree r1-1):
23:    except (formats.FormatError, UnicodeDecodeError, OSError) as error:
coupled sites: the one except line of .dev/eval-workspaces/exp-find-then-disprove/check_cases.py; the exit-2 table of .dev/eval-workspaces/exp-find-then-disprove/tests/test_check_cases_command.py gets one row for a list line nested too deeply
family: test-passes-without-code
defect form: a test that passes while the script does not exist, because Python's own message for a missing script has the same exit code and shape
command: grep -n -F -e returncode -- .dev/eval-workspaces/exp-find-then-disprove/tests/test_check_cases_command.py
before (the same search over the file of the reviewed tree r1-1):
20:    assert (result.returncode, result.stdout, result.stderr) == (0, f"{len(records)} cases passed\n", "")
26:    assert result.returncode == 1
32:    assert command("--full", tmp_path / "cases").returncode == 0
39:    assert result.returncode == 1
79:    assert (result.returncode, result.stdout) == (2, "")
89:    assert result.returncode == 1
coupled sites: the five other tests of the file failed in the saved failing run (t5-red.txt), so they depend on the script; only the exit-2 table test changes: it now asserts words that only the script prints, which also replaces its no-traceback assertion (one line that holds those words is no traceback)
after (family uncaught-recursion-error):
23:    except (formats.FormatError, UnicodeDecodeError, OSError, RecursionError) as error:
after (family test-passes-without-code):
20:    assert (result.returncode, result.stdout, result.stderr) == (0, f"{len(records)} cases passed\n", "")
26:    assert result.returncode == 1
32:    assert command("--full", tmp_path / "cases").returncode == 0
39:    assert result.returncode == 1
85:    assert (result.returncode, result.stdout) == (2, "")
97:    assert result.returncode == 1
