import asyncio

from mcp.shared.memory import create_connected_server_and_client_session
from vmware_policy import serve


def call(server, name, args):
    async def run():
        async with create_connected_server_and_client_session(server.mcp._mcp_server) as client:
            return await client.call_tool(name, args)

    return asyncio.run(run())


def check_failure(result, expected):
    assert result.isError is True
    assert isinstance(result.structuredContent, dict), "missing structured failure view"
    view = result.structuredContent["vmware_error"]
    assert expected in view["error"]
    assert view["hint"] is None or isinstance(view["hint"], str)
    # The normalised view must retain the authored error payload.
    assert any(expected in block.text for block in result.content if hasattr(block, "text"))


def test_actual_pilot_failure_and_success_keep_shared_contract(tmp_path, monkeypatch):
    from vmware_pilot.mcp_server import server
    from vmware_pilot.mcp_server.tools import query

    monkeypatch.setenv("OPS_HOME", str(tmp_path))

    class EmptyStore:
        def load(self, workflow_id):
            return None

    monkeypatch.setattr(query, "_get_store", lambda: EmptyStore())
    serve.configure(server.mcp, serve.ServeOptions(skill="pilot"))
    failure = call(server, "get_workflow_status", {"workflow_id": "contract-probe-missing"})
    check_failure(failure, "contract-probe-missing")
    success = call(server, "get_skill_catalog", {})
    assert success.isError is False
    assert "vmware_error" not in (success.structuredContent or {})
