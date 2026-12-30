"""Minimal official-SDK MCP stdio server used by the canonical-probe regression."""

from mcp.server import MCPServer

server = MCPServer("exact-probe-fixture", version="0.0.1")


@server.tool()
async def ping() -> str:
    """Return a fixed liveness marker."""
    return "pong"


if __name__ == "__main__":
    server.run("stdio")
