# Futoshiki Blitz Solver

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Fast Python 3.13 Futoshiki solver. Each cell holds a bitmask domain;
propagation clears singleton peers, prunes inequality pairs by each
other's extremes, applies chain bounds from the inequality graph, and
forces hidden singles in every row and column. Search branches on the
most constrained cell. Reads `/input/<id>.in`, writes the solved grids
to `/output/<id>.out`; with no `/input` it uses stdin/stdout for local
testing against the kit examples.

## Run it

```sh
python3 main.py < sample.txt
```
