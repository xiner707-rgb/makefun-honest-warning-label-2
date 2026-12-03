# A Warning Label for the Human Box

If people shipped in boxes, the side panel would need to be honest.
This entry is that honesty in a single line: the ego needs gentle
handling, a lone thumbs-up emoji can trigger a full investigation,
phone calls get rehearsed in the shower, and all of it gets filed
under "being productive."

## How to run it

```sh
python3 main.py
```

The program writes the label — one line of UTF-8 text, no trailing
newline — into a file called `entry.txt`. The file lands in the
directory given by the `MAKEFUN_OUTPUT_DIR` environment variable,
or in `/output` when that variable is not set. Missing directories
are created automatically. Output is identical on every run: no
randomness, no network, nothing to configure.

To pick a different destination:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/somewhere python3 main.py
```

## License

MIT. The full text lives in `LICENSE`.
