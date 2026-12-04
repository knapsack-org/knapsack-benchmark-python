from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from ....helpers.rng import lcg, mround, seed_state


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


@dataclass
class TabuStats:
    iterations: int
    restarts: int
    tenure: int
    move_evaluations: int
    array_bytes: int = 0


def stats(best, iterations, opts, v, w, C, Q, c, d, working_memory_bytes):
    n = len(v)
    Wb = float(np.asarray(w, float) @ best)
    x = np.concatenate([best, encode_slack(max(0.0, C - Wb) * (Wb <= C), int(C))])
    total_iter = int(sum(iterations))
    tenure = opts["tenure_min"] + mround(n / 10)
    return x, energy(Q, c, d, x), TabuStats(total_iter, len(iterations), tenure, total_iter * n,
                                            working_memory_bytes)


def solve(v, w, C, penalty, Q, c, d, opts: dict):
    v = np.asarray(v, float)
    w = np.asarray(w, float)
    n = v.size
    max_iter = opts["max_iter_factor"] * n
    stall_limit = opts["stall_factor"] * n
    tenure = opts["tenure_min"] + mround(n / 10)
    state = seed_state(opts["seed"])

    # ## qubo2sack custom implementation - Start ##
    best = np.zeros(n)
    best_e = 0.0
    iters = []
    for _ in range(opts["restarts"]):
        u, state = lcg(state, n)
        x = (u < 0.5).astype(float)
        W, V = float(w @ x), float(v @ x)
        e = -V + penalty * max(0.0, W - C) ** 2
        run_best = e
        if e < best_e:
            best_e, best = e, x.copy()
        tabu_until = np.zeros(n)
        stall = 0
        it = 0
        for it in range(1, max_iter + 1):
            s = 1 - 2 * x
            W2 = W + s * w
            V2 = V + s * v
            delta = (-V2 + penalty * np.maximum(0.0, W2 - C) ** 2) - e
            allowed = (tabu_until < it) | (e + delta < best_e)
            if not allowed.any():
                allowed[:] = True
            delta = np.where(allowed, delta, np.inf)
            j = int(np.argmin(delta))
            x[j] += s[j]
            W, V = W2[j], V2[j]
            e += delta[j]
            tabu_until[j] = it + tenure
            if e < best_e:
                best_e, best = e, x.copy()
            if e < run_best:
                run_best, stall = e, 0
            else:
                stall += 1
                if stall > stall_limit:
                    break
        iters.append(it)
    vectors = 10 * n * 8
    x_bytes = c.nbytes
    array_bytes = int(Q.nbytes + c.nbytes + v.nbytes + w.nbytes + x_bytes + vectors)
    return stats(best, iters, opts, v, w, C, Q, c, d, array_bytes)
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
