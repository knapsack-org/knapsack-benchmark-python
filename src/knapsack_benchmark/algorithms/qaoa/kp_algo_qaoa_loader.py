"""Identity of 'qaoa' for discover_algorithms (port of kp_algo_qaoa_loader.m)."""
from __future__ import annotations


def kp_algo_qaoa_loader() -> dict:
    return {
        "id": "qaoa",                     # must equal the folder name
        "label": "QAOA (Simulated)",
        "description": ("Heuristic (quantum computing experiments): the knapsack written as a QUBO, solved by a "
                        "simulated QAOA (state vector of 2^N amplitudes, N = items + slack bits), then decoded "
                        "and repaired. Instances above max_qubits stop the run."),
        "short_label": "QAOA",           # algorithm chip in Knapview
        "exact": False,
        "reference": False,
        "available": lambda: True,
        "environment": lambda: {},
    }
