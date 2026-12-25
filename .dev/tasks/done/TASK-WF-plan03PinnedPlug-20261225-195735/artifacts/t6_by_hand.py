"""By-hand run of Task 6: one settings step against a temporary home (argv[1])."""

import json
import sys
from pathlib import Path

from superclaude.cli.install_user_setup import apply_settings_defaults

home = Path(sys.argv[1])
assert home.resolve() != Path("/home/coder").resolve(), "refusing the real home"
assert Path.home().resolve() == home.resolve(), "HOME is not the temporary folder"
settings = home / ".claude" / "settings.json"
print("enabledPlugins before:", json.loads(settings.read_text())["enabledPlugins"])
ok, message = apply_settings_defaults(home)
print("step ok:", ok)
print("step message:", message)
after = json.loads(settings.read_text())["enabledPlugins"]
print("enabledPlugins after:")
for key in sorted(after):
    print(f"  {key}: {json.dumps(after[key])}")
