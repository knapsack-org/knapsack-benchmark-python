"""Settings of 'qubo_b' (block cfg["qubo_b"]; port of kp_algo_qubo_b_config.m)."""


def kp_algo_qubo_b_config() -> dict:
    return {
        "tabu": {
            "restarts": 20,            # independent tabu searches from random starts
            "max_iter_factor": 100,    # iterations per restart = factor * N (N = items)
            "stall_factor": 20,        # stop a restart after factor * N iterations without improvement
            "tenure_min": 10,          # tabu tenure = tenure_min + round(N / 10)
        },
        "repeats": 1,                  # deterministic and slow: 1 run
    }
