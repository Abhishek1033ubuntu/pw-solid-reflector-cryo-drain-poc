# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
import math
from typing import Dict, List


@dataclass(frozen=True)
class BurstAlloy:
    name: str
    density_g_cm3: float
    specific_heat_j_g_k: float
    cte_per_k: float


def simulate_200_bursts(
    alloy: BurstAlloy,
    num_bursts: int = 200,
    q_per_burst_j: float = 15.0,
    burst_interval_ms: float = 50.0,
    aperture_diameter_mm: float = 150.0,
    stack_thickness_mm: float = 10.0,
    condenser_temp_k: float = 240.0,
    cond_cap_j_k: float = 250.0,
    g_sink_w_k: float = 25.0,
    sink_temp_k: float = 220.0,
    max_bow_um: float = 1.5,
) -> Dict[str, object]:
    cos_theta = math.cos(math.radians(45.0))
    radius_m = (aperture_diameter_mm * 1e-3) / 2.0
    spot_area_m2 = (math.pi * (radius_m ** 2)) / cos_theta
    dt_s = burst_interval_ms * 1e-3
    t_struct_m = stack_thickness_mm * 1e-3
    vol_cp = (alloy.density_g_cm3 * 1e6) * (alloy.specific_heat_j_g_k * 1e3)
    c_active = max(spot_area_m2 * 7e-6 * vol_cp, 1e-12)

    peak_skin_k = 300.0
    max_bow_seen_um = 0.0
    bow_breaches = 0

    for _ in range(num_bursts):
        q_out_sink = g_sink_w_k * max(condenser_temp_k - sink_temp_k, 0.0) * dt_s
        condenser_temp_k = max(
            sink_temp_k, condenser_temp_k + (q_per_burst_j - q_out_sink) / max(cond_cap_j_k, 1e-6)
        )
        delta_t_inst = max(0.0, (condenser_temp_k - 240.0) + (q_per_burst_j / c_active))
        peak_skin_k = max(peak_skin_k, 300.0 + delta_t_inst)
        inst_bow_um = ((alloy.cte_per_k * delta_t_inst * (radius_m ** 2)) / (2.0 * t_struct_m)) * 1e6
        if inst_bow_um > max_bow_um:
            bow_breaches += 1
        max_bow_seen_um = max(max_bow_seen_um, inst_bow_um)

    return {
        "sweep": "200_Burst_Bowing",
        "alloy": alloy.name,
        "peak_skin_k": round(peak_skin_k, 2),
        "max_inst_bow_um": round(max_bow_seen_um, 4),
        "final_cond_k": round(condenser_temp_k, 2),
        "bow_breaches": bow_breaches,
    }


if __name__ == "__main__":
    alloys: List[BurstAlloy] = [
        BurstAlloy("W-15Cu", 16.8, 0.165, 7.2e-6),
        BurstAlloy("Mo-20Cu", 9.95, 0.275, 7.8e-6),
        BurstAlloy("W-25Re", 19.7, 0.135, 4.5e-6),
    ]
    for al in alloys:
        print(simulate_200_bursts(al))
