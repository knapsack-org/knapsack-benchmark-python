"""Identity of 'qubo_octave' for discover_algorithms (port of kp_algo_qubo_octave_loader.m)."""
from __future__ import annotations


def kp_algo_qubo_octave_loader() -> dict:
    return {
        "id": "qubo_octave",                     # must equal the folder name
        "label": "QUBO Octave + Tabu Search",
        "description": ("Heuristic: the knapsack written as a QUBO (capacity as a squared penalty "
                        "with a binary-encoded slack), minimised by a multi-start tabu search, "
                        "then decoded and repaired if infeasible."),
        "short_label": "QUBO Octave",           # algorithm chip in Knapview
        "exact": False,
        "reference": False,
        "available": lambda: True,
        "environment": lambda: {},
    }
