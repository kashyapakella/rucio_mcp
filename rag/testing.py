
import subprocess

def run(cmd):
    result = subprocess.run(
        ["docker", "exec", "dev-rucio-1"] + cmd,
        capture_output=True,
        text=True
    )
    return result.stdout.strip(), result.stderr.strip(), result.returncode
def test_get_dataset1():

    out, err, code = run(["rucio", "did", "show", "test:dataset1"])

    assert code == 0, err
    assert "dataset1" in out
    assert "test" in out

    print("PASS. dataset1 exists")

def test_ping():
    out, err, code = run(["rucio", "--version"])

    assert code == 0
    assert len(out) > 0

    print("PASS. ping works")

def test_list_dids():
    out, err, code = run(["rucio", "did", "list", "test:*"])

    assert code == 0
    assert "dataset1" in out
    assert "dataset2" in out

    print("PASS. list dids works")

def test_get_dataset2():

    out, err, code = run(["rucio", "did", "show", "test:dataset2"])

    assert code == 0, err
    assert "dataset2" in out
    assert "test" in out

    print("PASS. dataset2 exists")

def test_missing_dataset():
    out, err, code = run(["rucio", "did", "show", "test:doesnotexist"])

    assert code != 0 or "not found" in (out + err).lower()

    print("PASS. missing dataset handled")

def test_scopes_exist():
    out, err, code = run(["rucio", "scope", "list"])

    assert code == 0
    assert "test" in out
    assert "test2" in out

    print("PASS. scopes exist")

def test_list_dids_test2():
    out, err, code = run(["rucio", "did", "list", "test2:*"])

    assert code == 0
    assert "dataset3" in out
    assert "dataset4" in out

    print("PASS. test2 dids exist")

def test_replica_query():
    out, err, code = run([
        "rucio",
        "replica",
        "list",
        "file",
        "test:dataset1"
    ])

    assert code == 0

    print("PASS. replica query works")

if __name__ == "__main__":
    test_ping()
    test_get_dataset1()
    test_get_dataset2()
    test_missing_dataset()
    test_scopes_exist()
    test_list_dids()
    test_list_dids_test2()
    test_replica_query()

    print("\nAll tests passed")
