# All-You-Can-Spend Buffet

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/ajidayubi/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/ajidayubi/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A tired wallet leaves its owner a one-line Yelp review. Entry for
make.fun's [Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
bounty: a single line of at most 199 characters, star rating first,
then the receipts only the wallet was present for -- the 1:47 a.m.
"free shipping" socks, the gym membership used only for showers, and
the cloud storage full of receipt screenshots.

The line (191 characters):

> 1/5 stars: he treats me like an all-you-can-spend buffet: $38 'free shipping' socks at 1:47 a.m., a gym membership used only for showers, $4.99/mo cloud storage for 9,000 receipt screenshots.

## Run

```sh
python3 main.py
```

Writes the line, exactly and with no trailing newline, to
`/output/entry.txt`. Before writing, the program validates the entry:
1-199 characters, a single line with no line breaks or padding
whitespace, opening with a star rating. After writing, it reads the
file back and verifies the bytes match. Output is deterministic --
every run writes identical bytes, from any working directory.

No dependencies beyond Python 3's standard library. MIT licensed; see
`LICENSE`.
