"""
SuperClaude CLI Main Entry Point

Provides command-line interface for SuperClaude operations.
"""

import sys
from pathlib import Path

import click

from superclaude import __version__
from superclaude.cli.dev_submodule import guard


def _run_step(step, *args, **kwargs):
    """Run an install step; an OS error (such as a read-only folder) is a failed
    step with a message, not a traceback. Other errors still propagate."""
    try:
        return step(*args, **kwargs)
    except OSError as exc:
        return False, f"❌ {step.__name__} failed: {exc}"


@click.group()
@click.version_option(version=__version__, prog_name="SuperClaude")
@click.pass_context
def main(ctx: click.Context):
    """
    SuperClaude - AI-enhanced development framework for Claude Code

    A pytest plugin providing PM Agent capabilities and optional skills system.
    """
    ctx.with_resource(guard())


@main.command()
@click.option(
    "--target",
    default="~/.claude/commands/sc",
    help=(
        "Installation directory (default: ~/.claude/commands/sc). "
        "With --list, only the command count reads this folder"
    ),
)
@click.option(
    "--force",
    is_flag=True,
    help="Force reinstall framework files",
)
@click.option(
    "--list",
    "list_only",
    is_flag=True,
    help="List framework components without installing",
)
def install(target: str, force: bool, list_only: bool):
    """
    Install SuperClaude to Claude Code

    Installs the framework to ~/.claude/ and, as a required user-level phase,
    the pinned, checksum-verified codegraph binary registered as a user-scope
    MCP server (a failure there exits 1; --force is not forwarded to it). It then
    retires stale MCP registrations of known shapes and the commands, skills and
    agents this release no longer ships (only copies it can prove it installed).

    Examples:
        superclaude install
        superclaude install --force
        superclaude install --list
        superclaude install --target /custom/path
    """
    from .install_agents import (
        install_agents,
        list_available_agents,
        list_installed_agents,
    )
    from .install_ccsession import wire_ccsession
    from .install_commands import (
        install_commands,
        list_available_commands,
        list_installed_commands,
    )
    from .install_core import (
        install_core_files,
        list_core_files,
        list_installed_core_files,
    )
    from .install_hooks import install_hooks
    from .install_skill import list_available_skills
    from .install_skills import install_all_skills, list_installed_skills
    from .install_templates import (
        install_templates,
        list_available_templates,
        list_installed_templates,
    )
    from .install_user_setup import install_user_setup

    # List only mode
    if list_only:
        # Core files
        core_available = list_core_files()
        core_installed = list_installed_core_files()

        click.echo("📋 Core Framework Files:")
        for name in core_available:
            status = "✅ installed" if name in core_installed else "⬜ not installed"
            click.echo(f"   {name:35} {status}")

        click.echo(
            f"\nCore: {len(core_available)} available, {len(core_installed)} installed"
        )

        # Commands
        available = list_available_commands()
        installed = list_installed_commands(Path(target).expanduser())

        click.echo("\n📋 Slash Commands:")
        for cmd in available:
            status = "✅ installed" if cmd in installed else "⬜ not installed"
            click.echo(f"   /{cmd:20} {status}")

        click.echo(
            f"\nCommands: {len(available)} available, {len(installed)} installed"
        )

        # Agents
        agents_available = list_available_agents()
        agents_installed = list_installed_agents()

        click.echo("\n📋 Agents:")
        for name in agents_available:
            status = "✅ installed" if name in agents_installed else "⬜ not installed"
            click.echo(f"   {name:35} {status}")

        click.echo(
            f"\nAgents: {len(agents_available)} available, {len(agents_installed)} installed"
        )

        # Skills
        skills_available = list_available_skills()
        skills_installed = list_installed_skills()

        click.echo("\n📋 Skills:")
        for name in skills_available:
            status = "✅ installed" if name in skills_installed else "⬜ not installed"
            click.echo(f"   {name:35} {status}")

        click.echo(
            f"\nSkills: {len(skills_available)} available, {len(skills_installed)} installed"
        )

        # Templates
        templates_available = list_available_templates()
        templates_installed = list_installed_templates()

        click.echo("\n📋 Templates:")
        for name in templates_available:
            status = (
                "✅ installed" if name in templates_installed else "⬜ not installed"
            )
            click.echo(f"   {name:45} {status}")

        click.echo(
            f"\nTemplates: {len(templates_available)} available, {len(templates_installed)} installed"
        )

        click.echo()
        try:
            from .install_mcp import codegraph_list_lines

            for line in codegraph_list_lines():
                click.echo(line)
        except Exception as exc:
            click.echo(f"codegraph MCP: unavailable ({type(exc).__name__})")

        click.echo("\nRetired MCP registrations (user scope):")
        try:
            from .install_retired_mcp import list_lines

            for line in list_lines():
                click.echo(line)
        except Exception as exc:
            click.echo(f"   unavailable ({type(exc).__name__})")
        return

    # Step 1: Install core framework files to ~/.claude/
    click.echo("📦 Installing core framework files to ~/.claude/...")
    click.echo()

    core_success, core_message = _run_step(install_core_files, force=force)
    click.echo(core_message)
    click.echo()

    # Step 2: Install slash commands
    target_path = Path(target).expanduser()

    click.echo(f"📦 Installing slash commands to {target_path}...")
    click.echo()

    cmd_success, cmd_message = _run_step(
        install_commands, target_path=target_path, force=force
    )
    click.echo(cmd_message)
    click.echo()

    # Step 3: Install agents
    click.echo("📦 Installing agents to ~/.claude/agents/...")
    click.echo()

    agent_success, agent_message = _run_step(install_agents, force=force)
    click.echo(agent_message)
    click.echo()

    # Step 4: Install skills
    click.echo("📦 Installing skills to ~/.claude/skills/...")
    click.echo()

    skill_success, skill_message = _run_step(install_all_skills, force=force)
    click.echo(skill_message)
    click.echo()

    # Wire the installed ccsession skill before registering its hook.
    cc_success, cc_message = _run_step(wire_ccsession)
    click.echo(cc_message)
    click.echo()

    # Step 5: Install hooks (scripts + additive settings.json merge)
    click.echo("📦 Installing hooks to ~/.claude/hooks/...")
    click.echo()

    hooks_success, hooks_message = _run_step(install_hooks, force=force)
    click.echo(hooks_message)
    click.echo()

    # Step 6: Install document/workflow templates (PRD, TDD, MDTM, etc.)
    # Never writes into ~/.claude/agent-memory/ — that directory is owned
    # by per-agent runtime memory and is explicitly out of scope.
    click.echo("📦 Installing templates to ~/.claude/templates/...")
    click.echo()

    templates_success, templates_message = _run_step(install_templates, force=force)
    click.echo(templates_message)
    click.echo()

    # Step 7: Shared user setup: rules (never auto-loaded), output styles,
    # settings defaults for keys the user has not set, and Orca's skills.
    click.echo("📦 Installing rules, output styles, settings defaults, Orca skills...")
    click.echo()

    setup_success, setup_message = _run_step(install_user_setup, force=force)
    click.echo(setup_message)

    # Step 8: codegraph, a required user-level phase. A failure keeps the framework
    # work above, still runs the retire step below and exits 1. ``--force`` is not
    # forwarded: the phase is idempotent and only repairs what differs.
    click.echo("\n📦 Installing codegraph (required user-level phase)...")
    try:
        from .install_mcp import install_codegraph_mcp

        codegraph_success, codegraph_message = install_codegraph_mcp(scope="user")
    except Exception as exc:
        codegraph_success = False
        codegraph_message = (
            f"codegraph phase failed ({type(exc).__name__}); fix the cause and "
            "rerun superclaude install."
        )
    click.echo(codegraph_message, err=not codegraph_success)

    # Step 9: retire stale MCP registrations of known shapes.
    # Non-fatal by design: nothing here may change the exit code.
    click.echo("\n📦 Retiring stale MCP registrations...")
    try:
        from .install_mcp import codegraph_ready
        from .install_retired_mcp import run_retire_step

        # A failed phase in this run never counts as ready (spec 2.12).
        run_retire_step(codegraph_success and codegraph_ready()[0])
    except Exception as exc:
        click.echo(
            f"   ⚠️  Retire step skipped ({type(exc).__name__}); install is complete."
        )

    # Step 10: retire commands, skills and agents this release no longer ships, but
    # only files whose content proves IronClaude installed them. Non-fatal by design.
    click.echo(
        "\n📦 Retiring commands, skills and agents this release no longer ships..."
    )
    try:
        from .install_retired_files import run_retire_files_step

        run_retire_files_step(target_path)
    except Exception as exc:
        click.echo(
            f"   ⚠️  Retire step skipped ({type(exc).__name__}); install is complete."
        )

    if (
        not core_success
        or not cmd_success
        or not agent_success
        or not skill_success
        or not cc_success
        or not hooks_success
        or not templates_success
        or not setup_success
        or not codegraph_success
    ):
        sys.exit(1)


@main.command()
@click.option(
    "--servers",
    "-s",
    multiple=True,
    help="Specific MCP servers to install (repeatable)",
)
@click.option(
    "--list", "list_only", is_flag=True, help="List available MCP servers (read-only)"
)
@click.option(
    "--scope",
    default="user",
    type=click.Choice(["local", "project", "user"]),
    help="Registration scope",
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Preview choices or selected installs without prompts or changes",
)
def mcp(servers, list_only, scope, dry_run):
    """Install and manage MCP servers for Claude Code.

    No selection opens an action menu on a terminal.

    Examples:
        superclaude mcp --list
        superclaude mcp --servers tavily --servers context7
        superclaude mcp --dry-run
    """
    from .install_mcp import install_mcp_servers, list_available_servers

    if list_only:
        if servers or dry_run or scope != "user":
            raise click.UsageError(
                "--list cannot be combined with selections, --dry-run or another scope"
            )
        list_available_servers()
        return

    success, message = install_mcp_servers(
        selected_servers=list(servers) if servers else None,
        scope=scope,
        dry_run=dry_run,
    )
    click.echo(message)
    if not success:
        sys.exit(1)


@main.command()
@click.option(
    "--target",
    default="~/.claude/commands/sc",
    help="Installation directory (default: ~/.claude/commands/sc)",
)
def update(target: str):
    """
    Update SuperClaude to latest version

    Re-installs core framework files, slash commands, agents, skills, session
    setup, hooks, templates, and user setup to match the current package version,
    and removes the commands, skills and agents this release no longer ships when
    IronClaude can prove it installed them.

    Example:
        superclaude update
        superclaude update --target /custom/path
    """
    from .install_agents import install_agents
    from .install_ccsession import wire_ccsession
    from .install_commands import install_commands
    from .install_core import install_core_files
    from .install_hooks import install_hooks
    from .install_skills import install_all_skills
    from .install_templates import install_templates
    from .install_user_setup import install_user_setup

    click.echo(f"🔄 Updating SuperClaude to version {__version__}...")
    click.echo()

    # Update core framework files
    click.echo("📦 Updating core framework files...")
    core_success, core_message = _run_step(install_core_files, force=True)
    click.echo(core_message)
    click.echo()

    # Update slash commands
    target_path = Path(target).expanduser()
    click.echo("📦 Updating slash commands...")
    cmd_success, cmd_message = _run_step(
        install_commands, target_path=target_path, force=True
    )
    click.echo(cmd_message)
    click.echo()

    # Update agents
    click.echo("📦 Updating agents...")
    agent_success, agent_message = _run_step(install_agents, force=True)
    click.echo(agent_message)
    click.echo()

    # Update skills
    click.echo("📦 Updating skills...")
    skill_success, skill_message = _run_step(install_all_skills, force=True)
    click.echo(skill_message)
    click.echo()

    cc_success, cc_message = _run_step(wire_ccsession)
    click.echo(cc_message)
    click.echo()

    # Update global hooks and their settings registrations.
    click.echo("📦 Updating hooks...")
    hook_success, hook_message = _run_step(install_hooks, force=True)
    click.echo(hook_message)
    click.echo()

    click.echo("📦 Updating templates...")
    templates_success, templates_message = _run_step(install_templates, force=True)
    click.echo(templates_message)
    click.echo()

    click.echo("📦 Updating rules, output styles, settings defaults, Orca skills...")
    setup_success, setup_message = _run_step(install_user_setup, force=True)
    click.echo(setup_message)

    # Retire commands, skills and agents this release no longer ships (proven files
    # only). Non-fatal by design: nothing here may change the exit code.
    click.echo(
        "\n📦 Retiring commands, skills and agents this release no longer ships..."
    )
    try:
        from .install_retired_files import run_retire_files_step

        run_retire_files_step(target_path)
    except Exception as exc:
        click.echo(
            f"   ⚠️  Retire step skipped ({type(exc).__name__}); update is complete."
        )

    # Read-only: update never touches MCP registrations.
    try:
        from .install_retired_mcp import update_notice

        notice = update_notice()
        if notice:
            click.echo(f"\n{notice}")
    except Exception:
        pass

    if not all(
        (
            core_success,
            cmd_success,
            agent_success,
            skill_success,
            cc_success,
            hook_success,
            templates_success,
            setup_success,
        )
    ):
        sys.exit(1)


@main.command()
@click.argument("skill_name")
@click.option(
    "--target",
    default="~/.claude/skills",
    help="Installation directory (default: ~/.claude/skills)",
)
@click.option(
    "--force",
    is_flag=True,
    help="Force reinstall if skill already exists",
)
def install_skill(skill_name: str, target: str, force: bool):
    """
    Install a SuperClaude skill to Claude Code

    SKILL_NAME: Name of the skill to install (e.g., confidence-check)

    Example:
        superclaude install-skill confidence-check
        superclaude install-skill confidence-check --target ~/.claude/skills --force
    """
    from .install_skill import install_skill_command

    target_path = Path(target).expanduser()

    click.echo(f"📦 Installing skill '{skill_name}' to {target_path}...")

    success, message = _run_step(
        install_skill_command,
        skill_name=skill_name,
        target_path=target_path,
        force=force,
    )

    if success:
        click.echo(f"✅ {message}")
    else:
        # _run_step already marks its own message; a failure the installer
        # returns itself does not.
        if not message.startswith("❌"):
            message = f"❌ {message}"
        # Name what the user was doing, not the function that raised.
        message = message.replace(
            "install_skill_command failed", f"Installing skill '{skill_name}' failed"
        )
        click.echo(message, err=True)
        sys.exit(1)


@main.command()
@click.option(
    "--verbose",
    is_flag=True,
    help="Show detailed diagnostic information",
)
def doctor(verbose: bool):
    """
    Check SuperClaude installation health

    Verifies:
        - pytest plugin loaded correctly
        - Installed commands can resolve their required skills
        - Configuration files present
    """
    from .doctor import run_doctor

    click.echo("🔍 SuperClaude Doctor\n")

    results = run_doctor(verbose=verbose)

    # Display results
    for check in results["checks"]:
        status_symbol = "✅" if check["passed"] else "❌"
        click.echo(f"{status_symbol} {check['name']}")

        # Warnings always print; the other details only with --verbose.
        warnings = check.get("warnings", [])
        for warning in warnings:
            click.echo(f"    {warning}")

        if verbose:
            for detail in check.get("details", []):
                if detail not in warnings:
                    click.echo(f"    {detail}")

    # Summary
    click.echo()
    total = len(results["checks"])
    passed = sum(1 for check in results["checks"] if check["passed"])

    if passed == total:
        click.echo("✅ SuperClaude is healthy")
    else:
        click.echo(f"⚠️  {total - passed}/{total} checks failed")
        sys.exit(1)


@main.command()
def version():
    """Show SuperClaude version"""
    click.echo(f"SuperClaude version {__version__}")


from superclaude.cli.eval.commands import eval_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(eval_group, name="eval")

from superclaude.cli.swarm import swarm_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(swarm_group, name="swarm")

from superclaude.cli.recommend import recommend_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(recommend_group, name="recommend")

from superclaude.cli.init_lite import init_lite_command  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(init_lite_command, name="init-lite")

from superclaude.cli.reflect.commands import reflect_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(reflect_group, name="reflect")

from superclaude.cli.issue_watch.cli import issue_watch_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(issue_watch_group, name="issue-watch")

from superclaude.cli.issue_pipeline.cli import issue_pipeline_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(issue_pipeline_group, name="issue-pipeline")

from superclaude.cli.sweep import sweep_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(sweep_group, name="sweep")

from superclaude.cli.contract import contract_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(contract_group, name="contract")

from superclaude.cli.asks import asks_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(asks_group, name="asks")

from superclaude.cli.coord_standing import coordinator_standing_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(coordinator_standing_group, name="coordinator-standing")

from superclaude.cli.coordinator import coordinator_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(coordinator_group, name="coordinator")

from superclaude.cli.engine.cli import engine_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(engine_group, name="engine")


from superclaude.cli.review import review_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(review_group, name="review")

from superclaude.cli.observe.commands import observe_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(observe_group, name="observe")

from superclaude.cli.estimate.cli import estimate_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(estimate_group, name="estimate")

from superclaude.cli.evidence.cli import evidence_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(evidence_group, name="evidence")

from superclaude.cli.secret_scan import secret_scan_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(secret_scan_group, name="secret-scan")

from superclaude.cli.dev_archive.cli import dev_archive_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(dev_archive_group, name="dev-archive")

from superclaude.cli.preflight.commands import preflight_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(preflight_group, name="preflight")

from superclaude.cli.project_setup.cli import project_setup_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(project_setup_group, name="project-setup")

if __name__ == "__main__":
    main()
