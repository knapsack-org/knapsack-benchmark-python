"""Exact 0-1 knapsack by dynamic programming (port of kp_algo_dp_main.m)."""
from __future__ import annotations

import numpy as np


def kp_algo_dp_main(v, w, C, acfg=None, seed=None, mark=None) -> tuple[list[int], dict]:
    """Row best[j] = best value with the items so far and capacity j, O(n*C) time.

    One row is updated per item with NumPy. The backtrack reads a take table with one bit
    per cell (item i strictly improves capacity j), so memory is about n * (C + 1) / 8 bytes
    instead of a full table of values; items and optimum are those of the full table.
    Integer weights and capacity required; settings, seed and phase marks are not used.
    Returns (1-based items, info) with info = {"value": optimum, "operations": n * (C + 1)
    (table cells), "working_memory_bytes": bytes of the arrays}.
    """
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    n = v.size
    C = int(C)
    best = np.zeros(C + 1)
    cand = np.empty(C + 1)
    row = np.zeros(C + 1, bool)
    take = np.zeros((n, (C + 8) // 8), np.uint8)      # bit j of row i: item i + 1 taken at capacity j
    for i in range(n):
        wi = int(w[i])
        if wi > C:
            continue
        k = C + 1 - wi
        np.add(best[:k], v[i], out=cand[:k])          # value with item i at capacities wi..C
        row[:wi] = False
        np.greater(cand[:k], best[wi:], out=row[wi:])
        np.maximum(best[wi:], cand[:k], out=best[wi:])
        take[i] = np.packbits(row)
    items: list[int] = []
    j = C
    for i in range(n - 1, -1, -1):
        if take[i, j >> 3] >> (7 - (j & 7)) & 1:
            items.append(i + 1)                       # 1-based
            j -= int(w[i])
    array_bytes = best.nbytes + cand.nbytes + row.nbytes + take.nbytes + v.nbytes + w.nbytes
    return sorted(items), {"value": float(best[C]), "operations": n * (C + 1),
                           "working_memory_bytes": array_bytes}
