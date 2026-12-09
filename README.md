# ETH Tomorrow: Sharpest Price Call Wins

[![Bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/adzinsyariif/eth-tomorrow-1209/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/adzinsyariif/eth-tomorrow-1209/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty **ETH Tomorrow: Sharpest Price Call Wins**
(`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`).

## The call

`main.ts` writes one deterministic ETH call for tomorrow (10 Dec 2026) to
`/output/entry.txt`: one direction, one catalyst, one exact invalidation
level — no hedging, no second call.

> ETH climbs tomorrow as the Fed hikes 25bp to 4.00–4.25% exactly as priced in and Chair Warsh's press conference confirms the hiking cycle is done. Invalidated if ETH trades below $1,434.00.

Thesis, researched at build time (9 Dec 2026, ~23:30 WIB): ETH ~$1,524
(+7.8% in 24h), bounced +18.6% off the $1,242.70 low of 5 Dec. The Fed
decision lands tonight, 9 Dec, 19:00 UTC (02:00 WIB): a 25bp **hike** to
4.00–4.25% is ~97% priced, so a hike exactly as expected removes the last
uncertainty — and if Chair Warsh's press conference confirms the hiking
cycle is done, ETH climbs tomorrow. Dead if ETH trades below $1,434.00,
the bottom of the $1,434–$1,448 support band.

This is v2. The v1 call was built on a wrong premise (a Fed rate *cut*);
the live consensus is a hike, so v1 was replaced wholesale.

## Run

```sh
node main.ts
# writes /output/entry.txt (1–240 chars, deterministic)
```

No network, no randomness, no input files. Node 22 stdlib only.

## License

MIT — see [LICENSE](LICENSE).
