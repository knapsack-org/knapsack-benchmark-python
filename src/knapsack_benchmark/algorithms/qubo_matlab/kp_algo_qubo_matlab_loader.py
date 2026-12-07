"""Identity of 'qubo_matlab' for discover_algorithms (port of kp_algo_qubo_matlab_loader.m)."""
from __future__ import annotations


def kp_algo_qubo_matlab_loader() -> dict:
    return {
        "id": "qubo_matlab",                     # must equal the folder name
        "label": "QUBO MATLAB + Tabu Search",
        "description": ("Same code as QUBO Octave for now; meant for the MATLAB Quantum Computing package. Heuristic: the knapsack written as a QUBO (capacity as a squared penalty "
                        "with a binary-encoded slack), minimised by a multi-start tabu search, "
                        "then decoded and repaired if infeasible."),
        "short_label": "QUBO MATLAB",           # algorithm chip in Knapview
        "exact": False,
        "reference": False,
        "available": lambda: True,
        "environment": lambda: {},
    }
