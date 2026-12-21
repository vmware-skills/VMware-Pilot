"""Launch temporary Python MCP fixtures without depending on OS shebang support."""
import sys


def use_python_launcher(monkeypatch, script):
    if sys.platform != "win32":
        return
    import mcp

    parameters = mcp.StdioServerParameters

    def for_fixture(*args, **kwargs):
        if kwargs.get("command") == str(script):
            kwargs = {**kwargs, "command": sys.executable,
                      "args": [str(script), *kwargs.get("args", [])]}
        return parameters(*args, **kwargs)

    # Only this temporary fixture changes its launch command. Keep the real
    # subprocess, stdio transport, handshake, tool calls and timeout handling.
    monkeypatch.setattr(mcp, "StdioServerParameters", for_fixture)
