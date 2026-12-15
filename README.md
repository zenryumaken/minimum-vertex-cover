# Minimum Vertex Cover: Fast Exact Graph Kernel

[![competition](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zenryumaken/minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zenryumaken/minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 undirected graphs
(N <= 40), pure Python standard library, least CPU wins.

Solver: component split; MIS-form reductions (degree 0/1, degree-2 folding);
Koenig bipartite shortcut via maximum matching; branch-and-reduce for sparse
cores; BBMC max-clique colour-sort bound on the complement for dense cores;
greedy + (1,2)-swap incumbent. Reads `/input/<id>.in`, writes
`/output/<id>.out`.
