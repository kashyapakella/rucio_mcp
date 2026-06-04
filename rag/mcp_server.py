
import subprocess
from fastmcp import FastMCP

mcp = FastMCP("Test Server")


@mcp.tool
def ping() -> str:
    """A command to test that the MCP server is connected"""
    return "pong"


@mcp.tool
def rucio_ping() -> str:
    """Ping Rucio dev instance"""

    result = subprocess.run(
        ["docker", "exec", "dev-rucio-1", "rucio", "--version"],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return "pong"
    else:
        return result.stderr


if __name__ == "__main__":
    mcp.run()
