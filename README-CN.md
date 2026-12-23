> 源码更新：伴生快照纳入 AIops 2.6.0 的七个 LCM 工具（AIops 68 项、伴生工具共 359 项）。真实 ESXi 升级执行尚待验收，详见 AIops 发布说明。

MCP 接入：[定位、连接方式、安全与审计指南](https://github.com/vmware-skills/marketplace/blob/main/docs/mcp-guide-CN.md)。

<!-- mcp-name: io.github.vmware-skills/vmware-pilot -->

# VMware-Pilot

<!-- weekly-highlights:2026-12-07:start -->
## 本周更新 — 2026 年 12 月 7–13 日

以下区分截至本次更新时的主线改动与已发布内容。

- 主线已更新伴生目录与快照；各 skill 的数量见 capabilities 引用，设计目录只提供精选条目。
- 本周未发布新的 Pilot 包，安装现有发布版不会自动取得这次主线元数据。
- 兼容性测试通过；目录不证明真机支持、人工授权或自主执行质量。

详见[发布说明](RELEASE_NOTES.md)。
<!-- weekly-highlights:2026-12-07:end -->

<a id="readme-overview"></a>

编排多步骤 VMware 工作，并明确展示执行状态。

[English](https://github.com/vmware-skills/VMware-Pilot/blob/main/README.md) · 简体中文

社区维护 · MIT 开源 · 非 VMware/Broadcom 官方产品。

[![24 秒调查示意演示](https://raw.githubusercontent.com/vmware-skills/marketplace/main/assets/demos/vmware-skills-zh.gif)](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-zh.mp4)

GIF 使用合成数据；视频包含脱敏的历史截图。[下载家族 AI 配音介绍（约 3 分钟）](https://github.com/vmware-skills/marketplace/releases/download/demos-2026-11-13-operations/vmware-skills-zh.mp4)

<a id="readme-capabilities-and-workflows"></a>

## 能解决什么问题？

- 通过模板或明确的定义构建工作流。
- 跟踪检查点、步骤结果与可恢复状态。
- 把专业操作交给对应 MCP 服务。

<a id="readme-quick-start"></a>

## 快速开始

安装已发布 CLI，并查看可用命令：

```sh
uv tool install vmware-pilot==2.6.0
vmware-pilot --help
```

需要 uv 与 Python >=3.10。远程查询前，在本地配置目标与凭据。[配置指南](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/setup-guide.md)。

完成本地配置后可一键安装：[Claude Desktop 扩展（.mcpb）](https://github.com/vmware-skills/VMware-Pilot/releases/download/v2.6.0/vmware-pilot-2.6.0.mcpb) · [在 VS Code 中安装](https://insiders.vscode.dev/redirect/mcp/install?name=vmware-pilot&config=%7B%22type%22%3A%22stdio%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--from%22%2C%22vmware-pilot%3D%3D2.6.0%22%2C%22vmware-pilot-mcp%22%5D%7D)。两者运行同一个固定的 2.6.0 版本。桌面扩展默认只提供只读工具，需要写操作时把“Tools to offer”改为 `all`。

Agent 宿主安装见本模块的[配置指南](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/setup-guide.md)，以及 [Cursor、Codex、Gemini CLI、Cline 与本地模型示例](https://github.com/vmware-skills/marketplace/blob/main/docs/agent-hosts-CN.md)。WorkBuddy 用户可在 [SkillHub](https://skillhub.cn) 搜索 `vmware-pilot` 安装技能，并按 [WorkBuddy 说明](https://github.com/vmware-skills/marketplace/blob/main/docs/agent-hosts-CN.md#workbuddy) 注册 MCP。

选模型可用[共享模型自测流程](https://github.com/vmware-skills/marketplace/blob/main/model-fit/RUNNER-CN.md)：统一任务、复核质量与安全，再按任务组选择最小已测通过配置；不代表生产质量保证。

### 本地主机就绪预览（未发布）

源码 checkout 新增 `uv run --locked vmware-pilot host-readiness --mode live_patch --facts-json '{}'`，报告输入声明、证据缺口和阻断项，始终不生成执行步骤或自动回退。[参数与示例](skills/vmware-pilot/references/detailed-guide-CN.md#本地主机就绪预览未发布)。

<a id="readme-safety-and-audit"></a>

## 使用边界

需要工作流所用的配套 MCP 可执行程序。确认步骤由调用者控制，不是独立人工审批；回滚只能尽力执行。

<a id="readme-mcp-configuration"></a> <a id="readme-troubleshooting"></a> <a id="readme-reference"></a>

## 详细文档

- [能力范围](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/capabilities.md)
- [CLI 用法](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/cli-reference.md)
- [Agent 使用约束](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/agent-guardrails.md)
- [详细用法与架构](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/references/detailed-guide-CN.md)
- [MCP 启动配置](https://github.com/vmware-skills/VMware-Pilot/blob/main/.mcp.json)
- [唯一技能指令正本](https://github.com/vmware-skills/VMware-Pilot/blob/main/skills/vmware-pilot/SKILL.md)

<a id="readme-companion-skills"></a>

属于 [VMware Skills 家族](https://github.com/vmware-skills/marketplace/blob/main/README-CN.md)：15 个 skill、14 个 MCP server 与一个共享 Policy 库。如果对你有用，欢迎 Star 家族门户。

<a id="readme-license"></a>

[问题与反馈](https://github.com/vmware-skills/VMware-Pilot/issues) · [MIT](https://opensource.org/license/mit/)

测试：[本地测试与验收边界](TESTING-CN.md)。
