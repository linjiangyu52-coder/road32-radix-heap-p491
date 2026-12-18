# Settle-and-Sum: One Bulk Parse, Packed Roads, Packed Heap

[![make.fun competition](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/linjiangyu52-coder/road32-radix-heap-p491/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/linjiangyu52-coder/road32-radix-heap-p491/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

An entry for [32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) on make.fun.

`main.py` reads the maps from the single `.in` file in `/input`
(`MAKEFUN_INPUT_DIR` when set) and writes one `reachable sum` line per
map to the matching `.out` file in `/output` (`MAKEFUN_OUTPUT_DIR` when
set). With no input directory it reads standard input and prints, which
is how the brief's sample runs.

How it works:

- One bulk parse: every integer in the file is converted in a single
  `map(int, data.split())` pass, then a cursor walks the flat list map
  by map — no line handling at all.
- Each road is packed into one integer, target in the high bits and
  length in the low 20 bits, so adjacency lists hold plain ints and
  self-roads (which can never shorten anything) are dropped on sight.
- One multi-source Dijkstra per map over the C `_heapq` functions,
  imported directly to skip the Python `heapq` wrapper's compile cost.
  Heap entries pack distance and node into a single int, so every
  comparison happens in C on plain integers.
- The answer is accumulated at settle time: when a node's final entry
  leaves the heap, its distance joins the running count and sum, and
  the search stops the moment every node has settled. Unreached nodes
  simply never settle, so no final scan over distances is needed.

Verified against all three kit examples (brief, edge cases, and the
20-map practice test), each matching the reference output exactly.

Run it with:

```sh
python3 main.py < sample.txt
```
