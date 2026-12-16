"""Typer CLI for vmware-pilot.

Pilot is an orchestration server with no vCenter connection of its own, so this
CLI is deliberately thin: its job is to give MCP clients a launch command that
lives on ``PATH``.

Why this exists rather than ``uvx --from vmware-pilot vmware-pilot-mcp``: ``uvx``
re-resolves the package against PyPI on every start, which fails behind a
corporate TLS-inspecting proxy (``invalid peer certificate: UnknownIssuer``).
An installed entry point touches the network zero times. See the family
convention — every sibling skill exposes the same ``<skill> mcp`` subcommand.
"""

from __future__ import annotations

from typing import Optional
import typer

from vmware_pilot import __version__
import sys
from vmware_policy import cli_local


def _harden_console_encoding() -> None:
    """Never let one unrepresentable glyph kill a command.

    On a console whose encoding cannot carry the characters we print -- cp936 on
    the Chinese Windows boxes this family is tested on, or any ASCII locale --
    ``print`` raises ``UnicodeEncodeError`` and the whole command dies with a
    traceback. ``--help`` died that way in four repos. A mangled dash is a
    cosmetic loss; a dead ``--help`` is an outage, so the error handler is
    relaxed rather than the vocabulary narrowed.

    Best effort: ``reconfigure`` is absent when stdout has been replaced by a
    plain object (pytest capture, some MCP hosts), and losing the hardening
    there is not worth an exception at import.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="backslashreplace")
        except (AttributeError, ValueError, OSError):
            pass


_harden_console_encoding()

app = typer.Typer(
    name="vmware-pilot",
    help="VMware workflow orchestration — multi-step state machine with approval gates.",
    no_args_is_help=True,
    add_completion=False,
)


@app.callback()
def _root() -> None:
    """VMware Pilot.

    Workflow authoring, approval gates and rollback happen over MCP. Point your
    MCP client at ``vmware-pilot mcp``.
    """


@app.command("version")
@cli_local("prints the installed version")
def version_cmd() -> None:
    """Print the installed vmware-pilot version."""
    typer.echo(f"vmware-pilot {__version__}")


@app.command("host-readiness")
@cli_local(
    "previews supplied local host-remediation claims only; no connections or workflow writes"
)
def host_readiness_cmd(
    mode: str | None = typer.Option(
        None, help="Explicit live_patch or reboot_remediation; never selected automatically"
    ),
    facts_json: str = typer.Option(
        "{}", help="Local normalized claims as a JSON object, not a vendor response"
    ),
) -> None:
    """Preview missing/conflicting claims. Always non-executable, even with no blockers."""
    import json
    from vmware_pilot.host_readiness import preview_host_readiness

    if len(facts_json) > 16384:
        raise typer.BadParameter("Claims JSON is too large")

    class _ObjectPairs(list):
        pass

    try:
        pairs = json.loads(facts_json, object_pairs_hook=_ObjectPairs)
        if not isinstance(pairs, _ObjectPairs):
            raise typer.BadParameter("Claims must be a JSON object")
        known = {
            "live_patch_eligible",
            "maintenance_required",
            "reboot_required",
            "back_in_time_compatible",
        }
        seen = set()
        for key, _ in pairs:
            if key in known and key in seen:
                raise typer.BadParameter("Known claims must not be repeated")
            seen.add(key)
        claims = json.loads(facts_json)
    except (ValueError, RecursionError):
        raise typer.BadParameter("Claims must be valid JSON") from None
    try:
        result = preview_host_readiness(mode, claims)
    except ValueError:
        raise typer.BadParameter("Mode must be live_patch or reboot_remediation") from None
    typer.echo(json.dumps(result))


@app.command("mcp")
@cli_local("starts the MCP server; its tools audit themselves")
def mcp_cmd(
    expose: Optional[str] = typer.Option(
        None,
        "--expose",
        help="Which tools to offer: all (default) or read. Limits what clients see; "
        "not authorization: the account's permissions still decide.",
    ),
    allow_write: Optional[str] = typer.Option(
        None,
        "--allow-write",
        help="With --expose read: comma-separated write tools to offer as well.",
    ),
    transport: Optional[str] = typer.Option(
        None,
        "--transport",
        help="stdio (default), https, or http (loopback only, behind a TLS reverse proxy). "
        "https/http need a token: 'vmware-audit token create NAME'.",
    ),
    host: Optional[str] = typer.Option(None, "--host", help="Bind address (default 127.0.0.1)."),
    port: Optional[int] = typer.Option(None, "--port", help="Port (default 8443)."),
    cert: Optional[str] = typer.Option(None, "--cert", help="TLS certificate (PEM) for https."),
    key: Optional[str] = typer.Option(None, "--key", help="TLS private key (PEM) for https."),
    public_name: Optional[str] = typer.Option(
        None,
        "--public-name",
        help="Host names clients use, comma-separated; other Host/Origin values are refused.",
    ),
    token_file: Optional[str] = typer.Option(
        None, "--token-file", help="Token hash file (default $OPS_HOME/mcp-tokens)."
    ),
    dispatch: bool = typer.Option(
        False,
        "--dispatch",
        help="Run each workflow step in that skill's own MCP server (stdio only). Without it "
        "steps are returned to the caller in pending_dispatch. "
        "Same as VMWARE_PILOT_DISPATCH=stdio.",
    ),
) -> None:
    """Start the MCP server (stdio by default; --transport https serves the network).

    Single-command entry point for MCP clients:
        vmware-pilot mcp

    Equivalent to the legacy `vmware-pilot-mcp` console script for stdio (the console script takes no flags).
    """
    import sys

    # noqa rationale: ruff reads target-version=py310 and calls this block dead.
    # It is not — pip/uv can and do install onto an older interpreter despite
    # requires-python, and the failure then surfaces deep inside FastMCP's
    # schema build instead of here. Keep the guard.
    if sys.version_info < (3, 10):  # noqa: UP036
        msg = (
            f"ERROR: vmware-pilot MCP server requires Python >= 3.10 "
            f"(got {sys.version_info.major}.{sys.version_info.minor}).\n"
            f"Interpreter: {sys.executable}\n"
            "Fix: uv python install 3.12 && "
            "uv tool install --python 3.12 --force vmware-pilot"
        )
        typer.echo(msg, err=True)
        raise typer.Exit(2)

    from vmware_pilot.mcp_server.server import main as _mcp_main

    _mcp_main(
        expose=expose, allow_write=allow_write, transport=transport, host=host, port=port,
        cert=cert, key=key, public_name=public_name, token_file=token_file, dispatch=dispatch,
    )


if __name__ == "__main__":  # pragma: no cover
    app()
