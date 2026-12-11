# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/LBQNB666/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/LBQNB666/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

An exact single-source shortest path solver in Python 3.13 (standard library only), entered in the [Shortest Path Blitz bounty on make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

It reads one case from `/input/<id>.in` and writes one exact answer per query to `/output/<id>.out` (-1 when unreachable; distances are exact integers, never floats). Queries are grouped by source and each distinct source gets one Dijkstra run that stops once its targets are all settled; the distance array is allocated once and only touched entries are reset between sources. Heap entries pack (distance, node) into one integer. When every edge weight is at most 64, the search switches to Dial's bucket Dijkstra with circular buckets.

Local grade: 4/4 public examples pass, score 100 (official `grade-local`).
