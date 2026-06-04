
from rucio_mcp_server import rucio_ping


def test_rucio_ping():
    assert(rucio_ping() == "40.0.0")


