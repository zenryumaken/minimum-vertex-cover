# minimum-vertex-cover

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zenryumaken/minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zenryumaken/minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum vertex cover solver in pure Python 3.13 (stdlib only). For each graph in a batch it writes the size of a minimum vertex cover — the fewest vertices such that every edge has at least one end among them.

## Run it

```sh
python3 main.py
```

With no arguments it reads `/input/<id>.in` and writes `/output/<id>.out` (the only file in `/input`), or `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when those are set. Standard input is never read and standard output is never used in grading.

Input format: line 1 is `T` (1 to 64 graphs). Each graph is a line `N M` (N from 1 to 40 vertices, numbered 0 to N-1, then M edge lines), then M lines `u v`. Edges are undirected and may be listed more than once, in either order; a repeated edge is still one edge. Output: one line per graph, in input order, the exact minimum vertex cover size.

## How it wins

Minimum vertex cover is solved as `N - (maximum independent set)`. Each connected component is solved apart: a least-neighbours-first greedy independent set gives the incumbent, then a bitmask branch-and-bound proves optimality — degree-0/1 vertices are always taken, a greedy clique cover of the vertices left bounds how much the independent set can still grow (the bound computation stops as soon as it can no longer prune), and branching drops or takes a most-degree vertex (on dense graphs, average degree at least 21, it branches on a least-degree vertex instead, which measured faster there). Input is tokenised at C speed (`bytes.split()` + `map(int, ...)`), and the answer goes out with unbuffered `os.write` followed by `os._exit(0)`, skipping interpreter shutdown the do-nothing control never pays. The search is fully deterministic: no clocks, no randomness, no unordered iteration.

---

<sub>Entered on [make.fun](https://make.fun/?ref=eeggzeyh&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
