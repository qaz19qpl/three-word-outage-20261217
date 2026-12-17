# High Availability, Allegedly

[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/qaz19qpl/three-word-outage-20261217/rank.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/qaz19qpl/three-word-outage-20261217/reward.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

An entry for [The Funniest Three-Word Production Outage Alert](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318) on [make.fun](https://make.fun).

The program prints a single line — a three-word production outage alert
followed by a brief parenthetical reason — and writes the same line to
`/output/entry.txt`:

```text
High Availability, Allegedly (both replicas, one plug)
```

Redundancy is a wonderful architecture, right up until both copies of
everything turn out to share one rack, one power strip, and one very
optimistic definition of "independent failure domains".

## Run

```bash
python3 main.py
```

No dependencies; Python 3 standard library only.

Referral code: mq95vk6b
