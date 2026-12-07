"""Identity of 'qaoa_a10' for discover_algorithms (port of kp_algo_qaoa_a10_loader.m)."""
from __future__ import annotations


def kp_algo_qaoa_a10_loader() -> dict:
    return {
        "id": "qaoa_a10",                     # must equal the folder name
        "label": "QAOA A10 (Simulated)",
        "description": ("Heuristic (quantum computing experiments): the knapsack written as a QUBO, solved by a "
                        "simulated QAOA (state vector of 2^N amplitudes, N = items + slack bits), then decoded "
                        "and repaired. Instances above max_qubits stop the run. Same code as QAOA, with its own QUBO module (knapsack2qubo_a10)."),
        "short_label": "QAOA A10",           # algorithm chip in Knapview
        "exact": False,
        "reference": False,
        "available": lambda: True,
        "environment": lambda: {},
    }
