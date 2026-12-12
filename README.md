# Minimum Spanning Tree Blitz: Fastest Solver Wins — make.fun bounty entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/acakacak099-creator/mst-blitz-20261211-repo/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/acakacak099-creator/mst-blitz-20261211-repo/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Python 3.13, standard library only. Reads the graph from `/input/<id>.in`,
writes the exact MST total weight (or -1 when disconnected) to
`/output/<id>.out`.

Kruskal's algorithm tuned for CPU time: the whole input is parsed with
`map(int, data.split())`, each edge is packed into a single int
(`w << 32 | u << 16 | v`) so the sort compares plain ints instead of
tuples, and union-find uses inline path halving with union by size and
an early exit once the tree is complete. Weights and the total stay in
exact Python integers throughout.
