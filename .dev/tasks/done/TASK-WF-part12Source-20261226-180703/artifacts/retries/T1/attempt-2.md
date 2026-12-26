argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1766 diff --no-renames --patch-with-stat fee0b4f3f155ab2823ac8fcf32e3583dae5374aa e26c52167925c6a3ade1466c5af1ec6d25116aee -- ':(literal)src/superclaude/cli/install_mcp.py' ':(literal)tests/cli/test_mcp_honest_results.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=273 of=273 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/attempt-2-20261226T182723Z-f9cc1e5c.log sha256=f9cc1e5cf308025f61db2acff74e7c063fc53d5032aa3ae5f7275fb05c3e6015 bytes=10636 lines=273 redactions=0
@@ raw 1-273 sha256=f9cc1e5cf308025f61db2acff74e7c063fc53d5032aa3ae5f7275fb05c3e6015
 src/superclaude/cli/install_mcp.py   |  93 ++++++++++++++++++++++-
 tests/cli/test_mcp_honest_results.py | 143 +++++++++++++++++++++++++++++++++++
 2 files changed, 235 insertions(+), 1 deletion(-)

diff --git a/src/superclaude/cli/install_mcp.py b/src/superclaude/cli/install_mcp.py
index 3ad0c86422..fcf5fb7183 100644
--- a/src/superclaude/cli/install_mcp.py
+++ b/src/superclaude/cli/install_mcp.py
@@ -17,6 +17,7 @@ import sys
 import time
 from pathlib import Path
 from typing import Dict, List, Optional, Tuple
+from urllib.parse import urlsplit
 
 import click
 
@@ -694,6 +695,94 @@ def _http_signature(url: str, headers: Dict[str, str]) -> str:
     return " ".join([url, *pairs])
 
 
+_SHOWN_PROGRAM = re.compile(r"[A-Za-z0-9_.-]{1,20}")
+_SHOWN_VERSION = re.compile(r"[0-9][A-Za-z0-9.+-]{0,19}")
+_SHOWN_REFERENCE = re.compile(r"(?:[A-Za-z0-9_-]*=)?\$\{[A-Za-z0-9_]+\}")
+_SHOWN_HEADER_REFERENCE = re.compile(r"(?:Bearer )?\$\{[A-Za-z0-9_]+\}")
+_HIDDEN = "***"
+
+
+def _package_and_version(word: str) -> Tuple[str, Optional[str]]:
+    """Split ``name@version`` at the last ``@`` that is not the first character."""
+    at = word.rfind("@")
+    return (word[:at], word[at + 1 :]) if at > 0 else (word, None)
+
+
+def _older_registration_text(
+    server_info: Dict, registered_output: str, expected_command: str
+) -> str:
+    """Text of an older registration that is safe to print in the re-register line.
+
+    A person may have typed a key into the older entry (an argument, a header value, a
+    part of the address). So a part of it is shown only when the installer recognises it;
+    every other part is printed as ``***``, whatever it looks like:
+
+    - the program, when it is the installer's own program or a short plain name (letters,
+      digits, ``_``, ``.``, ``-``; at most 20 characters);
+    - a word the installer's own registration also holds;
+    - a package of the installer's own registration, alone or with a version that is
+      ``latest`` or starts with a digit and is at most 20 plain characters;
+    - a ``${NAME}`` reference, alone or after ``name=``;
+    - for an http server: the address when it is the installer's own, otherwise only its
+      scheme, host and port; every header name; a header value that is the installer's
+      own or a ``${NAME}`` reference, alone or after ``Bearer ``.
+
+    A package under another name is therefore shown as ``***``. Known limit: a key of at
+    most 20 characters typed in place of the program name, or in place of the version of
+    a package the installer knows, is still shown.
+    """
+    if server_info["transport"] == "http":
+        url = _parse_mcp_get_url(registered_output)
+        if not url:
+            return "<unparseable registration>"
+        if url != server_info["url"]:
+            try:
+                parts = urlsplit(url)
+                port = f":{parts.port}" if parts.port else ""
+                url = (
+                    f"{parts.scheme}://{parts.hostname}{port}"
+                    if parts.scheme and parts.hostname
+                    else _HIDDEN
+                )
+            except ValueError:
+                url = _HIDDEN
+        expected_headers = server_info.get("headers", {})
+        headers = {
+            name: value
+            if value == expected_headers.get(name)
+            or _SHOWN_HEADER_REFERENCE.fullmatch(value)
+            else _HIDDEN
+            for name, value in _parse_mcp_get_headers(registered_output).items()
+        }
+        return _http_signature(url, headers)
+
+    registered = _parse_mcp_get_command(registered_output)
+    if registered is None:
+        return "<unparseable registration>"
+    program, *words = registered.split(" ")
+    expected = expected_command.split(" ")
+    packages = {_package_and_version(word)[0] for word in expected}
+
+    def shown(word: str) -> str:
+        if word in expected or _SHOWN_REFERENCE.fullmatch(word):
+            return word
+        package, version = _package_and_version(word)
+        if package in packages and (
+            version is None
+            or version == "latest"
+            or _SHOWN_VERSION.fullmatch(version)
+        ):
+            return word
+        return _HIDDEN
+
+    first = (
+        program
+        if program == expected[0] or _SHOWN_PROGRAM.fullmatch(program)
+        else _HIDDEN
+    )
+    return " ".join([first, *map(shown, words)])
+
+
 def _parse_mcp_get_scope(output: str) -> Optional[str]:
     """Normalize the ``Scope:`` line of ``claude mcp get`` into ``local`` | ``user`` |
     ``project``, or ``None`` when absent/unrecognized.
@@ -1262,7 +1351,9 @@ def install_mcp_server(
 
             # Drift (version/command change) or an unparseable registration -> re-register.
             registered_scope = _parse_mcp_get_scope(registered_output)
-            old_display = registered_command or "<unparseable registration>"
+            old_display = _older_registration_text(
+                server_info, registered_output, expected_command
+            )
             click.echo(
                 f"   ♻️  Re-registering {server_name}: {old_display} → {expected_command}"
             )
diff --git a/tests/cli/test_mcp_honest_results.py b/tests/cli/test_mcp_honest_results.py
index 51963c7213..550ce4811d 100644
--- a/tests/cli/test_mcp_honest_results.py
+++ b/tests/cli/test_mcp_honest_results.py
@@ -467,3 +467,146 @@ def test_replaced_typed_key_is_reported(
         assert "stored key was replaced" not in output
     else:
         assert "if the older registration held a typed key" in output
+
+
+# --- The re-register line never repeats what a person typed into an older entry (part 12) ---
+
+TYPED_A = "made-up-typed-value-" + "a" * 20
+TYPED_B = "made-up-plain-value-" + "b" * 20
+RUN_MODES = pytest.mark.parametrize("dry_run", [False, True], ids=["real", "dry-run"])
+
+
+def table_package(name):
+    """The package of the installer's own registration, without its version."""
+    word = install_mcp.MCP_SERVERS[name]["command"].split()[-1]
+    at = word.rfind("@")
+    return word[:at] if at > 0 else word
+
+
+def reregister_lines(output):
+    return [line for line in output.splitlines() if "e-regist" in line]
+
+
+@pytest.mark.parametrize("name,var", KEYED)
+@RUN_MODES
+def test_reregister_line_hides_typed_values(
+    keyed, capsys, monkeypatch, name, var, dry_run
+):
+    assert len(TYPED_A) == len(TYPED_B) == 40
+    monkeypatch.setenv(var, MADE_UP)
+    older = f"{table_package(name)}@0.0.1"
+    keyed.get = get_text(
+        name, f"-y {older} -e {var}={TYPED_A} --api-key {TYPED_A} {TYPED_B}"
+    )
+
+    assert install(name, dry_run=dry_run) is True
+
+    output = "".join(capsys.readouterr())
+    assert TYPED_A not in output
+    assert TYPED_B not in output
+    lines = reregister_lines(output)
+    assert len(lines) == (2 if dry_run else 1)
+    for line in lines:
+        assert f"npx -y {older} *** *** *** *** ***" in line
+
+
+@pytest.mark.parametrize("package", ["tavily-mcp@latest", "tavily-mcp"])
+@RUN_MODES
+def test_reregister_line_keeps_the_known_package_readable(
+    keyed, capsys, monkeypatch, package, dry_run
+):
+    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
+    keyed.get = get_text("tavily", f"-y {package} {TYPED_B}")
+
+    assert install("tavily", dry_run=dry_run) is True
+
+    output = "".join(capsys.readouterr())
+    assert TYPED_B not in output
+    for line in reregister_lines(output):
+        assert f"npx -y {package} *** " in line
+    assert reregister_lines(output)
+
+
+@RUN_MODES
+def test_reregister_line_hides_what_the_installer_does_not_recognise(
+    keyed, capsys, monkeypatch, dry_run
+):
+    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
+    # Another package, a long program name and a long "version" are all shown as stars.
+    keyed.get = (
+        f"tavily:\n  Scope: {USER_SCOPE}\n  Type: stdio\n  Command: {TYPED_A}\n"
+        f"  Args: -y some-older-package@0.0.1 tavily-mcp@{TYPED_B}\n"
+    )
+
+    assert install("tavily", dry_run=dry_run) is True
+
+    output = "".join(capsys.readouterr())
+    assert TYPED_A not in output
+    assert TYPED_B not in output
+    assert "some-older-package" not in output
+    for line in reregister_lines(output):
+        assert "tavily: *** -y *** *** " in line or "(*** -y *** *** " in line
+    assert reregister_lines(output)
+
+
+@RUN_MODES
+def test_reregister_line_keeps_a_reference_and_hides_the_value_beside_it(
+    keyed, capsys, monkeypatch, dry_run
+):
+    monkeypatch.setenv("TAVILY_API_KEY", MADE_UP)
+    alone = "${TAVILY_API_KEY}"
+    named = "TAVILY_API_KEY=${TAVILY_API_KEY}"
+    flag = "--api-key=${TAVILY_API_KEY}"
+    keyed.get = get_text(
+        "tavily", f"-y tavily-mcp@0.0.1 {alone} {named} {flag} --api-key={TYPED_A}"
+    )
+
+    assert install("tavily", dry_run=dry_run) is True
+
+    output = "".join(capsys.readouterr())
+    assert TYPED_A not in output
+    for line in reregister_lines(output):
+        assert f"npx -y tavily-mcp@0.0.1 {alone} {named} {flag} *** " in line
+    assert reregister_lines(output)
+
+
+def http_get_text(url, headers):
+    lines = "".join(f"    {name}: {value}\n" for name, value in headers.items())
+    return f"litellm:\n  Scope: {USER_SCOPE}\n  Type: http\n  URL: {url}\n  Headers:\n{lines}"
+
+
+@RUN_MODES
+def test_reregister_line_hides_a_typed_header_value(keyed, capsys, dry_run):
+    info = install_mcp.MCP_SERVERS["litellm"]
+    keyed.get = http_get_text(
+        info["url"], {"x-litellm-api-key": f"Bearer {TYPED_A}", "x-other": TYPED_B}
+    )
+
+    assert install("litellm", dry_run=dry_run) is True
+
+    output = "".join(capsys.readouterr())
+    assert TYPED_A not in output
+    assert TYPED_B not in output
+    for line in reregister_lines(output):
+        assert f"{info['url']} x-litellm-api-key: *** x-other: *** " in line
+    assert reregister_lines(output)
+
+
+@RUN_MODES
+def test_reregister_line_shows_only_the_host_of_another_address(
+    keyed, capsys, dry_run
+):
+    reference = install_mcp.MCP_SERVERS["litellm"]["headers"]["x-litellm-api-key"]
+    keyed.get = http_get_text(
+        f"https://user:{TYPED_A}@other.example:8443/mcp/{TYPED_B}?key={TYPED_B}",
+        {"x-litellm-api-key": reference},
+    )
+
+    assert install("litellm", dry_run=dry_run) is True
+
+    output = "".join(capsys.readouterr())
+    assert TYPED_A not in output
+    assert TYPED_B not in output
+    for line in reregister_lines(output):
+        assert f"https://other.example:8443 x-litellm-api-key: {reference} " in line
+    assert reregister_lines(output)
