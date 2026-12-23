> Source update: the companion snapshot includes the seven AIops 2.6.0 LCM tools (68 AIops / 359 companion tools). Real ESXi remediation acceptance remains pending; see the AIops release notes.

MCP onboarding: [positioning, connections, safety and audit](https://github.com/vmware-skills/marketplace/blob/main/docs/mcp-guide.md).

<!-- mcp-name: io.github.vmware-skills/vmware-pilot -->

# VMware-Pilot

<!-- weekly-highlights:2026-12-07:start -->
## This week — 7–13 December 2026

Based on main and published releases at the time of this update.

- Source-only catalogue/snapshot updates on main now record Monitor's 36 tools and Network Insight's nine beta reads: 359 companion tools in 14 skills, with 110 curated design entries.
- No new Pilot package was released this week. Installing the existing release does not automatically include this new source metadata.
- The compatibility suite passed; the catalogue does not certify appliance support, human approval or autonomous execution quality.

See [release notes](RELEASE_NOTES.md) for details.
<!-- weekly-highlights:2026-12-07:end -->

<a id="readme-overview"></a>

Coordinate multi-step VMware work without hiding the execution state.

English · [简体中文](https://github.com/vmware-skills/VMware-Pilot/blob/main/README-CN.md)

Community-maintained · MIT · Not an official VMware/Broadcom product.

[![24-second illustrative investigation demo](https://raw.githubusercontent.com/vmware-skills/marketplace/main/assets/demos/vmware-skills-en.gif)](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-en.mp4)

Synthetic-data GIF; video includes redacted historical screenshots. [Download the AI-narrated family introduction (~3 min)](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-en.mp4)

<a id="readme-capabilities-and-workflows"></a>

## Why use it?

- Build workflows from templates or explicit definitions.
- Track checkpoints, step results and resumable state.
- Delegate focused operations to companion MCP servers.

<a id="readme-quick-start"></a>

## Get started

Install the published CLI and inspect its commands:

```sh
uv tool install vmware-pilot==2.6.0
vmware-pilot --help
```

Requires uv and Python >=3.10. Configure targets and credentials locally before remote queries. [Setup guide](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/setup-guide.md).

One-click installs, after local setup: [Claude Desktop extension (.mcpb)](https://github.com/vmware-skills/VMware-Pilot/releases/download/v2.6.0/vmware-pilot-2.6.0.mcpb) · [Install in VS Code](https://insiders.vscode.dev/redirect/mcp/install?name=vmware-pilot&config=%7B%22type%22%3A%22stdio%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--from%22%2C%22vmware-pilot%3D%3D2.6.0%22%2C%22vmware-pilot-mcp%22%5D%7D). Both run the same pinned 2.6.0 server. The desktop extension starts with read-only tools; change *Tools to offer* to `all` for writes.

For agent-host installation, use the [setup guide](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/setup-guide.md) and [Cursor, Codex, Gemini CLI, Cline and local-model examples](https://github.com/vmware-skills/marketplace/blob/main/docs/agent-hosts.md).

Choose a model with the [shared model-fit workflow](https://github.com/vmware-skills/marketplace/blob/main/model-fit/RUNNER.md): compare the same tasks, review quality and safety, then select the smallest tested passing configuration per task group; this is not a production guarantee.

### Local host-readiness preview (unreleased)

The source checkout adds `uv run --locked vmware-pilot host-readiness --mode live_patch --facts-json '{}'`. It reports supplied claims, missing evidence and blockers, always with no execution steps or automatic fallback. [Parameters and example](skills/vmware-pilot/references/cli-reference.md#local-host-readiness-preview-unreleased).

<a id="readme-safety-and-audit"></a>

## Know the boundaries

Needs the companion MCP executables used by a workflow. Confirmation steps are caller-controlled, not independent human approval. Rollback is best effort.

<a id="readme-mcp-configuration"></a> <a id="readme-troubleshooting"></a> <a id="readme-reference"></a>

## Go deeper

- [Capabilities](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/capabilities.md)
- [CLI reference](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/cli-reference.md)
- [Agent guardrails](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/agent-guardrails.md)
- [Detailed usage and architecture](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/detailed-guide.md)
- [MCP launch configuration](https://github.com/vmware-skills/VMware-Pilot/blob/main/.mcp.json)
- [Canonical skill instructions](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/SKILL.md)

<a id="readme-companion-skills"></a>

Part of [VMware Skills](https://github.com/vmware-skills/marketplace): 15 skills, 14 MCP servers and one shared Policy library. If it helps your work, star the family portal.

<a id="readme-license"></a>

[Issues and feedback](https://github.com/vmware-skills/VMware-Pilot/issues) · [MIT](https://opensource.org/license/mit/)

Testing: [local tests and validation boundaries](TESTING.md).
