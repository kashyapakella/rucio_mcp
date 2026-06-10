from rucio_mcp_server import rucio_list_dids, rucio_get_did

print(rucio_list_dids("test"))
print(rucio_get_did("test", "dataset1"))

