6b009f5c46c923e424d53956369357647b1b2132

## family final-files-redaction
defect form: saved files are cleaned with a credential list that leaves out the header values of the parent environment and the settings file
command: grep -n -E known_secrets|ANTHROPIC_CUSTOM_HEADERS .dev/eval-workspaces/exp-subtract-first/sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py
before:
.dev/eval-workspaces/exp-subtract-first/sides.py:146:def known_secrets(env: dict) -> list[str]:
.dev/eval-workspaces/exp-subtract-first/sides.py:150:    for line in env.get("ANTHROPIC_CUSTOM_HEADERS", "").splitlines():
.dev/eval-workspaces/exp-subtract-first/sides.py:367:            spec, secrets = call["spec"], known_secrets(call["env"])
.dev/eval-workspaces/exp-subtract-first/sides.py:625:    before, after, secrets = files(base), files(start), known_secrets({})
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:232:    assert "made-up-settings-signin-02" in sides.known_secrets(env)
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:241:def test_known_secrets_hold_the_header_value_and_its_part_after_the_colon(parent):
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:242:    got = sides.known_secrets({"ANTHROPIC_CUSTOM_HEADERS": "x-key: made-up-header-1234\nx-b: short", "ANTHROPIC_API_KEY": "k"})
coupled sites: known_secrets() and its three readers in sides.py (call_models, execute, the tests of known_secrets)
after:
.dev/eval-workspaces/exp-subtract-first/sides.py:146:def known_secrets(env: dict) -> list[str]:
.dev/eval-workspaces/exp-subtract-first/sides.py:152:        for line in str(source.get("ANTHROPIC_CUSTOM_HEADERS", "")).splitlines():
.dev/eval-workspaces/exp-subtract-first/sides.py:369:            spec, secrets = call["spec"], known_secrets(call["env"])
.dev/eval-workspaces/exp-subtract-first/sides.py:628:    before, after, secrets = files(base), files(start), known_secrets({})
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:233:    assert "made-up-settings-signin-02" in sides.known_secrets(env)
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:242:def test_known_secrets_hold_the_header_value_and_its_part_after_the_colon(parent):
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:243:    got = sides.known_secrets({"ANTHROPIC_CUSTOM_HEADERS": "x-key: made-up-header-1234\nx-b: short", "ANTHROPIC_API_KEY": "k"})
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:801:    parent(ANTHROPIC_CUSTOM_HEADERS=f"x-short: abc\nx-made-up: {HEADER}")  # a header value of the parent environment

## family work-folder-name
defect form: the folder of a run in the work folder is named without the xsf- prefix
command: grep -n -E work /|xsf-|c0d[ef0-9]+/ .dev/eval-workspaces/exp-subtract-first/sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py
before:
.dev/eval-workspaces/exp-subtract-first/sides.py:649:           "home": work / code, "saved": folder / "private/runs" / code, "calls": [], "rulings": [],
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:153:    assert (made[1] / "private/runs/c0de/rulings.txt").read_text().count("\n") == 3
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:154:    assert models.calls[0][0]["tools"] == "Read,Grep,Glob" and models.calls[0][0]["cwd"] == made[2] / "c0de/failed"
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:213:    assert (made[1] / "private/runs/c0de/advice-3-a.md").read_text() == a
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:265:    assert models.calls[-1][0]["tools"] == "default" and models.calls[-1][0]["cwd"] == work / "c0de/start"
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:270:    assert not (work / "c0de").exists() and work.is_dir()
coupled sites: run_side in sides.py and every test path under the work folder
after:
.dev/eval-workspaces/exp-subtract-first/sides.py:652:           "home": work / f"xsf-{code}", "saved": folder / "private/runs" / code, "calls": [], "rulings": [],
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:689:    assert (made[1] / "private/runs/c0de/rulings.txt").read_text().count("\n") == 3
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:690:    assert models.calls[0][0]["tools"] == "Read,Grep,Glob" and models.calls[0][0]["cwd"] == made[2] / "xsf-c0de/failed"
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:749:    assert (made[1] / "private/runs/c0de/advice-3-a.md").read_text() == a
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:807:    assert models.calls[-1][0]["tools"] == "default" and models.calls[-1][0]["cwd"] == work / "xsf-c0de/start"
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:812:    assert not (work / "xsf-c0de").exists() and work.is_dir() and not list(work.iterdir())
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:825:        assert spec["cwd"].parent == made[2] / "xsf-c0de"

## family export-test-coverage
defect form: the test of remote and alternates looks only at the export the executor stands in
command: grep -n -E alternates|"remote" .dev/eval-workspaces/exp-subtract-first/sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py
before:
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:82:                   "remote": sh(cwd, "remote"), "alternates": (cwd / ".git/objects/info/alternates").exists()}
.dev/eval-workspaces/exp-subtract-first/tests/test_steps.py:264:    assert Models.seen == {"failed": False, "review": REVIEW2, "remote": "", "alternates": False}
coupled sites: the stand-in call_models of the step tests and the test of the executor's export
after:
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:634:            self.exports.append((cwd.name, sh(cwd, "rev-parse", "--show-toplevel") == str(cwd.resolve()), sh(cwd, "remote"),
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:635:                                 (cwd / ".git/objects/info/alternates").exists()))

## family citation-recognition
defect form: a file name without an extension is not read as a citation, so a citation that does not hold passes
command: grep -n -E CITE|Makefile .dev/eval-workspaces/exp-subtract-first/sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py .dev/eval-workspaces/exp-subtract-first/tests/test_steps.py
before:
.dev/eval-workspaces/exp-subtract-first/sides.py:405:CITE = re.compile(r"(?<![\w./-])((?:[\w.-]+/)*[\w.-]+\.[A-Za-z]\w*):(\d+)(?:-(\d+))?")
.dev/eval-workspaces/exp-subtract-first/sides.py:526:                 int(found.group(2)), int(found.group(3) or found.group(2))) for found in CITE.finditer(text)]
coupled sites: CITE and the two functions cited() and holds() inside checked() in sides.py; the adviser answer tests
after:
.dev/eval-workspaces/exp-subtract-first/sides.py:408:CITE = re.compile(r"(?<![\w./-])((?:[\w.-]+/)*[\w.-]*[A-Za-z][\w.-]*):(\d+)(?:-(\d+))?")
.dev/eval-workspaces/exp-subtract-first/sides.py:529:                 int(found.group(2)), int(found.group(3) or found.group(2))) for found in CITE.finditer(text)]
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:759:    "outcome: ready\nC1 x Makefile:99\nC2 y\ndiffers-by: d\n1. s",  # a name without an extension is a citation too
