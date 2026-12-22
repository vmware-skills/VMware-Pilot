## v2.6.0 (2026-12-22) — Local readiness claims and Windows companion entries

Add local supplied host-readiness claim previews, refresh companion snapshots and require Policy1.26 failure envelopes. Resolve exact Windows vmware-<skill>-mcp.exe entries next to the interpreter and in absolute PATH directories, preserving the whitelist, directory order, no-shell invocation and relative-PATH/recursive-Pilot refusals. Make home/stdio test fixtures portable.

Validation: this corrected candidate has699 local tests passed/15 deselected. Independently reviewed PR55 Windows10x64/Python3.12.16/PowerShell7.7.1 fixture installation and six entry/stdio cases passed. A separate complete PR55 Windows run was executed with697 passed/1 failed/15 deselected; its inherited PATH fixture used a POSIX delimiter. This revision fixes that fixture with platform-specific separators and entry names. The v2 test package failed its JSON-array native gate on PowerShell5.1; v3 uses an argv property and requires fresh remote verification. New2.6.0 Windows installation/full regression and successful PS5.1 Setup/Run remain pending. Remote companion backends and real LCM writes remain outside this acceptance.

中文：新增本地输入的主机就绪claims预览、更新配套工具快照并依赖Policy1.26失败envelope。Windows解析解释器旁及绝对PATH目录的精确vmware-<skill>-mcp.exe，保留白名单、目录顺序、无shell调用及相对PATH/递归Pilot拒绝，并修复跨平台测试夹具。修正候选本地699通过/15排除。独立PR55 Windows10x64、Python3.12.16、PowerShell7.7.1夹具安装及六项入口/stdio用例通过。另一次完整PR55 Windows回归确已执行，结果697通过/1失败/15排除，失败源于旧PATH夹具使用POSIX分隔符；本次改为平台分隔符和适用入口名。v2验收包在PS5.1的JSON数组native gate失败；v3改用argv属性并待远程新运行。新2.6.0 Windows安装/完整回归、PS5.1成功Setup/Run仍待完成；真实远程配套后端和LCM写入未纳入本次验收。

### Included — shared MCP failure contract dependency

Require vmware-policy >=1.26.0 and refresh its lock to 1.26.0. Failed MCP calls
retain their text and transport verdict while exposing structuredContent.vmware_error
with error and nullable hint. Successful business payloads and existing
Policy/RBAC, confirmation and audit behavior retain their contracts. Other
locked package versions are unchanged.

中文：Policy 声明下限及锁提升至已发布1.26.0。失败 MCP 帧保留原文本和失败标记，
新增统一 structuredContent.vmware_error（error、可空hint）；成功业务结果及既有
Policy/RBAC、确认和审计契约保持，其它锁定包版本不变。

### Included — AIops LCM companion snapshot

Record seven AIops LCM tools while preserving Monitor 36 and Network Insight beta entries. No Pilot runtime release or real ESXi upgrade acceptance is claimed.

中文：纳入七个 AIops LCM 工具，保留 Monitor 36 项及 Network Insight beta 条目；不代表 Pilot 新版本发布或真实升级验收。

## v2.5.0 — Explicit ClusterClass references in VKS deployment workflows

Released 2026-11-09.

* Synchronize the companion-tool contract snapshot with the new optional VKS creation arguments.

* Allow explicit ClusterClass name/namespace in the VKS deployment template, omitting new arguments for legacy callers. Requires the companion VKS skill 3.7.0 or newer; no live 9.1 validation is claimed.

## v2.5.1 (2026-11-10) — Separate dispatch result interpretation and refusals

Extract dispatch-result classification and execution-refusal helpers, preserving preview-only failures, guest commands with unknown effects, sensitive-placeholder refusal, workflow state and public import aliases. Workflow execution and rollback semantics remain unchanged.

Validation: existing suites, complete CLI/MCP surface comparison, structural guard checks and security scanning; exact results are retained in the private release record. Live 9.1/Supervisor, PAIS, NSX and Horizon validation is not established by synthetic tests.

中文：本轮修复和重构范围见上述说明；保留既有 Policy、审计及确认门。合成测试不代表 9.1/Supervisor、PAIS、NSX 或 Horizon 正向真机验证。

## v2.4.3 — Gemini extension packaging

Released 2026-11-09.

Add the root Gemini CLI extension manifest and discovery metadata, using the existing canonical skill and exact MCP package version. No duplicate skill entrypoint is introduced.

Runtime infrastructure operations, permissions, TLS defaults and confirmation behavior are unchanged. No new vSphere/VCF 9.x or live product compatibility is claimed. ClawHub skill and bundle verdicts are checked separately after publication; documentation corrections are not a clean-scan claim.

## v2.4.2 — refresh companion tool contracts (2026-11-08)

* Update public author/project contact metadata to `zhouwei008@gmail.com`.

* Refresh the companion contract for Monitor log selection and the PAIS gallery; no Pilot runtime/tool-count changes.

## v2.4.1 — VKS 9.1 upgrade risk in the companion catalog (2026-11-01)

* The companion-tool snapshot now includes VKS 3.5.0's read-only `get_supervisor_upgrade_risk` tool. The documented VKS and family tool counts match the live registries. Pilot's workflow execution behavior is unchanged.
* Install VMware-VKS 3.5.0 or later to use that tool. Its advisory report does not measure VUMDB schema or establish upgrade clearance.

## v2.4.0 — runs its own steps on request; honest gates and rollback (first real-vSphere run)

### Behaviour changes for existing callers

* `approve` refuses a gate whose earlier steps were handed out (`not_executed`) until
  `acknowledge_not_executed=True` — this applies to the default MCP server and to workflows saved by 2.3.0 that are
  already awaiting approval. An automated `approve` caller must pass the flag after performing the steps.
* `clone_and_test` requires `snapshot_name` (it used to clone from a snapshot literally named `current`).
* Rollback reports a step without an undo as `not_reversible` (was `skipped`); approval gates and catalog reads are no
  longer listed. A rollback whose undo failed or whose effect is unknown returns `action: "rollback_incomplete"` with
  `outcome: "failed"` and an `error` naming them (it said `rolled_back`).
* `cancel_workflow` keeps handed-out steps `not_executed` (was rewritten to `skipped`).
* With vmware-policy 1.24.2, Pilot's own refusals and failed outcomes (`run_workflow`/`approve` ending
  `outcome: "failed"`, refusals carrying `error`, an incomplete rollback) are `isError` frames; previews,
  `awaiting_approval` and `dispatch_required` are not.

### Details

* A step result's `kubeconfig` (a bearer token from VKS `issue_*_kubeconfig` under `--dispatch`) is masked in
  `workflows.db` like a password. With `--dispatch`, a skill's failed call keeps its own error envelope (`hint`
  included) instead of a flattened JSON string.

Found running Pilot workflows on vCenter 8.0.3 for the first time, through the MCP server and through an embedder
that dispatched steps to the 2.4.0 skill servers.

* **`clone_and_test` works on real vSphere.** It cloned from a snapshot literally named `current` (almost no VM
  has one) and resized the clone after powering it on, which vCenter refuses (`MemoryHotPlugNotSupported`) on any
  VM without hot-add. Now `snapshot_name` is **required** (no default; the error names `list_vm_snapshots`), the
  clone is made powered off, staging is resized while off and then powered on, and the check is vmware-monitor
  `investigate_vm` on the staging VM instead of `get_alarms` for the whole vCenter. A guest command runs after
  power-on. 7 steps (8 for a guest command). Pilot still does not wait `monitor_minutes`: the approval message
  asks the approver to, says a running production VM is resized in place (needs hot-add), and that the production
  change is not rolled back. The clone step no longer claims a rollback (powering a clone off does not remove it).
* **`approve` refuses a gate whose earlier steps nobody ran.** Through the MCP server (no dispatcher) every step
  before the gate is `not_executed`, and the gate used to pass under "Staging VM … tested". It now refuses and
  lists them in `not_executed_before_gate`; `acknowledge_not_executed=True` records them as `reported_done`
  (performed outside Pilot) and they are not handed out again. Pilot never saw their results: through MCP a later
  step that references one is handed out with the reference unresolved (fill it from that step's result), and
  an embedder that dispatches it refuses it. An embedder with a dispatcher is unaffected unless it resumes a workflow
  that was first run without one — then the same refusal applies. The acknowledgement is the caller's
  statement, not a check: Pilot records who sent it, not what the steps returned.
  SKILL.md now says plainly who executes steps: through MCP the agent does, and a workflow never reaches
  `completed` that way.
* **Rollback says what it cannot undo.** A step with no rollback is reported `not_reversible` (it was `skipped`,
  "no rollback defined"); a rollback that does not remove what the step created — a clone powered off — is
  `partial` with `left_behind`, and the step is `partially_rolled_back`. The preview carries the same:
  `leaves_behind` on such entries and `left_in_place_note`. Approval gates are no longer listed as skipped.
* **Failure is read from the frame, not from prose.** Besides `isError` and a top-level `error` on a plain
  dict, a top-level `error` in an MCP result's structured content and a one-row `[{"error": ...}]` list now fail
  the step, the last step included. A string is never read as failure, even one starting `Error: ` — decided,
  as in vmware-policy, because tools return console text that can start that way. A skill must set `isError`;
  AIops's linked clone returned its failure as prose in 2.4.0 and is fixed there (it now raises).
* **Pilot can run the steps itself: `vmware-pilot mcp --dispatch`** (or `VMWARE_PILOT_DISPATCH=stdio`), off by
  default (HLD §19, D-26). Each step runs in that skill's own MCP server (`vmware-<skill>-mcp`), so its policy,
  confirmation gate and audit apply; nothing after an approval gate runs before `approve`; workflows reach
  `completed`. stdio only — refused with `--transport https`/`http`, and a call with a network caller is refused.
  Only the family's skills (not `pilot`) are started, without a shell. A step that exceeds
  `VMWARE_PILOT_DISPATCH_TIMEOUT` (default 1800 s) is recorded `interrupted` (effect unknown), as is a step whose
  skill server died after the call was sent; a server that never starts fails the step with its reason. Every
  step's skill is resolved before step 0 runs; settings are checked at start (`VMWARE_PILOT_DISPATCH` must be
  `stdio` or unset). A step already handed out in `pending_dispatch` is never run again by a `--dispatch` Pilot.
  Results are stored as the tool's own data, so `__from_step_N__:key` works; a reference to a key the step did
  not return is refused (it used to send the whole result in its place). Failure is read from the frame:
  skills' failed calls arrive as `isError` once they run vmware-policy with `vmware_policy.frame` (vmware-policy
  1.24.2). With an older Policy, 13 of 14 skills sent failures with `isError: false`; Pilot catches the
  `{"error": ...}` envelope itself, but a string-shaped failure (mostly AVI's) reads as success.
  Pilot's tools are synchronous: set the MCP client's tool timeout above the longest step.
* A guest command (`run_vm_guest_command`, `_with_output`) that exits non-zero now fails the step (it was recorded
  as success); one that timed out or whose process vanished (`exit_code` -1) is `interrupted` — it may still be
  running. A clone left `partially_rolled_back` is still listed by a second rollback; an undo whose effect is
  unknown marks its step `interrupted`. The rollback preview lists a rollback attached to a read step.
* `investigate_vm` added to the design catalog (101 tools).
* Two new step statuses, `reported_done` and `partially_rolled_back`. Pilot 2.3.0 does not know them: reading a
  workflow that has them, its `rollback` / `cancel_workflow` refuse ("unrecognised status") rather than guess.
* The rollback preview gains `not_reversible_outside_pilot` (steps handed to the caller with no undo — a clone,
  a production resize; tools the catalog marks read-only left out) with a note; through MCP those used to appear nowhere in the
  preview. The cancel preview gains `handed_out_to_caller`: steps already in `pending_dispatch`, which cancel
  can neither stop nor undo — they used to be listed as `would_skip`, and cancel now keeps them `not_executed`
  on the record instead of rewriting them to `skipped`.

## v2.3.0 — roles for network callers (HLD §18)

* Workflows record their creator (`created_by`: the network caller `token:<name>`, or the OS user). Workflows saved
  before this release have none.
* With vmware-policy ≥ 1.24.0 and roles enabled, `approve` follows the caller's role: `approve: none` cannot
  approve, `approve: others` cannot approve a workflow its own token created (nor one with no recorded creator),
  `approve: any` can. The token also needs a role that allows the `approve` tool itself. Whoever edits a draft
  (`update_draft`) or confirms it (`confirm_draft`) is recorded in `authors` and counts as its creator for
  `others`; so is whoever saved a custom template, for workflows made from it (the YAML records `authors`).
  A refusal is audited as `denied` with `rule=role:<name>`.
* Approval is an audited attestation, not a gate on execution: this server does not run other skills' steps, it
  returns them (`pending_dispatch`) and each skill's server checks the caller's own role there.
* Declares role metadata (no tool takes a target). README and setup guide: one endpoint for several people or roles.

## v2.2.0 — serve MCP over HTTPS

`vmware-pilot mcp` can now serve the network as well as stdio (HLD §16, via vmware-policy 1.21.0):

```bash
vmware-audit token create alice          # once per caller; shown once
vmware-pilot mcp --transport https --host 0.0.0.0 --port 8443 \
    --cert server.pem --key server-key.pem --public-name mcp.example.com
```

Connect a client and manage callers (Claude Code shown; any MCP client with streamable HTTP and custom headers works):

```bash
claude mcp add --transport http vmware-pilot https://mcp.example.com:8443/mcp \
    --header "Authorization: Bearer $VMWARE_MCP_TOKEN"
vmware-audit token list                  # names only
vmware-audit token revoke alice          # refused from its next request, no restart
```

* Every request needs `Authorization: Bearer <token>`; the server will not start without a token, refuses Host or
  Origin values outside `--public-name`, and checks itself (unauthenticated requests must get 401) before it
  binds. `--transport http` binds loopback only, for a TLS-terminating reverse proxy.
* Audit rows record the caller as `token:<name>` and the surface as `mcp-https`. Calls naming different targets
  run in parallel; calls naming no target run one at a time.
* Over HTTPS, `approve` records the authenticated caller as the approver and refuses a different free-text
  name (HLD §16 D-12). stdio and the CLI are unchanged.
* stdio remains the default; the `vmware-pilot-mcp` console script and `python -m` are unchanged.
* Everyone who can reach the endpoint acts with this server's account; run one endpoint per privilege level.
* Requires `vmware-policy>=1.21.0` and `mcp>=1.28`.

## v2.1.0 — offer only read tools, plus chosen write tools

`vmware-pilot mcp` can now offer a subset of this server's tools (HLD §17 D-16, via vmware-policy 1.20.0):

```bash
vmware-pilot mcp --expose read --allow-write cancel_workflow
```

* `--expose read` (or `VMWARE_PILOT_MCP_EXPOSE=read`) keeps only tools annotated `readOnlyHint: true`; `--allow-write a,b`
  (or `VMWARE_PILOT_MCP_ALLOW_WRITE`) keeps chosen write tools on top. The default is unchanged: every tool.
* A bad value, or a name that is not a write tool of this server, stops the server before it serves (exit 2).
  Flags and environment variables are not mixed; a blank flag counts as not given. Pre-2.0 names are accepted.
* This limits what clients are offered; it is not authorization. See "Limiting which tools are offered" in
  `references/setup-guide.md`, which also notes that an agent with a shell can bypass MCP, so the account itself
  must be least-privilege.
* Requires `vmware-policy>=1.20.0`.

## v2.0.0 — create_workflow_from_template, and VKS kubeconfig tools at their new names

**Breaking: one of Pilot's own MCP tools is renamed.** `plan_workflow` → `create_workflow_from_template`.
It never produced a dry-run plan: it builds the steps a template (`workflow_type` + `params`, built-in or
custom YAML) defines and saves the workflow in state `pending`, ready for `run_workflow` — a write.
"plan" read as a look that changes nothing. The new name says what it does and sets it apart from
`create_workflow`, which saves a step list you write yourself. Parameters, results, risk label and
annotations are unchanged; the MCP `instructions` and the tool's description now say this.

| Old | New |
|---|---|
| `plan_workflow` | `create_workflow_from_template` |

* vmware-vks renamed `get_supervisor_kubeconfig` → `issue_supervisor_kubeconfig` and
  `get_tkc_kubeconfig` → `issue_tkc_kubeconfig` (they hand out a live credential). The skill catalog
  lists them under the new names, still at `high` (credential access is gated).
* CLI commands are unchanged.
* Saved workflows keep working: a stored workflow, YAML file, draft or undo descriptor whose step names
  `pilot.plan_workflow` or a VKS `get_*_kubeconfig` tool is translated to the new name when Pilot builds
  the step, like the other 2.0 renames.
* Deny rules in `~/.vmware/rules.yaml` written with the old names keep working (vmware-policy matches
  both names); `vmware-audit policy` lists any rule that now matches more.
* Requires vmware-policy ≥ 1.19.0, which carries these three pairs in
  `vmware_policy.renames`.
* **Upgrade vmware-vks to 3.0.0 together with this release.** Pilot 2.0 calls the kubeconfig tools by
  their new names, which vmware-vks 2.x does not register; Pilot does not depend on vmware-vks, so
  upgrading Pilot alone leaves those steps pointing at tools that do not exist yet.

## v1.13.0 — companion tools at their 2.0 names

* Ten companion skills renamed their MCP tools verb-first in 2.0 (`vm_power_off` → `power_off_vm`,
  `pool_list` → `list_lb_pools` in vmware-avi and `list_desktop_pools` in vmware-vdi, …). The skill
  catalog (`get_skill_catalog`, `design_workflow`) and every built-in template now use the 2.0 names.
  Pilot's own 13 tools keep their names; risk labels are unchanged.
* Workflows saved with the old names keep working: a stored workflow, a YAML file in
  `~/.vmware/workflows/`, a draft and an undo descriptor are translated to the 2.0 name for the step's
  own skill when Pilot builds the step, so review, the approval gate, dispatch and rollback all see the
  new name. A name Pilot does not know is still refused as before. `validate_workflow.py` warns about
  each old name in a file and names its replacement.
* vmware-debug's `record_case_timeline` is in the catalog at `medium`: it writes `timeline.md` (a write the
  catalog must label, not an inspection).
* Requires vmware-policy ≥ 1.18.1 (the rename table comes from `vmware_policy.renames`; 1.18.1 carries
  `case_timeline` → `record_case_timeline`).

## v1.12.1 — `reset_vcenter_alarm` is labelled high risk

* vmware-aiops 1.12.1 publishes `reset_vcenter_alarm` with `destructiveHint: True` (vSphere has no per-alarm clear;
  it clears every triggered alarm with the named one's status and entity type). The catalog now labels it `high`,
  matching the annotation, like the other destructive aiops tools. The companion-tool snapshot picks up its new
  `confirm` parameter; a workflow step that passes `confirm=True` still needs an approval step before it.

## v1.12.0 — rollback and cancel_workflow preview first; templates pass confirm=True

**Breaking for callers: `rollback` and `cancel_workflow` no longer act on the first call.** Both take
`confirm: bool = False`. A bare call returns `{"action": "preview", "blast_radius": ..., "hint": ...}`
and leaves the workflow untouched; call again with `confirm=True` after the user has seen it. The
acting response carries `action` (`rolled_back` / `cancelled`) and the same `blast_radius`.
`blast_radius` names the workflow (id, type, state) and `state_after`, and lists — as counts plus up
to 16 steps — `would_roll_back` / `would_skip`, `left_in_place` (executed steps that stay applied;
cancelling part-way leaves a half-applied change), `not_reversed_by_pilot` (rollback: steps the agent
performed from `pending_dispatch`), `unknown_effects` (steps interrupted mid-dispatch), `blockers` and
`unmeasured`. `confirm=True` refuses, naming the reason, when the state does not allow the transition,
when a step's status is one Pilot does not write, when the stored record cannot be read (previously
an unreadable record surfaced as `JSONDecodeError: operation failed.`), or when a step is in
`unknown_effects` — left `running`/`interrupted` by a Pilot process that stopped mid-dispatch, so
whether it changed anything is unknown. For that last case only, after checking the step in the
target system, re-run with the new `acknowledge_unknown_effects=True` (default `False`); it lifts no
other refusal. The crash message from `run_workflow` now says so. `cancel_workflow` is now
annotated `destructiveHint: true`.

**A step that only previewed is a failure, not a success.** Destructive companion tools now return
`action: preview` unless called with `confirm=True`. The executor used to count only a top-level
`error` as failure, so such a step would have been recorded `success` while nothing changed — and a
previewed undo as "rolled back". A top-level `"action": "preview"` (in a dict, an MCP result's
`structuredContent`, or its single JSON text block) now fails the step with "step only previewed; …
the template must pass confirm=True". A nested `action: preview` is data and still succeeds.

**Built-in templates pass `confirm=True`** to every companion tool that previews by default, on
forward steps and in `rollback_params`, and no longer send the deprecated `confirmed` / `dry_run`:
`clone_and_test`, `plan_and_approve`, `rolling_restart`, `disaster_recovery`, `patch_deployment`,
`network_segment_setup` (rollbacks), `vks_cluster_deploy`, `storage_expansion`.

**Every such step now comes after an approval gate.** Two did not: `vks_cluster_deploy` created the
namespace at step 0 and `storage_expansion` enabled the iSCSI adapter at step 1, both before any
`approve` — on the MCP server that handed the agent a `pending_dispatch` carrying `confirm=True` with
no human decision. `vks_cluster_deploy` now opens with an approval gate (5 steps, was 4);
`storage_expansion` keeps its read-only status check first and moves its gate ahead of the adapter
enable (still 6 steps; the gate is now step 1). A test fails any built-in template that sends
`confirm=True` before its first approval step. `baseline_remediate`
adds `confirm=True` to caller-supplied drift items for those tools and refuses (at plan time) an item
that already carries `confirm`, `confirmed` or `dry_run`, rather than overriding a caller's "hold".
The gated list lives in `vmware_pilot/templates/_gated.py`.

**The same rule now holds for user-authored workflows.** A step whose params carry `confirm: True`
(or the legacy `confirmed: True`) must come after a `require_approval` step in every custom workflow
too — `create_workflow`, `update_draft` / `confirm_draft`, custom YAML (`plan_workflow` and the
loader), `run_workflow` (`force=True` does not override it) and `validate_workflow.py`. Before, custom
workflows were gated only by catalog risk tier, so a medium-risk (`write`-tier) step could pass
`confirm=True` with no human decision ahead of it. The refusal names the step (violation kind
`confirm_without_approval`) and the gate to insert.

Final-review fixes (2026-09-19):

* A step counts as acting — and so needs an approval step before it — when **any** decision key says
  act: `confirm` / `confirmed` truthy in any spelling (`True`, `1`, `"yes"`, `"True"`, `"on"`; a string
  is false only if it is `""`, `"0"`, `"false"`, `"no"`, `"off"`, `"none"` or `"null"`), or a legacy
  `dry_run` passed explicitly falsy (`False`, `0`, `"false"`). Before, only `True` / `"true"` counted.
* `run_workflow` now actually enforces `confirm_without_approval` on custom workflows (it checked only
  the risk-tier findings), so a workflow stored by an earlier version without the gate is refused at
  run time, `force=True` included.
* `rollback_params` carrying `confirm: True` run on any `rollback(confirm=True)` without an approval
  step of their own — by decision: `rollback` is itself gated, and its preview now lists each rollback
  step's `rollback_params` (secrets redacted) next to its `rollback_tool` in `would_roll_back` and
  `not_reversed_by_pilot`, so the human deciding `confirm=True` sees exactly what will run.

### Known and not fixed

* `network_segment_setup` runs all its NSX creates (Tier-1 gateway, segment, NAT rule, DFW policy)
  before its only approval step; the approval guards only the final verification. The creates are
  medium-risk and pass no `confirm=True` on their forward steps, so the rules above do not refuse it.
  Not restructured in this release.
* Requires `vmware-policy>=1.17.0`, which audits a `confirm=False` preview as `dry_run` and redacts long
  audit text in linear time.
* The `rollback` preview's `rollback_params` redact any secret-looking key (`db_password`, `apiToken`, …), not
  only exact names.

## v1.11.1 — every CLI command declares what it reaches

Across the family, CLI reads never wrote `~/.vmware/audit.db`; they now do (`@audited`, under the
MCP tool's name). To keep that from regressing, every CLI command must declare `@guarded` (a write),
`@audited` (reaches a remote system) or `@cli_local` (reaches nothing remote), and a family gate fails
any command that declares none.

This skill's 2 CLI commands reach nothing remote; each is marked `@cli_local` with its reason.
Their behaviour does not change.

Requires `vmware-policy>=1.15.0`.

## v1.11.0 — the design catalog covers all thirteen companions

**`get_skill_catalog` listed eight skills; the family has thirteen with an MCP server.** debug, harden,
log-insight, privateai and vdi were missing, so an agent designing a workflow was never shown them.
They are now in the catalog (99 tools across 13 skills, up from 72 across 8 — the docs said 69), labelled with each
skill's own risk level and destructive hint. One rule sits on top: a tool that is a write is never
labelled `low`, because review reads `low` as an inspection — vdi's `session_send_message` is
published at low and is catalogued at medium.

The companion snapshot the tests read had the same eight skills, so every test passed by not knowing
the other five existed. The snapshot script now refuses to run (exit 2) when a sibling checkout
registers an MCP server that is not in its list.

The counts in the docs were prose and had drifted ("aiops alone has 49 tools" — it registers 60).
The capabilities table, the totals and the count sentences in SKILL.md and integration-patterns.md
are now checked against the snapshot and the catalog.

## v1.10.1 — investigate_alert and compliance_scan call tools that exist

**`investigate_alert` named three tools that do not exist.** The template behind "investigate
this alert's root cause" told the agent to call `monitor:list_alarms`, `monitor:list_events` and
`aria:capacity_overview`, and passed `resource_name` and `hours` to Aria tools that take neither.
Pilot dispatches and the agent calls, so an agent following it failed on the first step. The steps
now call `get_alarms`, `get_events` (last 2 hours), `list_alerts` (`active_only`), `list_anomalies`,
and vmware-monitor's `cluster_health_summary` for capacity. None of these filters by object, so the
checkpoint tells the agent to keep the rows for `alert_entity`. Step counts are unchanged (4, or 8
with `deep_dive`). New optional `aria_target`: the Aria steps use it when the Aria target is named
differently from the vCenter one; without it they use `target`, as before.

**`compliance_scan` called Aria's capacity overview without the cluster id it requires.** New
optional `cluster_id`: with it the step calls `aria:get_capacity_overview`; without it the step reads
vmware-monitor's `cluster_health_summary`, which covers every cluster.

**Every built-in template step is now checked against the tools its skill registers.** A new
regression test builds all 15 templates (each variant that changes the steps) and checks every
companion step's tool name, that it passes no parameter the tool lacks, and that it passes every
parameter the tool requires — and that `get_skill_catalog` lists only registered tools. The truth
is `tests/fixtures/companion_tools.json` (254 tools in 8 skills), written only by
`tests/fixtures/snapshot_companion_tools.py` from the companions' live `mcp.list_tools()`; its
`--check` mode reports a stale snapshot. Found on 2026-09-14 by comparing all 68 template steps with
the live registries: these two templates had the only mismatches.

## v1.10.0 — a step that returns a failure is a failed step

**Behaviour change: workflows that used to report `completed` now report `failed`.**
That is the point. The executor decided success by whether the dispatch call
*raised*: any value it returned counted as a success. But every skill in this
family reports failure by **returning** `{"error": ...}` — that is what
`@vmware_tool` and `_safe_error` produce — and an MCP client hands back a result
object carrying `isError=True`. So the obvious wiring (dispatch → call the sibling
skill's MCP tool → return what it gave you) recorded a step that failed as
`success`, ran on to the next one, and finished the workflow `completed`.

Two consequences, both worse than the wrong label:

- The operator was told the estate had changed when nothing had.
- `rollback` refuses a `completed` workflow by design, so the false success also
  removed the way back.

Found on a live vCenter 8.0.3 on 2026-09-12: a `rolling_restart` aimed at a VM
that does not exist reported every step `success` and the workflow `completed`,
while the log carried `VMNotFoundError` twice. Same shape as the vmware-policy
v1.8.4 fix, where a returned error envelope was audited as `ok`.

**What changed**

- A dispatch result that carries a top-level, non-empty `error`, or an object with
  `isError` set, now fails the step: state `failed`, later steps `skipped`, and
  `rollback` available. The skill's own message is kept as the step result rather
  than being replaced with a generic one — for an `isError` object the text block
  is unwrapped, so the operator reads `VM 'x' not found. Run list_virtual_machines`
  and not a repr of the transport object.
- The **rollback path** had the same blindness and was worse: a rollback step whose
  dispatch returned an error was recorded as a successful rollback — claiming the
  estate was put back when it was not. It now fails, and sets `blocked_reason`.
- Deliberately not treated as failure: `{"error": None}` (an explicit "no error")
  and an `error` nested inside a row, such as an alarm's `error_count`. Both are
  covered by a negative-control test.

Verified after the fix on the same estate: the failing step is recorded `failed`
with the skill's own message, the following steps `skipped`, and rollback then
really ran — it re-issued the declared inverse against vCenter.

Note for embedders: `DispatchFn` may still raise; nothing about that changed.

## v1.9.0 — custom workflows without an approval gate are rejected, not warned

**BREAKING: a custom workflow with an ungated destructive step no longer runs.**
A custom workflow is one pilot did not ship: a YAML file in `~/.vmware/workflows/`,
a `create_workflow` step list, or a `design_workflow` draft. If any of its steps is
destructive (the skill catalog marks it high/critical risk, or its name says
delete / remove / destroy / shutdown / drop / rollback / force_power_off) or
unclassifiable (not in the catalog, name matches no pattern), and no
`require_approval` step comes before it, pilot now refuses it at every door:

- `create_workflow` returns an error and saves nothing — no workflow row, no YAML template;
- `confirm_draft` refuses and the draft stays a draft (`update_draft` still saves
  drafts, and lists the steps that need a gate);
- `plan_workflow` refuses a custom YAML template, naming the file; the YAML loader
  itself raises `ApprovalGateError`, so code calling it directly is refused too;
- `run_workflow` refuses such a workflow **even with `force=True`**, including
  custom workflows saved before this release;
- `scripts/validate_workflow.py` reports it as an error and exits 1 (it was a
  warning). The script now runs pilot's own check instead of its own shorter
  list, so it must run in the Python vmware-pilot is installed in.

Every refusal names each offending step and returns the exact gate step to
insert and where (`fix.insert_before_step`, `fix.step`). One gate covers every
step after it. Before, the helper script only warned and `force=True` switched
`run_workflow`'s refusal off, so the only control on an unreviewed workflow was
one the caller could opt out of.

**What to do:** add `{action: require_approval, skill: pilot, tool: approve,
params: {message: ...}}` before the first destructive step of each custom
workflow. Medium-risk writes (`create_segment`, `vm_power_on`, …) need no gate.
This refusal does not apply to built-in templates, which keep the audited
`force=True` override — though two built-ins change in this release for other
reasons: `patch_deployment` now requires `username`, and `clone_and_test` validates
`change_spec` at plan time and adds a gate before a guest command (both below).
Two examples in the docs (SKILL.md, workflow-design.md) had exactly this defect
and are fixed.

**Rollback was described as automatic. It is not, and never was.** A failed step
stops the workflow; nothing is undone until `rollback` is called. On the MCP
server, pilot records the steps the agent performed as `not_executed`, so
`rollback` there reverses nothing but approval gates — the agent must call each
step's `rollback_tool` itself. SKILL.md, the references, SECURITY.md, the MCP
server instructions and the tool descriptions now all say so.

**Docs:** kubeconfig retrieval is described as credential access (gated, written
to an owner-only file, never printed), not a read-only query; baselines are
documented as sensitive inventory that pilot does not write itself; the claim
that a custom template cannot shadow a built-in is corrected (it replaces it,
with a warning). The English README gains the built-in template table the Chinese
one had — which listed 14 and left out `investigate_alert`; there are 15. Step
counts are corrected against the code: `network_segment_setup` 3-6 (not 2-6),
`compliance_scan` 1-3, `baseline_audit` 1-5, `investigate_alert` 4 or 8 (not 4-9).

**Guest commands and the Supervisor kubeconfig are now gated.** Pilot labelled
the four aiops guest tools (`vm_guest_exec`, `vm_guest_exec_output`,
`vm_guest_upload`, `vm_guest_provision`) medium risk, while vmware-aiops publishes
all four with `destructiveHint: true` — so a custom workflow whose only step was
`vm_guest_exec /bin/rm -rf /` was saved and dispatched with no gate. They are now
high risk and need a `require_approval` step before them. `vks
get_supervisor_kubeconfig` was not in the catalog, and its `get_` prefix made pilot
read it as an inspection; it returns a live Supervisor bearer token and is now
gated like `get_tkc_kubeconfig`. Both kubeconfig tools are gated as *credential
access* — vmware-vks itself publishes them `destructiveHint: false`.

**BREAKING: `patch_deployment` requires `username`.** It defaulted to `root`;
vmware-aiops removed its own root default for guest operations, and pilot follows.
Pass the guest account explicitly.

**`clone_and_test` checks `change_spec` when the plan is made.** A spec the aiops
tool would reject used to fail at dispatch — after the staging clone existed.
Now, at plan time: a resize (`cpu`, `memory_mb`; `memory_gb` is converted to
`memory_mb`, which is all `vm_reconfigure` accepts — it used to be passed through
and rejected) may carry no other keys; a guest command needs `command` and
`username` (no default) and may carry only `vm_guest_exec` arguments; an empty
spec is refused. A guest-command run gets an extra approval gate before the
command runs in staging, so it has 7 steps instead of 6.

**Built-in template names are reserved.** `create_workflow(...,
save_as_template=True)` and `confirm_draft(..., save_as_template=True)` refuse a
built-in template's name — the saved YAML would have replaced the built-in for
every later `plan_workflow` call. A YAML file you write by hand under a built-in
name still takes precedence, with a warning.

**OpenClaw hid this skill unless `vmware-pilot` was on PATH.** `metadata.openclaw.requires` was
only `bins: ["vmware-pilot"]` — there was no `requires.config` or `requires.env`, unlike most of the
family. OpenClaw hides a skill whose required binary is missing, and a plugin install runs the
server through uvx, which never puts `vmware-pilot` on PATH, so there the skill was "needs setup / not
visible to the model" (requirement semantics verified on OpenClaw 2026.6.35). `requires` is now
`anyBins: ["vmware-pilot", "uvx"]`; `optional.env` is unchanged, and the placeholder
`primaryEnv: "NONE"` is gone.

**Install commands in the skill pin this release.** ClawHub reviews SKILL.md and references/,
not the package they install, so an unpinned `uv tool install` vouched for code nobody reviewed.
Every install command for this package in the skill now names this version.

## v1.8.12 — the test suite runs on a non-UTF-8 machine, and the guardrail tests with it


**The suite now runs on a cp936 machine.** Round 3 of the VCF 9 field testing ran
on Windows Server 2025 with locale cp936. Across the family four repos' suites --
1687 tests -- never executed at all, dying at collection reading our own UTF-8
sources, and 101 more failed the same way. Most of those were the tests that
verify the destructive-operation guardrails: the guardrails were fine, the tests
that check them could not open a file. On the UTF-8 CI every one of them was
green. A security test that cannot run is not a security test.

Every text read and write here names its encoding now, `tests/` included -- the
previous round fixed only the package, which is why this came back. A gate in
`family_smoke` scans both trees by AST, and the whole family's suites were re-run
under an ASCII locale to confirm: 15 of 15 green, from 1 of 15.

**`--help` no longer dies on a console that cannot encode it.** On any console
whose encoding cannot carry the characters in our own help text, `--help` exited
with a `UnicodeEncodeError` traceback -- unavailable exactly on the machines
where it is most needed. Four repos were affected; the handler is now relaxed in
all fifteen so a glyph degrades instead of killing the command.

**Unknown tool arguments are refused instead of dropped.** The schema declared
`additionalProperties: false` and the runtime accepted them anyway, so a filter
argument whose name a model guessed wrong returned the *unfiltered* result with
nothing to indicate anything had been discarded. Fixed in vmware-policy 1.12.0
and in force here.

Requires vmware-policy 1.12.0.

## v1.8.11 — the approval gate stops being an allowlist by omission

Two defects from the 2026-08-30 real-hardware re-test. 

**Importing this package no longer disables another skill's policy rules.**
`vmware_pilot.mcp_server.server` registered a `vmware_policy` environment
resolver at import time, and that resolver answered `local` for every target it
was asked about. `set_environment_resolver` writes to one process-global slot
shared by every skill in the interpreter, so in an MCP host that loads several of
these skills — the normal deployment — importing vmware-pilot replaced whatever
a sibling had installed and every one of that sibling's targets began resolving
to `local`. A rule scoped to `environments: [production]` then matches nothing
and denies nothing. The re-test measured a rule going DENY to ALLOW that way.

The registration is gone rather than moved: pilot has no target config and no
connection, so it has no basis to answer the question for any target, and
`resolve_environment`'s documented default — unlabeled, matching no
environment-scoped rule, never refused for lack of a label — is the honest
answer. Nothing is lost; the gate on the real infrastructure change applies
downstream, in the target skill's own process.

**`review_workflow` now gates what it cannot classify.** The check for
"destructive step with no approval gate" tested the tool name against seven
substrings and treated every other answer as safe. Measured against the family's
own MCP annotations, 120 tools declare `readOnlyHint: False` and 24 matched a
substring: 96 write tools produced no finding at all, 17 of them tools their own
skill marks `destructiveHint: True` — `vm_clean_slate`, `pool_push_image`,
`machine_reset`, `session_logoff`, `ako_restart`, `vgpu_assign`. Meanwhile
`SKILL_CATALOG`, in this same package, carried a `risk` label for 69 tools that
nothing read, including all 13 marked `risk: high`.

Adding the seventeen names would have fixed today's list and lost again on the
next release, so the shape changed instead. The catalog's risk is now read, and a
step whose tool pilot cannot place is reported as `ungated_unclassified` and
needs an approval gate — stated as "cannot classify", not as "destructive",
because the evidence is an absence rather than a danger. That is what keeps this
fixed as the surface grows: a tool added to any sibling tomorrow is gated with no
list edited. `run_workflow` refuses on it like the other blocking findings, and
`force=True` still overrides, audited.

All 41 self-declared destructive tools are now gated, up from 24. Medium-tier
writes (create / scale / enable) stay ungated deliberately — the family gates
destructive work, and four built-in templates create in staging *before* asking
for approval — but they are classified and counted rather than invisible. The
summary gained `classified_steps` and `unclassified_steps` so an "approved"
verdict can no longer mean "nothing here was legible".

Two catalog labels were reconciled with the siblings' own annotations:
`aiops.vm_power_off` (medium to high) and `vks.get_tkc_kubeconfig`, which returns
a live Supervisor credential, is marked destructive by vmware-vks, and was being
read as an inspection because it starts with `get_`.


## v1.8.10 — the schema an agent reads now carries the descriptions

Parameter descriptions reach the JSON schema for the first time. An MCP client
sees the schema, not the docstring, and this repo's coverage of `description`
and `additionalProperties` was 0% — while nearly every parameter was already
described in an `Args:` block no client ever receives.

Measured on a real VCF 9.1 estate, the gap produced a silent failure with no
error at any stage: a parameter name guessed wrong is discarded and the tool
returns the full unfiltered result; a value guessed wrong (`power_state=
"running"`) returns 0 rows where there were 11.

vmware-policy 1.10.0's `describe_tool_parameters` copies what is already
written, so the docstring is now load-bearing and the two cannot drift apart. It
removes the `Args:` block from the description once copied — both travel in
every `tools/list` response, so leaving it bills the same sentences twice
against the manifest's token budget. `additionalProperties` is closed: an open
schema is room for a model to invent arguments that are then silently
discarded, which is the other half of the same failure.

**The `vmware-policy` floor moves to >=1.10.0.** Older releases have no
`describe_tool_parameters`, and resolving one gives an ImportError at server
start rather than a missing feature.


## v1.8.9 — two wrong numbers: the server's own version, and the advertised tool count

Both defects were invisible to the test suites and both were user-facing.

- **The MCP server reported the SDK's version as its own.** `FastMCP` accepts no
  `version` argument and leaves the lowlevel server's at `None`; with it `None`
  the SDK answers `initialize` with its OWN version. Every skill in the family
  therefore told its client it was mcp 1.29.1 — a number that exists for no
  package here, and one that would change with an SDK bump and no code change of
  ours. Verified end to end rather than by reading: unset the field and a probe
  server reports the installed SDK's version; set it and it reports ours.

Also new: this repo is installable as a Claude Code plugin
(`/plugin install vmware-pilot@vmware-skills`). The skill and its MCP server arrive in
one step; nothing is duplicated, the manifest points at the existing `skills/`
tree. family_smoke gained three gates — the server's reported version, the plugin
manifest's agreement with pyproject, and the advertised tool count against the
live registration.

## v1.8.8 — moved to vmware-skills org + MCP Registry namespace io.github.vmware-skills/vmware-pilot

Repo transferred from github.com/zw008 to github.com/vmware-skills (redirects preserve old links).
MCP Registry server renamed to `io.github.vmware-skills/*`; the old `io.github.zw008/*` entry is deprecated.
All in-repo links updated. No functional code change on this line beyond the org move.

## v1.8.7 (2026-07-21) — the skill-level read-only switch is removed; read/write authorization is the vCenter account's job (RBAC)

### Removed: `VMWARE_READ_ONLY` / `read_only:` — give the agent a read-only service account instead

The skill-level read-only switch is gone. It was enforced only on the MCP tool
registry, and any agent with a shell (every SKILL.md grants `allowed-tools: Bash`)
could reach the same change one CLI command away — so it withheld the *tool*, not
the *capability*. It was never a real boundary.

To run an agent read-only, give it a **read-only vCenter/NSX service account
(RBAC)**. Writes are then refused at the platform, un-bypassably, regardless of
surface or shell — the one place read/write control cannot be stepped around. A
config still carrying `read_only: true` is ignored, with a one-time warning that
names the replacement (no silent behavior change).

### Removed: approval tiers and the declared-environment gate (via vmware-policy)

The graduated-autonomy approval tiers (`confirm`/`dual`/`review`) and the "declare
an environment or be refused" baseline are removed — they only ever fired on the
rarest configuration while carrying the family's most complex machinery. Opt-in
`deny` rules and the maintenance window remain, and apply identically wherever a
tool runs.

### Added: offline / air-gapped install docs

The README now covers installing from source without editable mode (for older
`pip`) and building wheels to carry onto an air-gapped host — the modern PEP 517
layout has no `setup.py` by design, which is expected, not a missing file.

This release also carries the accumulated fixes staged since 1.8.5.

## v1.8.5 (2026-07-20) — the two fixes v1.8.4 announced now actually work

Four adversarial reviews of v1.8.4 found that both of its headline fixes were
incomplete in ways the release notes did not reflect. This release makes them
real. If you are on 1.8.4, this is the one to take.

### Fixed — a failure that was *returned* was still audited as a success

vmware-policy 1.8.4 added `report_tool_failure()` for tools that catch an
exception and return an error payload instead of raising. **No skill called it.**

Every string-returning tool therefore kept doing exactly what 1.8.4 said it had
stopped doing: writing `status=ok` to `~/.vmware/audit.db` for an operation that
failed, recording an undo token for a change that never happened, and telling the
circuit breaker the call succeeded so repeated failures never tripped it.

The surface this covered is not marginal:

| Skill | What was mis-audited |
|---|---|
| vmware-aiops | 25 of 49 tools, including **every undo-bearing write** — a failed `vm_power_on` left an undo token saying "power it back off" |
| vmware-avi | all 28 tools, including `vs_toggle` and `ako_restart` |
| vmware-storage | all 4 write tools |
| vmware-nsx | the 5 delete tools |

vmware-avi is worth calling out: before 1.8.4 its exceptions propagated and the
audit was correct. 1.8.4 caught them and returned a string, so **that release made
its audit trail worse than it had been.**

Skills whose tools already return dict payloads (vmware-monitor, vmware-vks,
vmware-aria, vmware-log-insight, vmware-harden, vmware-debug, vmware-pilot) were
already detected correctly. They gained a test proving it rather than a redundant
call.

### Fixed — narrowing `OSError` did not close the leak it was meant to close

1.8.4 narrowed the `_safe_error` passthrough because bare `OSError` let TLS and
DNS failures reach the agent with hostnames and certificate subjects in them.
That narrowing had no effect on the error it was written for:

```
ssl.SSLCertVerificationError → ssl.SSLError → OSError, ValueError
```

`ValueError` has been on every allowlist since long before 1.8.4, so a
certificate failure kept passing through — the commonest self-signed-certificate
failure in this family, carrying the hostname it was checked against. An
allowlist structurally cannot express "not this one".

Where `ssl.SSLError` can actually surface — the pyVmomi skills — it is now
reduced *ahead* of the allowlist. In the httpx skills TLS arrives wrapped as
`httpx.ConnectError`, and in vmware-avi as `requests.exceptions.SSLError`, so the
guard cannot fire there; in those skills the leak was the raw exception
interpolated into an already-allowlisted `*ApiError`, and that is now authored
text naming the config target and `verify_ssl` instead of the exception.

The missing-password error — this family's most common first-run failure, whose
entire remedy is the environment variable name it carries — keeps its message
through a narrow `ConfigError(OSError)` rather than the base class. Connection
failures are translated at the connection layer into an authored remedy that
names the target and the setting to change, with the raw detail left on
`__cause__` for the server log.

### Also fixed

- **vmware-vks**: the quickstart documented a password variable the code never
  reads — following `README.md` verbatim produced "Password not found". Five
  places, plus six references to a `doctor` command this CLI has never had, two
  descriptions promising fields the tools do not return, and eight teaching
  messages that `RuntimeError` was masking.
- **vmware-nsx**: an error cited `--route-advertisement`; the flag is `--advertise`.
- **vmware-pilot**: `get_workflow_status` told the model to call `approve` — a
  tool the read-only gate withholds — as the required next step; and a hint
  pointed at a filename that could never appear in that message.
- **vmware-aiops**: `vm_task_status` polling a *failed task* returned
  `{"state": "error", "error": ...}` from a successful read, which the new
  detection read as the call itself failing. The field is now `task_error`.
  **This is a breaking change for anything parsing that payload.**
- Several remedies that were still being cut by the 300-character cap the 1.8.4
  notes claimed to have addressed.

### Known and not fixed

`ConnectionError` remains one type from two sources in several skills — a
skill's own authored message and urllib3's `HTTPSConnectionPool(host=..., port=...)`
share it, and an allowlist cannot separate them. vmware-vks is converted; the
rest need their own domain type and are deferred rather than half-done.

## v1.8.4 (2026-07-20) — errors that teach, and tool descriptions a small model can route from

A capability eval was rolled out across the family and asked two open questions:
when a call fails, is the model told enough to fix it, and can it pick the right
tool from the description alone? Both answers were worse than anyone thought, and
in several places the reason was that the measurement was looking somewhere other
than where the model reads.

### Fixed — teaching messages were being discarded on the way to the agent

`_safe_error` reduces unrecognised exceptions to `"<Class>: operation failed."`
so raw API text, credentials in URLs and internal paths cannot reach an agent.
Its allowlist held only the builtin validation errors — so this skill's **own**
domain exceptions, the ones that exist precisely to carry a corrected next step,
had their messages replaced by their class names.

The effect was invisible from the CLI, which prints those messages in full.

The worst case was shared by nine skills: `config.py` raises exactly one
`OSError`, the missing-password error, whose entire remedy is the environment
variable name it names. An agent hitting an unconfigured target received
`OSError: operation failed.` and had nothing to act on. That is the family's most
common first-run failure, and it landed one release after the documented variable
names were corrected — so the message that would have unstuck the operator was
the one being thrown away.

The rule is now the property it always meant: **every exception this skill raises
on purpose passes through**, and only genuinely unplanned ones are reduced.
`RuntimeError` stays reduced — it is the generic catch-all and in several skills
carries raw upstream text.

### Fixed — error messages now carry the correction

Every message that reported a failure without saying how to recover was
rewritten: it names the offending value, gives an imperative remedy, and names
something concrete to act on — a tool that exists, a real CLI command, a config
file, an environment variable. Recovery becomes an instruction-following problem
rather than an inference one, which is what a weak model can still do.

Three classes of defect surfaced while doing it:

- **Remedies that were never delivered.** `_safe_error` truncates with no
  ellipsis, so a message longer than the cap loses its closing sentence
  silently. One message had been shipping at 396 characters against a 300-char
  cap — its remedy had never once reached an agent. Messages now lead with the
  remedy so a long interpolated value truncates the expendable detail instead.
- **Commands that do not exist.** One skill's error hints named a `doctor`
  subcommand it does not have.
- **Tools that do not exist.** A tool description pointed at two sibling-skill
  tools that had been renamed, and another named a tool that had moved to a
  different skill entirely.

### Improved — tool descriptions state when to use them and what to call next

The description is the API for a small model: an unstated routing rule is a
routing rule that does not exist, and a tool with no stated next hop is one the
model stops at. Descriptions now say when to prefer this tool over a sibling,
what shape comes back, the caveat that bites, and which tool to call after.

**Manifest size did not grow.** Descriptions load into every session, so the
routing clauses were paid for by cutting duplicated reference material —
repeated boilerplate, examples that restated the parameter list, and prose
copies of the pagination contract.

### Note

Every tool and CLI command named anywhere in this release was verified against
the live MCP registry and the live command tree, not against documentation.

## v1.8.3 (2026-07-20) — credentials resolve as a pair; documented env vars now exist

### Changed — version alignment

No functional change in this skill. The family release adds an env-var override for the per-target username in the credential-bearing skills; this package has no per-target credentials.

## v1.8.2 (2026-07-20) — the MCP server moves into the package namespace

### Fixed — co-installing two skills broke all but the last one

Every skill shipped its MCP server as a **top-level `mcp_server` package**. Python
has one top-level namespace, so installing any two of them into one environment let
the second overwrite the first — silently, with no error and no warning.

    uv tool install vmware-aiops   ->  49 tools   (correct)
    uv pip  install vmware-aiops   ->  27 tools   (Monitor's read-only server)

vmware-aiops depends on vmware-monitor, so this was not an edge case: **every pip
install hit it**, and the operator got 27 read-only tools where 49 were expected,
with all 35 write tools missing. Docker images, shared MCP hosts and CI runners that
install more than one skill were affected the same way.

The server now lives at `vmware_<skill>/mcp_server/`, a name only this package can
claim. Introduced 2026-02-26; it survived 70 releases because every test ran against
a single package in its own repo, where the local directory shadows site-packages —
the conflict was invisible by construction.

**Migration.** Console scripts are unchanged: `vmware-<skill>` and
`vmware-<skill>-mcp` work exactly as before, as does `"command": "vmware-<skill>",
"args": ["mcp"]` in an MCP client config. Only a direct `python -m mcp_server`
breaks; use `python -m vmware_<skill>.mcp_server`.

### Added — `references/agent-guardrails.md` in every skill

The operating rules for local and small models (Llama 3.3 70B, Qwen, Mistral via
Goose / Ollama / OpenShift AI) existed in two skills. They now ship in all 13, each
with its own tool counts and failure modes, and are linked from every SKILL.md.

## v1.8.1 (2026-07-19) — read-only mode reaches the surfaces that teach it

v1.8.0 put read-only mode in the code and documented it in the README only.
Every other layer was empty, and each serves a different reader: SKILL.md is what
the agent loads, setup-guide is what an operator reads while configuring, `doctor`
is where they verify it took. The gap had two concrete costs.

An agent read SKILL.md, called a write tool the gate had withheld, and got nothing
back — with no way to learn that the absence was a deliberate lockdown rather than
a fault. It reads as a broken tool, so the model retries or hunts for a workaround.

An operator who set the switch had no way to confirm it. The only signal was a line
in the MCP server's start-up log.

### Added — the feature is now documented where each reader looks

SKILL.md, setup-guide and capabilities now cover read-only mode. Pilot's case is
the counter-intuitive one and is called out explicitly: **orchestration is its write
surface.** Read-only withholds 9 of 13 tools, leaving only the 4 query tools — a
read-only pilot cannot author, plan, run, approve, roll back or cancel anything.
Env vars are the only switch here; this package has no config file.

## v1.8.0 (2026-07-18) — read-only mode, working policy defaults, declared environments

Family release driven by [VMware-AIops#31](https://github.com/vmware-skills/VMware-AIops/issues/31),
where an operator running Llama 3.3 70B (Goose / OpenShift AI, on-prem H100) had to
hand-write 17 prompt guardrails to make tool calling reliable. A prompt is advisory — a
model can ignore it. Every guardrail that could move into the harness has.

### Added
- **Read-only mode.** Set `VMWARE_PILOT_READ_ONLY=true` (or the family-wide
  `VMWARE_READ_ONLY=true`) and every write tool is removed from the MCP registry
  at start-up. `list_tools()` never offers them, so the model cannot call what it cannot
  see. **Off by default** — nothing changes unless you turn it on. Fail-closed: if the
  mode is requested but cannot be guaranteed, the server refuses to start rather than
  running open. vmware-pilot reads no config file, so these environment variables are the
  only switch — there is no `read_only:` config key here.
- **Declared environment for policy scoping.** Policy rules scope by environment. Pilot
  owns no targets and no connection, so it registers a constant `local` rather than
  reading `environment:` from a config target the way the connected skills do. Its writes
  land in the local workflow DB; the approval gate on the real change applies downstream,
  in the target skill's process, against that skill's declared environment.

### Changed — migration, read this
- **Approval tiers now actually run.** They shipped in v1.6.0 but the engine only ever
  read `~/.vmware/rules.yaml`, and a fresh install has no such file — so every deny rule,
  maintenance window and approval tier had been inert on every install that never
  hand-authored one. A packaged baseline now loads when you have written no rules of your
  own. Writes at medium risk and above are stamped with their tier in the audit log;
  irreversible work and guest execution against a target declared `production` require a
  named approver via `VMWARE_AUDIT_APPROVED_BY`.
- **`environment:` will become required for writes — no action needed in pilot.** A
  state-changing operation against a target that declares no environment runs with a
  warning today, and the next major release refuses it. That requirement lands on the
  skills that own targets; pilot owns none and reports a constant `local`, so it is
  unaffected either way. Declare `environment:` in the config of each connected skill
  (aiops, monitor, nsx, …) and check what applies before upgrading:
  `vmware-audit policy --operation vm_delete --env <env>`.

### Fixed
- **Policy glob patterns with a leading wildcard silently matched nothing.** A rule written
  `operations: ["*_delete"]` parsed fine, read correctly, and never fired — only a trailing
  `*` was honoured. Now full glob matching, for operations and environments alike.

### Notes
- Requires `vmware-policy>=1.8.0`; publish that package first.
- `vmware-audit policy` reports which rules are in force and where they came from —
  including the case where your rules file exists but failed to parse, which previously
  looked identical to "policy is working".

### Fixed — pre-release review (2026-07-19)

- **`get_skill_catalog` now lists `avi`.** The docs advertise cross-skill AVI workflows
  ("drain server, patch, restore traffic") but the design catalog carried no avi entry,
  so an agent calling `get_skill_catalog` to design exactly that workflow got zero avi
  tools. 13 curated tools added; the catalog is now 69 across 8 skills.
- **Tool and template tables were short.** `capabilities.md` listed 11 of 13 MCP tools
  (missing `review_workflow`, `cancel_workflow`) and 14 of 15 built-in templates
  (missing `investigate_alert`).
- **Removed `config.example.yaml`.** All four keys were inert — `database` and
  `templates_dir` are hardcoded constants with no config or env override, and
  `policy_rules` / `audit_db` belong to vmware-policy. It told operators to copy a file
  to a path nothing reads.

## v1.6.2 (2026-06-24) — MCP Registry registration

Adds the `mcp-name` marker to the README so the package can register on the MCP Registry (踩坑 #31). No functional code changes.

## v1.6.1 (2026-06-24) — version alignment

No functional changes — version bumped to stay aligned with the VMware skill family release.

## v1.5.38 (2026-06-12) — backlog finish: cancel_workflow, templates split

### Added
- **`cancel_workflow` MCP tool** + a terminal `CANCELLED` state. An approval-rejected or cancelled
  workflow can no longer be run — `run_workflow`/`resume_after_approval` refuse it with a teaching error,
  and cancel is itself audited. Closes a gap where a rejected PENDING workflow could still execute. (#7)

### Changed
- Split `templates.py` (1156 lines) into a `templates/` package and the MCP server into `tools/*`, all
  under the 800-line cap; builtin template names/IDs unchanged. (#8)

## v1.5.37 (2026-06-12) — backlog: remove dead states

### Changed
- Removed never-assigned workflow states (`MONITORING`, `COMMITTING`, `BLOCKED_BY_POLICY`) and the
  unreachable `mark_blocked`; verified no persisted state could carry them. (#9)

## v1.5.36 (2026-06-12) — never report work that wasn't performed

### Fixed
- **No-op "completed" workflows eliminated** — with no real dispatcher wired, the executor recorded
  every step as success and marked the workflow COMPLETED. Steps are now `not_executed` and the run
  finishes `dispatch_required` with a pending-step list; `COMPLETED` requires genuine execution.
- **Redacted secrets can't be silently dispatched** — a workflow resumed in a fresh process loaded
  `***` placeholders; dispatch now halts with a teaching error telling the operator to re-source them.
- **Crash-resume no longer skips an in-flight step as done** — a `running` step on resume is marked
  `interrupted` and the run halts with a verify-then-retry/rollback message.
- **Approval gating is now enforced** (not advisory) — ungated destructive workflows are refused
  unless `force=True` (audited).
- Step-ref resolution raises on invalid/forward refs instead of passing a literal placeholder;
  rollback outcomes are persisted; illegal state transitions rejected.

## v1.5.35 (2026-06-10) — security hardening: don't persist secrets; lock down state

### Fixed
- **Workflow params are redacted before SQLite persistence** — passwords/tokens stay
  in memory for the running workflow but are never written to `~/.vmware/workflows.db`.
- **State storage** dir is 0700 and the DB (incl. WAL/SHM) is 0600.
- **Custom-workflow `name`** is validated against path traversal before becoming a
  filename; the workflows dir is created 0700.

This release aligns the whole family back to a single version (1.5.35); vmware-policy and vmware-pilot return to the shared number after sitting at 1.5.22.

## v1.5.22 (2026-05-08)

**Smithery onboarding** — `vmware-pilot` is now installable via Smithery.

- **feat:** Added `Dockerfile` (Python 3.12-slim + uv) for containerized stdio MCP server.
- **feat:** Added `smithery.yaml` declaring stdio transport + config schema for the Smithery registry.
- **feat:** Added `mcp_server/__main__.py` so `python -m mcp_server` works inside the container.
- **align:** Tracks v1.5.22 family bump.

## v1.5.21 (2026-05-08)

**Family alignment** — no source changes in this skill. Skipped v1.5.20 family bump; this is the catch-up release.

- **deps:** Bumped `python-multipart` 0.0.26 → 0.0.27 (transitive, fixes GHSA HIGH DoS via unbounded multipart headers).
- **align:** Tracks family v1.5.20 + v1.5.21 alignment.

## v1.5.19 (2026-05-06)

**Family alignment** — no source changes in this orchestration skill.

- **align:** Catching up to family v1.5.19 (was at v1.5.17). Tracks fixes in vmware-nsx (CRITICAL CLI imports), vmware-vks (ApiClient leak), vmware-harden (Twin indexes + LEFT JOIN report), vmware-policy (approval gate AND→OR + singleton lock). yjs review 2026-05-06.
- **smoke:** Family `scripts/family_smoke.sh` adds Check 3b — recursive `--help` on every subcommand to surface broken lazy imports (CLAUDE.md 踩坑 #27).

## v1.5.17 (2026-05-01)

**v2 architecture follow-ups** — implements 4 of 5 additive gaps identified in the v1.5.16 architecture audit (`docs/architecture-audit-2026-04-30.md`).

- **feat:** New `investigate_alert` template — causal-chain root-cause workflow that codifies the four-criteria completeness check (falsifiability/sufficiency/necessity/mechanism) from the EHE investigation protocol. Round 1 parallel-gathers alarms + events + Aria alerts, then pauses for synthesis. Optional `deep_dive=True` adds a second round of broader gathering.
- **feat:** New `review_workflow` MCP tool — structural sanity check before execution. Detects delete-then-use cycles, ungated destructive operations, placeholder parameters, non-contiguous parallel groups, destructive ops inside parallel groups. Returns `verdict: approved | needs_revision` plus per-finding severity, kind, and message.
- **feat:** `WorkflowStep.group_id` field + `parallel_group(group_id, steps)` helper — siblings sharing a non-empty group_id may be dispatched concurrently by the calling agent. Backward-compatible deserialization for pre-existing workflows.
- **docs:** SKILL.md and `references/integration-patterns.md` now document the dispatch contract explicitly: pilot is the dispatcher (plans, state, approval gates), the calling AI agent is the executor (invokes per-step MCP tools).
- **align:** Family version bump to v1.5.17.

Tests: 75 → 96 passing (4 parallel_group + 7 investigate_alert + 10 review). MCP tools: 11 → 12. Templates: 14 → 15.

## v1.5.16 (2026-04-30)

**Enterprise Harness Engineering alignment** — adapted from the Linkloud × addxai framework articles ([part 1](https://mp.weixin.qq.com/s/hz4W7ILHJ1yz_pG0Z1xP-A), [part 2](https://mp.weixin.qq.com/s/F3qYbyB3S8oIqx-Y4BrWNQ)).

- **docs:** New `docs/architecture-audit-2026-04-30.md` — verifies pilot already follows the v2 Dispatcher + one-shot subagent pattern from EHE; identifies 5 additive gaps tracked as separate work items (G1-G5: investigate template, review gate, parallel step, L5 hooks, dispatch contract docs).
- **align:** Family version bump 1.5.14 → 1.5.16 (skipping 1.5.15 to align with the rest of the family).

## v1.5.14 (2026-04-21)

- Align with VMware skill family v1.5.14 (code review follow-up fixes by @yjs-2026)

## v1.5.13 (2026-04-21)

**Bug fixes from code review 2026-04-20**

- **fix(P0):** `executor.py` — added `_resolve_step_refs()` for step-to-step variable substitution; `plan_and_approve` workflow no longer passes literal `__from_step_0__` as plan_id
- **fix:** `templates.py` — `clone_and_test` now accepts both `memory_mb` and `memory_gb` in change_spec for reconfigure routing (was only checking `memory_mb` while docstring documented `memory_gb`)
- **fix:** `server.py` — `approve()` now rejects empty `approver` parameter with clear error message for audit trail integrity

# VMware Pilot — Release Notes

<!-- weekly-highlights:2026-12-07:start -->
## This week — 7–13 December 2026

Based on main and published releases at the time of this update.

- Source-only catalogue/snapshot updates on main now record Monitor's 36 tools and Network Insight's nine beta reads: 352 companion tools in 14 skills, with 110 curated design entries.
- No new Pilot package was released this week. Installing the existing release does not automatically include this new source metadata.
- The compatibility suite passed; the catalogue does not certify appliance support, human approval or autonomous execution quality.

### 中文

- 主线仅更新目录与快照：记录 Monitor 的 36 个工具及 Network Insight 的九个 beta 只读工具；14 个伴生 skill 共 352 个工具，设计目录精选 110 项。
- 本周未发布新的 Pilot 包，安装现有发布版不会自动取得这次主线元数据。
- 兼容性测试通过；目录不证明真机支持、人工授权或自主执行质量。
<!-- weekly-highlights:2026-12-07:end -->

## v1.5.12 (2026-04-17)

**Bug fix from code review by @yjs-2026**

- **fix:** `rollback()` — persist workflow state after entering ROLLING_BACK and after each rollback step, preventing state inconsistency if process crashes mid-rollback

## v1.5.11 (2026-04-17)

- Align with VMware skill family v1.5.11 (AVI 22.x fixes from @timwangbc)

## v1.5.10 (2026-04-16)

- Security: bump python-multipart 0.0.22→0.0.26 (DoS via large multipart preamble/epilogue)
- Align with VMware skill family v1.5.10

## v1.5.8 (2026-04-15)

- Align with VMware skill family v1.5.8 (NSX/AVI/Aria/AIops bug fixes)

## v1.5.7 (2026-04-15)

- Fix: `plan_and_approve` workflow template used `__from_step_0__` as a literal placeholder string, causing `vm_apply_plan` to receive an invalid plan_id at execution. Executor now resolves `__from_step_N__` (full result) and `__from_step_N.field__` (nested field) references against completed steps' `result` at dispatch time. Also applied to rollback_params.
- Align with VMware skill family v1.5.7

## v1.5.6 (2026-04-15)

- Align with VMware skill family v1.5.6 (AVI bugfixes + packaging hotfix)

## v1.5.5 (2026-04-15)

- Align with VMware skill family v1.5.5

## v1.5.4 (2026-04-14)

- Security: bump pytest 9.0.2→9.0.3 (CVE-2025-71176, insecure tmpdir handling)

## v1.5.0 (2026-04-12)

### Anthropic Best Practices Integration

- **[READ]/[WRITE] tool prefixes**: All MCP tool descriptions now start with [READ] or [WRITE] to clearly indicate operation type
- **Read/write split counts**: SKILL.md MCP Tools section header shows exact read vs write tool counts
- **Negative routing**: Description frontmatter includes "Do NOT use when..." clause to prevent misrouting
- **Broadcom author attestation**: README.md, README-CN.md, and pyproject.toml include VMware by Broadcom author identity (zhouwei008@gmail.com) to resolve Snyk E005 brand warnings

## v1.4.9 (2026-04-11)

- Security: bump cryptography 46.0.6→46.0.7 (CVE-2026-39892, buffer overflow)
- Fix: require explicit "VMware" context in pilot workflow routing triggers
- Fix: clarify vmware-policy compatibility field (Python transitive dep, not required standalone binary)
- Remove stale dist/ build artifacts from git tracking
- Version aligned with VMware skill family (1.4.5 → 1.4.9)

## v1.4.5 — 2026-04-03

- **Security**: bump pygments 2.19.2 → 2.20.0 (fix ReDoS CVE in GUID matching regex)
- **Infrastructure**: add uv.lock for reproducible builds and Dependabot security tracking

## v1.4.0 — 2026-03-29

Initial release. Multi-step workflow orchestration with approval gates for VMware MCP skills.

- 11 MCP tools: design/plan/create/run/approve/rollback/status + discovery
- 4 built-in workflow templates: clone_and_test, incident_response, plan_and_approve, compliance_scan
- Interactive design mode: natural language → draft → edit → confirm → execute
- Custom YAML templates: drop in ~/.vmware/workflows/, hot-reload without restart
- State persistence: SQLite at ~/.vmware/workflows.db, survives restarts
- Approval gates: pause execution for human review before destructive operations
- Rollback: reverse completed steps in order on failure
- Skill catalog: 7 skills, 162 tools available for workflow composition
- blocked_by_policy state: mid-workflow policy denial without auto-rollback
- 32 unit tests
