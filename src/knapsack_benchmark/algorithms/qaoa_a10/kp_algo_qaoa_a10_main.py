from __future__ import annotations

from .modules import qubo as q
from .modules.knapsack2qubo_a10 import knapsack2qubo_a10 as knapsack2qubo


def kp_algo_qaoa_a10_main(v, w, C, acfg, seed, mark=None):
    mark = mark or (lambda name: None)
    penalty = float(max(v)) + 1
    opts = dict(acfg["qaoa"], seed=seed)

    Q, c, d, slack_bits = knapsack2qubo(v, w, C, penalty)
    mark("build")

    x, energy, stats = q.solve(v, w, C, penalty, Q, c, d, opts)
    mark("solve")

    sol = q.decode(x, v, w, C)
    mark("decode")

    model_bytes = int(Q.nbytes + c.nbytes + 8)
    return sol["final_items"], {
        "penalty": penalty, "variables": int(len(c)), "slack_bits": slack_bits,
        "model_memory_bytes": model_bytes, "energy": energy,
        "iterations": stats.iterations, "move_evaluations": stats.move_evaluations,
        "working_memory_bytes": stats.array_bytes, "sol": sol}
