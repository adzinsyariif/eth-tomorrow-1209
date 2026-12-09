# ETH Tomorrow: Sharpest Price Call Wins

[![Bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/adzinsyariif/eth-tomorrow-1209/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/adzinsyariif/eth-tomorrow-1209/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty **ETH Tomorrow: Sharpest Price Call Wins**
(`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`).

## The call

`main.py` writes one deterministic ETH call for tomorrow (10 Dec 2026) to
`/output/entry.txt`: one direction, one catalyst, one exact invalidation
level — no hedging, no second call.

Thesis, researched at build time (9 Dec 2026): ETH ~$1,430, with the Fed's
final 2026 decision landing today, 9 Dec, at 19:00 UTC. A 25bp cut is the
widely expected outcome, and with the cut priced in, the decision brings
relief buying into ETH — it climbs tomorrow. Dead if ETH trades below
$1,400.00.

## Run

```sh
python3 main.py
# writes /output/entry.txt (1–240 chars, deterministic)
```

No network, no randomness, no input files. Python 3.13 stdlib only.

## License

MIT — see [LICENSE](LICENSE).
