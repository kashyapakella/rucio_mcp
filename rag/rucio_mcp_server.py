import subprocess
from fastmcp import FastMCP
from storage import record_interaction

from prometheus_client import Counter, Histogram, start_http_server
import time

mcp = FastMCP("Rucio MCP")

TOOL_CALLS = Counter("rucio_tool_calls", "Number of tool calls", ["tool"])
TOOL_ERRORS = Counter("rucio_tool_errors", "Number of failed tool calls", ["tool"])
TOOL_LATENCY = Histogram("rucio_tool_latency_seconds", "Latency of tool calls", ["tool"])

start_http_server(8000)


def run(cmd: list[str]):
    start = time.time()

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    latency = time.time() - start
    return result.stdout, result.stderr, result.returncode, latency

def is_success(code: int, stderr: str) -> bool:
    """
    Option 1 fix:
    treat known CLI errors as failures even if exit code is 0
    """
    if code != 0:
        return False

    error_signals = [
        "error",
        "exception",
        "not found",
        "failed",
        "usage"
    ]

    stderr_lower = stderr.lower()

    if any(sig in stderr_lower for sig in error_signals):
        return False

    return True


def log(tool_name, question, output, stderr, code):
    record_interaction(
        question=question,
        tool_name=tool_name,
        result=output,
        success=is_success(code, stderr)
    )


@mcp.tool()
def rucio_ping() -> str:
    TOOL_CALLS.labels("rucio_ping").inc()

    stdout, stderr, code, latency = run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "--version"
    ])

    TOOL_LATENCY.labels("rucio_ping").observe(latency)

    output = stdout if code == 0 else stderr

    if not is_success(code, stderr):
        TOOL_ERRORS.labels("rucio_ping").inc()

    log("rucio_ping", "Can Rucio be pinged?", output, stderr, code)

    return output


@mcp.tool()
def rucio_list_dids(scope: str) -> str:
    TOOL_CALLS.labels("rucio_list_dids").inc()

    stdout, stderr, code, latency = run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "did", "list", f"{scope}:*"
    ])

    TOOL_LATENCY.labels("rucio_list_dids").observe(latency)

    output = stdout if code == 0 else stderr

    if not is_success(code, stderr):
        TOOL_ERRORS.labels("rucio_list_dids").inc()

    log(
        "rucio_list_dids",
        f"List DIDs in scope {scope}",
        output,
        stderr,
        code
    )

    return output


@mcp.tool()
def rucio_get_did(scope: str, name: str) -> str:
    TOOL_CALLS.labels("rucio_get_did").inc()

    stdout, stderr, code, latency = run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "did", "show", f"{scope}:{name}"
    ])

    TOOL_LATENCY.labels("rucio_get_did").observe(latency)

    output = stdout if code == 0 else stderr

    if not is_success(code, stderr):
        TOOL_ERRORS.labels("rucio_get_did").inc()

    log(
        "rucio_get_did",
        f"Get DID {scope}:{name}",
        output,
        stderr,
        code
    )

    return output


@mcp.tool()
def rucio_list_replicas(scope: str, name: str) -> str:
    TOOL_CALLS.labels("rucio_list_replicas").inc()

    stdout, stderr, code, latency = run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "replica", "list", "file",
        f"{scope}:{name}"
    ])

    TOOL_LATENCY.labels("rucio_list_replicas").observe(latency)

    output = stdout if code == 0 else stderr

    if not is_success(code, stderr):
        TOOL_ERRORS.labels("rucio_list_replicas").inc()

    log(
        "rucio_list_replicas",
        f"List replicas for {scope}:{name}",
        output,
        stderr,
        code
    )

    return output


@mcp.tool()
def rucio_list_scopes() -> str:
    TOOL_CALLS.labels("rucio_list_scopes").inc()

    stdout, stderr, code, latency = run([
        "docker", "exec", "dev-rucio-1",
        "rucio", "list-scopes"
    ])

    TOOL_LATENCY.labels("rucio_list_scopes").observe(latency)

    output = stdout if code == 0 else stderr

    if not is_success(code, stderr):
        TOOL_ERRORS.labels("rucio_list_scopes").inc()

    log(
        "rucio_list_scopes",
        "List all scopes",
        output,
        stderr,
        code
    )

    return output


if __name__ == "__main__":
    print("Starting Rucio MCP server and metrics on :8000")
    mcp.run()