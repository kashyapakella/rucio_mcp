import subprocess
from fastmcp import FastMCP

mcp = FastMCP("Rucio MCP")


def run(cmd: list[str]) -> str:
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )
    return result.stdout if result.returncode == 0 else result.stderr


@mcp.tool()
def rucio_ping() -> str:
    """Ping Rucio dev instance"""
    return run(["docker", "exec", "dev-rucio-1", "rucio", "--version"])


@mcp.tool()
def rucio_list_dids(scope: str) -> str:
    """List datasets/files in a given scope."""
    return run(["docker", "exec", "dev-rucio-1", "rucio", "list-dids", scope])


@mcp.tool()
def rucio_get_did(scope: str, name: str) -> str:
    """Get metadata about a dataset or file."""
    return run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "get-did", scope, name
    ])


@mcp.tool()
def rucio_list_replicas(scope: str, name: str) -> str:
    """Show storage locations of a dataset."""
    return run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "list-replicas", f"{scope}:{name}"
    ])

@mcp.tool()
def rucio_list_scopes():
    return run(["docker", "exec", "dev-rucio-1", "rucio", "list-scopes"])

if __name__ == "__main__":
    mcp.run()