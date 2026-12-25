"""Work areas of the consolidated report: which statement of which audit goes to which area.

Imported by build.py. One statement sits in exactly one area: an explicit entry in BY_NUMBER wins, then the
first matching path rule in area_of(), then the area "root-build".
"""

# key: (order, short name, title of the work area)
AREAS = [
    ("eval", "eval-harness", "Evaluation harness (`superclaude eval`)"),
    ("reflect", "reflect-cli", "Reflect command line (`superclaude reflect`) and its replay scripts"),
    ("swarm", "swarm", "Swarm command line, the bare-review lens and the swarm scripts"),
    ("installer", "installer-gateway", "Installer, doctor, gateway install and default user settings"),
    ("audit", "cli-audit-package", "Code package `src/superclaude/cli/audit` and its tests: keep or retire, then fix"),
    ("pipeline", "cli-pipeline-package", "Code package `src/superclaude/cli/pipeline` and its tests: keep or retire, then fix"),
    ("review", "review-engine", "Review engine (`src/superclaude/cli/review`, without Decide)"),
    ("decide", "decide-module", "Decide module (`src/superclaude/cli/review/decide`) and the decide skill"),
    ("issueflow", "issue-flow-packages", "Issue pipeline, issue watcher, estimate and coordinator packages"),
    ("clismall", "small-cli-packages", "Small command line packages: asks, observe, engine, evidence, recommend, sweep"),
    ("helpers", "shared-helpers", "The same small helper written many times (safe file writer, timestamps, hashes, git runners)"),
    ("prsubmit", "pr-submit", "Pull request submit package and its skill scripts"),
    ("hooks", "hooks", "Hook scripts and the hook settings file"),
    ("pysmall", "small-python-packages", "Small Python packages: pm_agent, execution, contracts, tools and the package root"),
    ("skissue", "skill-issue", "Skill `sc-issue-protocol` (scripts and text)"),
    ("skiter", "skills-iteration", "Skills for iteration planning and ClickUp"),
    ("sksession", "skills-session", "Skills `ccsession-tag` and `sc-crash-recovery`"),
    ("skreview", "skills-review-family", "Skills reflect, adversarial, auggie-review and troubleshoot"),
    ("skplan", "skills-planning-family", "Skills brainstorm, validate-tests, workflow, implement, task, pm, recommend, confidence-check, cli-eval"),
    ("skrelease", "skills-release-family", "Skills cleanup-audit, release, release-testing, release-split, post-release, git, closeout"),
    ("agentscmds", "agents-commands", "Agent files and command files"),
    ("corerules", "core-rules-modes-mcp", "Core files, rules, modes, MCP documents and output styles"),
    ("templates", "templates-examples", "Templates and examples"),
    ("plugin", "plugin-copy", "The plugin copy `plugins/superclaude` and its build: retire or regenerate"),
    ("rootcopies", "root-copies", "The old top-level `agents/`, `commands/` and `skills/` folders"),
    ("rootbuild", "root-build-ci", "Files at the top of the repository, build setup and CI workflows"),
    ("scripts", "scripts-folder", "The `scripts/` folder"),
    ("docstesting", "docs-release-records", "Release test records under `docs/testing`"),
    ("docs", "docs", "Documents outside `docs/testing`"),
    ("tests", "tests", "Tests: unused test data, shared helpers, misplaced and weak tests"),
    # existing open issues that already cover a fault: findings are added there as one comment, no new issue
    ("x1037", "existing-1037", "Existing issue 1037: stop-rule review script and the checkout-only template path"),
    ("x562", "existing-562", "Existing issue 562: the eval coverage gate rejects unrelated suites"),
    ("x313", "existing-313", "Existing issue 313: tests must not depend on files under `.dev/`"),
]
KEYS = [a[0] for a in AREAS]

S = "src/superclaude/"
SKILL_AREA = {
    "sc-issue-protocol": "skissue",
    "sc-iteration-plan-protocol": "skiter", "sc-iteration-clickup-protocol": "skiter",
    "ccsession-tag": "sksession", "sc-crash-recovery": "sksession",
    "sc-reflect-protocol": "skreview", "sc-adversarial-protocol": "skreview", "sc-auggie-review-protocol": "skreview",
    "sc-troubleshoot-protocol": "skreview",
    "sc-cleanup-audit-protocol": "skrelease", "sc-release-protocol": "skrelease", "sc-release-testing-protocol": "skrelease",
    "sc-release-split-protocol": "skrelease", "sc-post-release-protocol": "skrelease", "sc-git-protocol": "skrelease",
    "sc-closeout-protocol": "skrelease", "sc-release-prep-protocol": "skrelease",
    "sc-pr-submit-protocol": "prsubmit", "sc-swarm-wizard-protocol": "swarm", "sc-bare-review": "swarm",
    "sc-spec-panel-stoprule-protocol": "x1037", "sc-decide-protocol": "decide",
}
CLI_AREA = {
    "eval": "eval", "reflect": "reflect", "swarm": "swarm", "audit": "audit", "pipeline": "pipeline",
    "issue_pipeline": "issueflow", "issue_watch": "issueflow", "estimate": "issueflow", "coord_watch": "issueflow",
    "coord_standing": "issueflow", "asks": "clismall", "observe": "clismall", "engine": "clismall",
    "evidence": "clismall", "recommend": "clismall", "sweep": "clismall",
}
TEST_AREA = {
    "audit": "audit", "audit-trail": "audit", "pipeline": "pipeline", "swarm": "swarm", "review": "review",
    "issue_watch": "issueflow", "issue_pipeline": "issueflow", "estimate": "issueflow", "coord_watch": "issueflow",
    "sweep": "clismall", "asks": "clismall", "observe": "clismall", "recommend": "clismall", "engine": "clismall",
    "evidence": "clismall", "pr_submit": "prsubmit", "hooks": "hooks", "run_ledger": "hooks", "troubleshoot": "skreview",
}


def area_of(p):
    p = p.split(":")[0]
    if p.startswith(("plugins/", ".claude-plugin")) or p in ("scripts/build_superclaude_plugin.py", "VERSION"):
        return "plugin"
    if p.startswith(("agents/", "commands/", "skills/")):
        return "rootcopies"
    if p.startswith(S + "cli/"):
        parts = p.split("/")
        if len(parts) == 4:  # a file directly in cli/
            return "pipeline" if parts[3] == "vocabulary.py" else "installer"
        if parts[3] == "review":
            return "decide" if len(parts) > 5 and parts[4] == "decide" else "review"
        return CLI_AREA.get(parts[3], "installer")
    if p.startswith(S + "skills/"):
        return SKILL_AREA.get(p.split("/")[3], "skplan")
    if p.startswith(S + "pr_submit/"):
        return "prsubmit"
    if p.startswith((S + "hooks/", S + "scripts/")):
        return "hooks"
    if p.startswith((S + "agents/", S + "commands/")):
        return "agentscmds"
    if p.startswith((S + "core/", S + "rules/", S + "modes/", S + "mcp/", S + "output-styles/")):
        return "corerules"
    if p.startswith((S + "templates/", S + "examples/")):
        return "templates"
    if p.startswith(S):
        return "pysmall"
    if p.startswith("tests/"):
        parts = p.split("/")
        if p.startswith("tests/cli/eval/"):
            return "eval"
        if p.startswith("tests/cli/reflect/") or p.startswith("tests/review/test_reflect_"):
            return "reflect"
        if p.startswith("tests/review/decide/"):
            return "decide"
        if parts[-1] in ("test_cli_install.py", "test_cli_doctor.py", "test_install_ccsession.py") or parts[-1].startswith("test_install"):
            return "installer"
        return TEST_AREA.get(parts[1], "tests")
    if p.startswith("repro/"):
        return "pipeline"
    if p.startswith("docs/testing/"):
        return "docstesting"
    if p.startswith("docs/eval/"):
        return "eval"
    if p.startswith("docs/"):
        return "docs"
    if p.startswith("scripts/"):
        b = p.split("/")[1]
        if b.startswith("reflect_"):
            return "reflect"
        if b in ("run_swarm_real_e2e.sh", "swarm_env_readiness.sh", "precommit_verify_bare_review_sync.sh"):
            return "swarm"
        return "scripts"
    return "rootbuild"


# Statements of the three-pass audit's file-to-file comparison (Pass 3) that are not findings: they say that
# nothing was found, or point at findings listed elsewhere. They are listed once in areas/00-not-findings.md.
NOT_FINDINGS = {1156, 1157, 1159, 1160, 1246, 1255, 1256, 1330, 1331, 1342, 1343, 1344, 1345, 1354, 1355, 1405, 1406,
                1451, 1452, 1453, 1454, 1512, 1513, 1530, 1531, 1589, 1590}

# Explicit area and primary file for statements whose text names several files or no path. number: (area, file)
BY_NUMBER = {
    1135: ("rootbuild", "pyproject.toml"), 1137: ("rootbuild", "CLAUDE.md"), 1150: ("hooks", S + "scripts/session-init.sh"),
    1154: ("reflect", "scripts/reflect_cluster_pairs.py"), 1158: ("scripts", "scripts/"), 1161: ("plugin", "scripts/build_superclaude_plugin.py"),
    1238: ("corerules", S + "rules/core/anti_sycophancy.md"), 1239: ("installer", S + "cli/install_agents.py"),
    1240: ("installer", S + "cli/install_commands.py"), 1241: ("rootcopies", S + "cli/install_skill.py"),
    1242: ("installer", S + "cli/install_hooks.py"), 1243: ("installer", S + "cli/install_hooks.py"),
    1244: ("corerules", S + "modes/"), 1245: ("rootcopies", "agents/sc-business-panel-experts.md"),
    1247: ("pipeline", S + "cli/pipeline/__init__.py"), 1248: ("helpers", S + "cli/swarm/atomic.py"),
    1249: ("helpers", S + "cli/swarm/recipes/_primitives.py"), 1250: ("helpers", S + "cli/review/"),
    1251: ("helpers", S + "cli/review/"), 1252: ("helpers", S + "cli/review/decide/invoke/shadow.py"),
    1253: ("review", S + "cli/review/__init__.py"), 1254: ("eval", S + "cli/eval/claude_process.py"),
    1257: ("eval", S + "cli/eval/artifact_layout.py"), 1258: ("agentscmds", S + "agents/reuse-auditor.md"),
    1259: ("eval", S + "cli/eval/suites/frontier_vs_cheap_combo.yaml"),
    1324: ("templates", S + "examples/release-spec-template.md"), 1325: ("templates", S + "templates/workflow/00_mdtm_template_simple_task.md"),
    1326: ("templates", S + "templates/workflow/01_mdtm_template_generic_task.md"),
    1327: ("skrelease", S + "skills/sc-cleanup-audit-protocol/templates/finding-profile.md"),
    1328: ("templates", S + "templates/modularization-template-review/"), 1329: ("templates", S + "examples/"),
    1332: ("templates", S + "templates/modularization-template-review/INDEX.md"), 1333: ("templates", S + "templates/modularization-template-review/INDEX.md"),
    1334: ("templates", S + "templates/modularization-template-review/INDEX.md"),
    1335: ("templates", S + "templates/modularization-template-review/qa-research-depth_report_template.md"),
    1336: ("templates", S + "templates/workflow/01_mdtm_template_generic_task.md"),
    1337: ("templates", S + "templates/workflow/00_mdtm_template_simple_task.md"),
    1338: ("skreview", S + "skills/sc-reflect-protocol/refs/remediation-handoff.md"),
    1339: ("agentscmds", S + "commands/spec-panel-stoprule.md"), 1340: ("decide", S + "skills/sc-decide-protocol/panels/golden-resolution.json"),
    1341: ("skrelease", S + "skills/sc-cleanup-audit-protocol/templates/finding-profile.md"),
    1346: ("agentscmds", S + "agents/deep-research.md"), 1347: ("corerules", S + "rules/core/anti_sycophancy.md"),
    1348: ("agentscmds", S + "agents/rf-qa.md"), 1349: ("agentscmds", S + "agents/rf-qa-qualitative.md"),
    1350: ("agentscmds", S + "commands/agent.md"), 1351: ("agentscmds", S + "commands/spec-panel-stoprule.md"),
    1352: ("agentscmds", S + "agents/pm-agent.md"), 1353: ("decide", S + "skills/sc-decide-protocol/SKILL.md"),
    1356: ("agentscmds", S + "agents/rf-qa.md"), 1357: ("agentscmds", S + "agents/rf-qa-qualitative.md"),
    1358: ("agentscmds", S + "commands/spec-panel.md"), 1359: ("agentscmds", S + "commands/spec-panel-stoprule.md"),
    1377: ("plugin", "plugins/superclaude/"), 1378: ("plugin", "plugins/superclaude/"),
    1379: ("plugin", "plugins/superclaude/hooks/hooks.json"), 1380: ("plugin", "plugins/superclaude/commands/brainstorm.md"),
    1381: ("plugin", "Makefile"), 1382: ("plugin", "pyproject.toml"), 1383: ("installer", S + "cli/install_commands.py"),
    1384: ("plugin", "plugins/superclaude/hooks/scripts/auggie-flag-clear.sh"), 1385: ("plugin", "docs/testing/release/plugin-drift.md"),
    1386: ("x1037", "plugins/superclaude/commands/spec-panel.md"), 1394: ("x1037", "plugins/superclaude/commands/spec-panel.md"),
    1395: ("x1037", "plugins/superclaude/commands/spec-panel-stoprule.md"),
    1387: ("plugin", "scripts/build_superclaude_plugin.py"), 1388: ("plugin", "scripts/build_superclaude_plugin.py"),
    1389: ("plugin", "scripts/build_superclaude_plugin.py"),
    1402: ("hooks", S + "hooks/scripts/require-orca-worktree-agent.sh"), 1403: ("hooks", S + "hooks/auggie-projects.txt.example"),
    1404: ("installer", S + "cli/install_hooks.py"),
    1449: ("rootcopies", "agents/"), 1450: ("rootcopies", "skills/confidence-check/confidence.ts"),
    1508: ("docstesting", "docs/testing/master-51f0c9a1/"), 1509: ("docstesting", "docs/testing/release/"),
    1510: ("docstesting", "docs/testing/"), 1511: ("docstesting", "docs/testing/v5.0.0/user/D12-reflect.md"),
    1528: ("docs", "docs/user-guide/mcp-installation.md"), 1532: ("rootbuild", "KNOWLEDGE.md"),
    1580: ("pipeline", "tests/pipeline/test_release_gate_validation.py"), 1581: ("pipeline", "tests/pipeline/"),
    1582: ("tests", "tests/asks/conftest.py"), 1583: ("tests", "tests/observe/conftest.py"), 1584: ("tests", "tests/vcs/conftest.py"),
    1585: ("tests", "tests/"), 1586: ("tests", "tests/commands/"), 1587: ("tests", "tests/conftest.py"),
    1588: ("installer", "tests/unit/test_cli_install.py"), 1591: ("tests", "tests/ci_support/lanes.yaml"),
    1592: ("pipeline", "tests/pipeline/test_release_gate_validation.py"),
    # tests of one-time research code under .dev: already the subject of issue 313
    1570: ("x313", None), 1571: ("x313", None), 1572: ("x313", None), 1573: ("x313", None), 1574: ("x313", None), 1575: ("x313", None),
    # the eval coverage gate (code review high H2): already the subject of issue 562
    # the checkout-only template path in the spec-panel commands (code review 880): already in issue 1037
    380: ("x562", None),
    880: ("x1037", None),
    # the nine numbered findings of the three-pass audit's comparison of the command line packages (Group 11)
    1593: ("issueflow", S + "cli/estimate/collect.py"), 1594: ("issueflow", S + "cli/issue_watch/launch.py"),
    1595: ("issueflow", S + "cli/coord_standing/owned.py"), 1596: ("helpers", S + "cli/swarm/atomic.py"),
    1597: ("helpers", S + "cli/swarm/atomic.py"), 1598: ("issueflow", S + "cli/estimate/collect.py"),
    1599: ("issueflow", S + "cli/issue_watch/launch.py"), 1600: ("helpers", S + "cli/issue_watch/launch.py"),
    1601: ("helpers", S + "cli/engine/clock.py"),
}
