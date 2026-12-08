# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
import math
from typing import Dict, List


@dataclass(frozen=True)
class StressAlloySpec:
    name: str
    density_g_cm3: float
    specific_heat_j_g_k: float
    thermal_conductivity_w_m_k: float
    cte_per_k: float
    melting_point_k: float
    diffusion_limit_k: float


def run_condenser_stress_test(
    alloy: StressAlloySpec,
    c_cond_j_per_k: float,
    g_sink_w_per_k: float,
    num_bursts: int = 100,
    burst_interval_ms: float = 25.0,
    q_per_burst_j: float = 25.0,
    pre_cool_temp_k: float = 240.0,
    sink_temp_k: float = 220.0,
) -> Dict[str, object]:
    dt_s = burst_interval_ms * 1e-3
    cond_t = pre_cool_temp_k
    max_cond_t = cond_t

    for _ in range(num_bursts):
        q_out_sink_j = g_sink_w_per_k * max(cond_t - sink_temp_k, 0.0) * dt_s
        cond_t = max(sink_temp_k, cond_t + (q_per_burst_j - q_out_sink_j) / max(c_cond_j_per_k, 1e-6))
        max_cond_t = max(max_cond_t, cond_t)

    return {
        "test": "Condenser_Stress",
        "alloy": alloy.name,
        "c_cond_j_k": c_cond_j_per_k,
        "g_sink_w_k": g_sink_w_per_k,
        "max_cond_temp_k": round(max_cond_t, 2),
        "final_cond_temp_k": round(cond_t, 2),
        "cond_rise_k": round(max_cond_t - pre_cool_temp_k, 2),
    }


def run_subcm_thin_skin_stress_test(
    alloy: StressAlloySpec,
    q_cum_j: float = 25.0,
    aperture_diameter_mm: float = 8.0,
    skin_thickness_um: float = 0.05,
    spike_height_um: float = 2.0,
    stack_thickness_mm: float = 10.0,
    max_bow_um: float = 1.5,
) -> Dict[str, object]:
    cos_theta = math.cos(math.radians(45.0))
    radius_m = (aperture_diameter_mm * 1e-3) / 2.0
    spot_area_m2 = (math.pi * (radius_m ** 2)) / cos_theta

    skin_len_m = skin_thickness_um * 1e-6
    spike_len_m = spike_height_um * 1e-6
    vol_heat_cap = (alloy.density_g_cm3 * 1e6) * (alloy.specific_heat_j_g_k * 1e3)
    c_active = max(spot_area_m2 * (skin_len_m + spike_len_m) * vol_heat_cap, 1e-12)

    delta_t_k = q_cum_j / c_active
    peak_skin_k = 300.0 + delta_t_k
    t_struct_m = stack_thickness_mm * 1e-3
    bow_um = ((alloy.cte_per_k * delta_t_k * (radius_m ** 2)) / (2.0 * t_struct_m)) * 1e6
    ceiling_k = min(alloy.melting_point_k, alloy.diffusion_limit_k)

    return {
        "test": "SubCM_ThinSkin_Stress",
        "alloy": alloy.name,
        "aperture_mm": aperture_diameter_mm,
        "skin_um": skin_thickness_um,
        "peak_skin_k": round(peak_skin_k, 2),
        "integrity_margin_k": round(ceiling_k - peak_skin_k, 2),
        "est_bow_um": round(bow_um, 4),
        "bow_ok": bow_um <= max_bow_um,
    }


if __name__ == "__main__":
    alloys: List[StressAlloySpec] = [
        StressAlloySpec("W-15Cu", 16.8, 0.165, 220.0, 7.2e-6, 3695.0, 1850.0),
        StressAlloySpec("Mo-20Cu", 9.95, 0.275, 210.0, 7.8e-6, 2896.0, 1600.0),
        StressAlloySpec("W-25Re", 19.7, 0.135, 62.0, 4.5e-6, 3390.0, 1650.0),
    ]
    print("=== Condenser Capacity & Sink Conductance Stress (100x25J @ 25ms = 1,000W avg) ===")
    for c_val, g_val in [(150.0, 20.0), (250.0, 50.0), (500.0, 60.0)]:
        for al in alloys:
            print(" ", run_condenser_stress_test(al, c_val, g_val))

    print("\n=== Sub-cm (8 mm) & Thin-Skin (0.05 um) Fluence Stress (25 J, 10 mm stack) ===")
    for al in alloys:
        print(" ", run_subcm_thin_skin_stress_test(al))
