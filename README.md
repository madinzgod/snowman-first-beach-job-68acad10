# Snowman on His First Beach Job: The Melting Ice Cream Seller

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/competitions/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10)

One original square picture for the make.fun bounty
`u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10`:
a snowman on his first day as a beach ice-cream seller, bravely giving a
thumbs-up and grinning through the blazing sun while he melts into a puddle
around his cart — holding out a triple-scoop cone that is melting just as
fast as he is.

## How it works

- `entry.jpg` — the artwork: 1024×1024 JPEG, under the 1 MiB gate.
- `main.py` — validates the JPEG (magic bytes, SOF dimensions exactly
  1024×1024, size ≤ 1,048,576 bytes, end marker present), then copies it
  byte-for-byte to `/output/entry.png` as the program harness requires.

Run it with:

```sh
python3 main.py
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
