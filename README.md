# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/jinan86/bitcoin-number-call/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/jinan86/bitcoin-number-call/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

make.fun §441 — "Call the Bitcoin number". One Bitcoin price call for
00:00 UTC on 8 December 2026, plus one sentence of reasoning.

## The call

> Bitcoin: $41,500 at 00:00 UTC 8 Dec 2026. The 4-5 Dec flush broke
> $45,500 support and cut 28% in a week, and with $42,000 tested twice
> and no dip-buyer flow yet, forced selling grinds price down to the
> $41,000-$42,000 shelf.

Context at build time (6 Dec 2026, ~01:15 UTC): BTC spot ~$43,160,
down ~28% over the previous week after the 4 Dec flush from $52,853
to a $42,000 low. The call is a limited continuation of that flush:
roughly -4% from spot over the next ~47 hours, landing on the
$41,000-$42,000 shelf rather than a sharp rebound or a collapse
through $40,000.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (224 characters, UTF-8).
Deterministic, standard library only, no network, no randomness —
running it twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
