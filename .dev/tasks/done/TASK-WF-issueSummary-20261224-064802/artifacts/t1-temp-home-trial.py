"""Try the shipped plugin step against a new temporary home, never the real one."""

import json
import os
import pathlib
import tempfile

from superclaude.cli import install_user_setup as setup

PLUGIN = "skill-creator@claude-plugins-official"
real = pathlib.Path(os.environ["HOME"]).resolve()
home = pathlib.Path(tempfile.mkdtemp(prefix="skill-creator-home-")).resolve()
assert home != real and real not in home.parents, "temporary home required"
redirects = sorted(k for k in os.environ if k.startswith("CLAUDE") and ("DIR" in k or "PLUGIN" in k))
print("temporary home:", home)
print("folder settings in the environment:", redirects or "none")


def landed() -> bool:
    record = home / ".claude" / "plugins" / "installed_plugins.json"
    if not record.exists():
        return False
    return PLUGIN in json.loads(record.read_text()).get("plugins", {})


print("defaults:", setup.apply_settings_defaults(home=home)[1].splitlines()[0][:400])
for attempt in (1, 2):
    print(f"attempt {attempt}:", setup.install_plugins(home=home)[1])
    print(f"attempt {attempt}: {PLUGIN} in installed_plugins.json: {landed()}")
    if landed():
        break
skill = sorted((home / ".claude" / "plugins").rglob("skill-creator/**/SKILL.md"))
print("skill files:", [str(p.relative_to(home)) for p in skill][:3])
