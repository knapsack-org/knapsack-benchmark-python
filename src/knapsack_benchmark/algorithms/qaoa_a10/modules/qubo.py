from __future__ import annotations

import math

import numpy as np

from .qaoa import qaoa


def slack_coefficients(M: int) -> list[int]:
    k = max(1, math.ceil(math.log2(M + 1)))
    return [2 ** j for j in range(k - 1)] + [M - (2 ** (k - 1) - 1)]


def knapsack2qubo(v, w, M, penalty: float = 1.0):
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    M = int(M)
    b = slack_coefficients(M)
    a = np.concatenate([w, b])
    Q = penalty * np.outer(a, a)
    np.fill_diagonal(Q, 0.0)
    c = np.concatenate([-v, np.zeros(len(b))]) + penalty * (a ** 2 - 2 * M * a)
    d = penalty * M ** 2
    return Q, c, d, len(b)


def encode_slack(s: float, M: int) -> np.ndarray:
    k = max(1, math.ceil(math.log2(M + 1)))
    r = M - (2 ** (k - 1) - 1)
    bits = np.zeros(k)
    if s > 2 ** (k - 1) - 1:
        bits[k - 1] = 1
        s -= r
    for j in range(1, k):
        bits[j - 1] = math.floor(s / 2 ** (j - 1)) % 2
    return bits


def energy(Q, c, d, x) -> float:
    return float(x @ Q @ x + c @ x + d)


def solve(v, w, C, penalty, Q, c, d, opts: dict):
    # ## Start : Implementation using the native Matlab "QUBO" and "Knapsack2qubo" modules (MATLAB only) ##
    # qprob = knapsack2qubo(v, w, C, Penalty=penalty);
    # result = solve(qprob, Algorithm=qaoa(NumLayers=opts.layers, NumShots=opts.shots));
    # ## end: Implementation using the native Matlab "QUBO" and "Knapsack2qubo" modules ##
    # ## qubo2sack custom implementation - Start ##
    return qaoa(Q, c, d, opts)
    # ## qubo2sack custom implementation - End##


def decode(x, v, w, C) -> dict:
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    n = v.size
    take = np.round(np.asarray(x)[:n]) > 0
    sol = {
        "items": [int(i) + 1 for i in np.flatnonzero(take)],
        "value": float(v[take].sum()),
        "weight": float(w[take].sum()),
    }
    sol["feasible"] = sol["weight"] <= C
    sol["repaired"] = False
    if not sol["feasible"]:
        sol["repaired"] = True
        ratio = v / w
        while w[take].sum() > C:
            idx = np.flatnonzero(take)
            take[idx[np.argmin(ratio[idx])]] = False
    sol["final_items"] = [int(i) + 1 for i in np.flatnonzero(take)]
    sol["final_value"] = float(v[take].sum())
    sol["final_weight"] = float(w[take].sum())
    return sol
