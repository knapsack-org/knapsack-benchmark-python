"""Identity of 'qubo_a10' for discover_algorithms (port of kp_algo_qubo_a10_loader.m)."""
from __future__ import annotations


def kp_algo_qubo_a10_loader() -> dict:
    return {
        "id": "qubo_a10",                     # must equal the folder name
        "label": "QUBO A10 + Tabu Search",
        "description": ("Heuristic (quantum computing experiments): today the QUBO MATLAB code, the "
                        "knapsack written as a QUBO minimised by a multi-start tabu search, then decoded "
                        "and repaired. Its modules also hold a simulated QAOA and a ratio greedy."),
        "short_label": "QUBO A10",           # algorithm chip in Knapview
        "exact": False,
        "reference": False,
        "available": lambda: True,
        "environment": lambda: {},
    }
