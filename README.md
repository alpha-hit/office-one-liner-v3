# Office One-Liner v3 — the reply-all that outgrew the product

[![competition](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/alpha-hit/office-one-liner-v3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/alpha-hit/office-one-liner-v3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for [The Office One-Liner Open](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f) on make.fun — one sentence, computed from its own numbers.

> I replied-all asking to be removed from the thread, and 63 colleagues replied-all to agree — the thread now has more contributors than our flagship product, and it still ships nothing.

## How it works

`main.py` computes the line from the thread's own arithmetic — 7 teams × 9 colleagues = 63 people agreeing by reply-all, against 41 contributors on the flagship product — then checks it is a single sentence under 200 characters, prints it, and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Run

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py  # also writes entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
