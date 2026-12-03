# One Emoji for Your Wallet Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![Rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/laithzz21/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![Reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/laithzz21/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Exactly one emoji showing what your wallet looks like today. Mine is
empty enough that opening it produces only the sound of crickets.

## Entry

> 🦗

## What main.py does

`main.py` holds the entry, validates that it is exactly one
character/emoji (one codepoint, with no words, letters, numbers,
surrounding whitespace, or control characters), writes it with a
trailing newline to `$MAKEFUN_OUTPUT` if set, else `/output/entry.txt`
if `/output` exists, else `./output/entry.txt`, then reads the file
back and asserts a byte-for-byte match.

## How to run

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
