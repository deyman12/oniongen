import sys
sys.path.insert(0, "src")
from oniongen.cli import generate
from oniongen.onion_address import parse_onion


def test_generate_and_verify():
    seed, address, tries, _ = generate("a")
    assert address.startswith("a")
    assert parse_onion(address + ".onion")
    assert len(address) == 56


def test_bad_prefix():
    try:
        generate("hello!")
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
