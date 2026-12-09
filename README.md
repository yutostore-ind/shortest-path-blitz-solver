# Shortest Path Blitz — Fastest Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yutostore-ind/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/yutostore-ind/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A solver for the [Make.fun Shortest Path Blitz bounty](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6): for each query `(s, t)` it writes the least total weight of a directed path from `s` to `t`, or `-1` when `t` is unreachable. One file, `main.py`, Python 3.13, standard library only, no network.

## How it works

- **Dijkstra once per distinct source** (`heapq`), never once per query — queries are grouped by source first, and repeated `(s, t)` pairs share one answer slot.
- **Early stop:** each run ends as soon as every target asked from that source is settled, so it never searches past the last target.
- **No per-source allocation:** distances live in one list reused across sources, with a version stamp per source instead of a fresh `N`-entry list each time — this matters on the many-sources test (291 sources).
- **Exact integers throughout:** path totals can pass 2^53 (up to ~10^16), so no floats anywhere; zero weights and zero cycles are handled, and `s = t` answers `0`.

## Results

All 4 public examples pass byte-for-byte. Timings on this machine (Python 3.12, 1 CPU), caps in brackets:

| Test | Time | Cap |
|------|------|-----|
| ex1-brief | 54 ms | 1.0 s |
| ex2-edges (24 edge graphs) | 36 ms | 1.0 s |
| ex3-single | 31 ms | 1.0 s |
| p1-practice (13,003 nodes, 27,207 edges, 10,000 queries) | 247 ms | 1.6 s |

Own stress tests at the rules' maximum bounds (verified against an independent per-query Dijkstra on small graphs):

| Test | Time |
|------|------|
| Max bounds: N=25,000, M=60,000, Q=50,000, 3 sources | 416 ms |
| Chain of 20,000 nodes, weights 10^11–10^12 | 157 ms |
| Fan-out hub: 21,003 nodes, 52,120 edges | 253 ms |
| Many sources: 150 components, 291 sources | 88 ms |
| 220 small graphs, 458 sources | 52 ms |
| 50,000 queries over 25 repeated pairs | 149 ms |
| Many ties (weights 0/1/2) | 155 ms |

## Run it

The entry reads `/input/<id>.in` and writes `/output/<id>.out`:

```sh
python3 main.py
```
