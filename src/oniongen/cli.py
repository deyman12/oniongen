"""OnionGen CLI: Tor v3 addresses, optionally vanity.

The address is self-authenticating: base32 of the
ed25519 public key, a checksum, and the version byte.
Vanity prefixes cost 32^k tries on average; each
extra character is 32x the work.
"""
import argparse
import os
import sys
import time

from oniongen.ed25519 import public_key
from oniongen.onion_address import onion_address, parse_onion


def generate(prefix: str = ""):
    prefix = prefix.lower()
    if any(c not in "abcdefghijklmnopqrstuvwxyz234567"
           for c in prefix):
        raise ValueError("prefix must be base32 "
                         "(a-z, 2-7)")
    tries = 0
    start = time.time()
    while True:
        seed = os.urandom(32)
        address = onion_address(public_key(seed)).removesuffix(".onion")
        tries += 1
        if address.startswith(prefix):
            return seed, address, tries, time.time() - start


def main(argv=None):
    parser = argparse.ArgumentParser(prog="oniongen")
    sub = parser.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--prefix", default="",
                   help="vanity prefix (base32)")
    v = sub.add_parser("verify")
    v.add_argument("address")
    args = parser.parse_args(argv)
    if args.cmd == "verify":
        result = parse_onion(args.address)
        print("valid" if result else "INVALID")
        return 0 if result else 1
    if len(args.prefix) > 4:
        print("prefixes over 4 chars are impractical "
              "in pure Python (32^k tries)",
              file=sys.stderr)
        return 1
    try:
        seed, address, tries, seconds = generate(args.prefix)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"address: {address}.onion")
    print(f"seed:    {seed.hex()}")
    print(f"({tries:,} tries in {seconds:.1f}s) "
          "Keep the seed private: it is the service key.",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
