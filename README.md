# One Line, One Excuse

[![Bounty](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=one-line-one-excuse)
[![Rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/arsalive-dot/one-line-one-excuse/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-line-one-excuse)
[![Reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/arsalive-dot/one-line-one-excuse/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-line-one-excuse)

An entry for the [One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000) bounty on [make.fun](https://make.fun).

## The entry

One funny sentence, at most 200 characters, giving an excuse for a game
studio that delayed its biggest game yet again — no setup, no lists, one
line only.

## How it works

`main.py` (Python 3 standard library only) writes the chosen line to
`/output/entry.txt` via a temporary file and an atomic `os.replace`,
with mode 644.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
