# Your Wallet the Day After Payday: One Honest Line

[![make.fun · u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/kiko719/wallet-payday-kiko/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/kiko719/wallet-payday-kiko/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

Entry for the make.fun bounty [Your Wallet the Day After Payday: One Honest Line](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22): one line of at most 200 characters, in the wallet's own voice, naming the exact thing that emptied it the day after payday.

## The line (140/200 characters)

> I survived payday, rent, and your cousin's wedding envelope; what killed me was three 'free trials' all remembering my card number at 3 a.m.

The angle: the wallet survived the big, expected hits — payday itself, rent, even a cousin's wedding envelope — and was finished off by something small and specific: three forgotten free trials all charging the same card at 3 a.m.

## Run

```bash
python3 main.py
```

Standard library only. The program validates the line (single line, at most 200 characters, single spaces, payday/rent/free-trials/3 a.m. anchors present), writes it exactly — with no trailing newline — to `/output/entry.txt`, then reads the bytes back and fails loudly if they differ.

## License

MIT — see [LICENSE](LICENSE).
