# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from typing import Dict, List, Tuple


def evaluate_boundary_matching(
    m1_spike_diamond: float,
    m2_diamond_hx: float,
    r_base_int1: float = 0.02,
    r_base_int2: float = 0.015,
    r_other_k_w: float = 0.0006,
    delta_t_cond_k: float = 60.0,
) -> Dict[str, object]:
    r_b1 = r_base_int1 / max(m1_spike_diamond, 1e-6)
    r_b2 = r_base_int2 / max(m2_diamond_hx, 1e-6)
    r_boundaries = r_b1 + r_b2
    r_total = r_boundaries + r_other_k_w
    return {
        "m1_m2": f"{m1_spike_diamond:.1f}x / {m2_diamond_hx:.1f}x",
        "r_boundaries_k_w": round(r_boundaries, 6),
        "r_total_k_w": round(r_total, 6),
        "boundary_share_pct": round((r_boundaries / max(r_total, 1e-12)) * 100.0, 2),
        "primary_drain_w": round(delta_t_cond_k / max(r_total, 1e-12), 2),
    }


if __name__ == "__main__":
    pairs: List[Tuple[float, float]] = [
        (1.0, 1.0),
        (2.5, 2.5),
        (5.0, 5.0),
        (7.5, 7.5),
        (10.0, 10.0),
        (10.0, 5.0),
        (5.0, 10.0),
    ]
    for m1, m2 in pairs:
        print(evaluate_boundary_matching(m1, m2))
