# usbledger

Linux USB inventory and snapshot diff tool that records device IDs without serial numbers or private identifiers.

## Features

- Lists USB vendor/product IDs and descriptive names from sysfs
- Compares two saved inventories to show added and removed devices
- Never reads or stores USB serial numbers
- Read-only and dependency-free

## Usage

```bash
python3 main.py scan
```

Python 3.10+; no third-party Python packages are required. Requires Linux sysfs USB device information.

## Self-test

```bash
python3 main.py --self-test
```

The self-test uses synthetic fixtures and does not access or modify real devices.

## Files

- `main.py` — application and self-test.
- `assets/flow.svg` — animated project mark.
- `LICENSE` — MIT.

## License

MIT. See [LICENSE](LICENSE).
