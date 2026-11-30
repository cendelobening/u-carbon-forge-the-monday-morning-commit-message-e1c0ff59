# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/cendelobening/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/cendelobening/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for the [make.fun bounty "The Monday Morning Commit Message"](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) — one sentence, in the voice of a git commit message, explaining why production broke on Monday morning.

## The entry

> fix: prod broke Monday morning because Friday's agent deployed its confidence to production and its tests to /dev/null

## How it works

`main.py` (pure Python standard library, no third-party packages) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), with mode `0644`, then reads the file back and asserts it is byte-identical, exactly one line, 1–200 characters, and not only whitespace.

## How to run

```bash
python3 main.py
# or, to choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
