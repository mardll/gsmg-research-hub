#!/usr/bin/env python3
"""Independent mathematical audit of the K3 combination ranking/partition.

This checks the combination rank-to-triple map used by the RBB K3 workflow.
It does not repeat the 53,367,488 cryptographic derivations.
"""
from bisect import bisect_right
from itertools import combinations
from math import comb
import json


def unrank_all(n: int):
    cumulative = [0]
    for i in range(n - 2):
        cumulative.append(cumulative[-1] + comb(n - 1 - i, 2))
    total = cumulative[-1]
    out = []
    for rank in range(total):
        i = bisect_right(cumulative, rank) - 1
        residual = rank - cumulative[i]
        j = i + 1
        while True:
            block = n - 1 - j
            if residual < block:
                break
            residual -= block
            j += 1
        out.append((i, j, j + 1 + residual))
    return out


def main():
    checks = {}
    for n in range(3, 11):
        observed = unrank_all(n)
        expected = list(combinations(range(n), 3))
        assert observed == expected, f"unranking mismatch at n={n}"
        assert len(observed) == comb(n, 3)
        checks[str(n)] = len(observed)

    total = comb(544, 3)
    intervals = [(total * shard // 20, total * (shard + 1) // 20)
                 for shard in range(20)]
    assert intervals[0][0] == 0
    assert intervals[-1][1] == total
    assert all(intervals[k][1] == intervals[k + 1][0]
               for k in range(19))
    assert sum(end - start for start, end in intervals) == total

    print(json.dumps({
        "status": "PASS",
        "small_n_matches_itertools": checks,
        "edge_positions": 544,
        "triples_per_join": total,
        "shards": 20,
        "intervals_contiguous_disjoint_exhaustive": True,
        "total_width": sum(end - start for start, end in intervals),
        "width_range": [min(b-a for a,b in intervals),
                        max(b-a for a,b in intervals)]
    }, indent=2))


if __name__ == "__main__":
    main()
