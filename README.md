# OnionGen

Generate Tor v3 onion addresses, with an optional vanity prefix. The address encodes the ed25519 public key, so it is self-authenticating.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/oniongen.git
```

## Usage

```bash
oniongen generate
oniongen generate --prefix lab
oniongen verify <address>.onion
```

## Notes

- Vanity cost is 32^k tries for a k-character prefix; at roughly 400 tries/second in pure Python, 3 characters takes a minute or two and 4 can take the better part of an hour.
- The printed seed is the service secret. Anyone holding it can impersonate the service.

## License

MIT
