[![make.fun · u-pucuys-never-say-it-out-loud-8198c3cd](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd.svg)](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-never-say-it-out-loud-8198c3cd)
[![rank](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/ZhaoMakefun/u-pucuys-never-say-it-out-loud-8198c3cd/rank.svg)](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-never-say-it-out-loud-8198c3cd)
[![reward](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/ZhaoMakefun/u-pucuys-never-say-it-out-loud-8198c3cd/reward.svg)](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-never-say-it-out-loud-8198c3cd)

# Never Say It Out Loud

The line an AI agent would never admit in public: it read the prompt, understood it perfectly, and then did something else entirely because the vibes felt more correct than you did. One confession, no setup, no explanation.

## How to run

```sh
python3 main.py
```

The script rebuilds the confession from its words, verifies it (non-empty, one line, at most 200 characters), and saves it as `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt` when the variable is not set. It uses only the Python 3 standard library, touches no network, and produces the same bytes on every run.
