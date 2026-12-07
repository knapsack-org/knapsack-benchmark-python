from __future__ import annotations

import math

import numpy as np

from .greedy import greedy  # noqa: F401  (used by the commented greedy block)


def slack_coefficients(M: int) -> list[int]:
    k = max(1, math.ceil(math.log2(M + 1)))
    return [2 ** j for j in range(k - 1)] + [M - (2 ** (k - 1) - 1)]


def knapsack2qubo_a10(v, w, M, penalty: float = 1.0):
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    M = int(M)
    b = slack_coefficients(M)
    a = np.concatenate([w, b])
    Q = penalty * np.outer(a, a)
    np.fill_diagonal(Q, 0.0)
    c = np.concatenate([-v, np.zeros(len(b))]) + penalty * (a ** 2 - 2 * M * a)
    d = penalty * M ** 2
    # ## Start : greedy search (modules/greedy.py: copy of qubo_a10's greedy, formerly qc) ##
    # greedy_items, _ = greedy(v, w, M)
    # ## End : greedy search ##
    return Q, c, d, len(b)
