"""Settings of 'qaoa_a10' (block cfg["qaoa_a10"]; port of kp_algo_qaoa_a10_config.m)."""


def kp_algo_qaoa_a10_config() -> dict:
    return {
        "qaoa": {
            "layers": 2,               # QAOA depth p (cost + mixer layers)
            "shots": 200,              # states sampled from the final state vector
            "grid": 12,                # grid points per angle in the layer-by-layer search
            "refine": 4,               # rounds of +-h coordinate moves (h halved each round)
            "max_qubits": 20,          # N = items + slack bits; 2**N amplitudes (20 -> ~16 MB); larger is an error
        },
        "repeats": 1,                  # deterministic and slow: 1 run
    }
