# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
import math
from typing import Dict


@dataclass(frozen=True)
class CombinedHighLoadSpec:
    label: str = "Combined_600J_35mm_10xMatch_HX4"
    q_cum_j: float = 600.0
    aperture_diameter_mm: float = 35.0
    incidence_angle_deg: float = 45.0
    front_skin_thickness_um: float = 2.0
    spike_height_um: float = 5.0
    pulse_count: int = 4
    pulse_spacing_ps: float = 2.0
    max_allowed_bow_um: float = 1.5
    ambient_temp_k: float = 300.0
    spike_count_n: int = 10_000_000
    spike_cross_section_um2: float = 100.0
    spike_conductivity_w_m_k: float = 390.0
    diamond_thickness_mm: float = 1.5
    diamond_conductivity_w_m_k: float = 1400.0
    base_spike_diamond_r_th_k_per_w: float = 0.02
    base_diamond_hx_r_th_k_per_w: float = 0.015
    matching_factor: float = 10.0
    condenser_pre_cool_temp_k: float = 240.0
    hx_area_enhancement_factor: float = 8.0
    hx_convective_h_w_m2_k: float = 5000.0


@dataclass(frozen=True)
class CombinedAlloySpec:
    name: str
    density_g_cm3: float
    specific_heat_j_g_k: float
    thermal_conductivity_w_m_k: float
    cte_per_k: float
    melting_point_k: float
    diffusion_limit_k: float


def run_combined_design_point(
    cfg: CombinedHighLoadSpec,
    alloy: CombinedAlloySpec,
    stack_thickness_mm: float,
) -> Dict[str, object]:
    cos_theta = max(0.05, math.cos(math.radians(cfg.incidence_angle_deg)))
    radius_m = (cfg.aperture_diameter_mm * 1e-3) / 2.0
    spot_area_m2 = (math.pi * (radius_m ** 2)) / cos_theta

    skin_len_m = max(cfg.front_skin_thickness_um * 1e-6, 1e-8)
    spike_len_m = max(cfg.spike_height_um * 1e-6, 1e-8)
    spike_area_m2 = max(cfg.spike_cross_section_um2 * 1e-12, 1e-16)

    r_skin = skin_len_m / max(alloy.thermal_conductivity_w_m_k * spot_area_m2, 1e-12)
    r_spikes = (spike_len_m / max(cfg.spike_conductivity_w_m_k * spike_area_m2, 1e-12)) / max(
        cfg.spike_count_n, 1
    )
    m = max(cfg.matching_factor, 1e-6)
    r_int1 = max(cfg.base_spike_diamond_r_th_k_per_w, 0.0) / m
    r_diamond = max(cfg.diamond_thickness_mm * 1e-3, 1e-6) / max(
        cfg.diamond_conductivity_w_m_k * spot_area_m2, 1e-12
    )
    r_int2 = max(cfg.base_diamond_hx_r_th_k_per_w, 0.0) / m
    a_eff_m2 = spot_area_m2 * max(cfg.hx_area_enhancement_factor, 1.0)
    r_hx = 1.0 / max(cfg.hx_convective_h_w_m2_k * a_eff_m2, 1e-12)
    r_series = max(r_skin + r_spikes + r_int1 + r_diamond + r_int2 + r_hx, 1e-12)

    burst_time_s = max(cfg.pulse_spacing_ps * cfg.pulse_count * 1e-12, 1e-12)
    delta_t_cond = max(cfg.ambient_temp_k - cfg.condenser_pre_cool_temp_k, 1.0)
    primary_drain_w = delta_t_cond / r_series
    net_retained_j = max(0.0, cfg.q_cum_j - primary_drain_w * burst_time_s)

    vol_heat_cap_j_m3_k = (alloy.density_g_cm3 * 1e6) * (alloy.specific_heat_j_g_k * 1e3)
    active_vol_m3 = spot_area_m2 * (skin_len_m + spike_len_m)
    c_active = max(active_vol_m3 * vol_heat_cap_j_m3_k, 1e-12)

    delta_t_skin_k = net_retained_j / c_active
    peak_skin_temp_k = cfg.ambient_temp_k + delta_t_skin_k

    t_struct_m = max(stack_thickness_mm * 1e-3, 1e-4)
    est_bow_um = ((alloy.cte_per_k * delta_t_skin_k * (radius_m ** 2)) / (2.0 * t_struct_m)) * 1e6
    ceiling_k = min(alloy.melting_point_k, alloy.diffusion_limit_k)

    return {
        "stack_mm": stack_thickness_mm,
        "alloy": alloy.name,
        "primary_drain_w": round(primary_drain_w, 2),
        "peak_skin_temp_k": round(peak_skin_temp_k, 2),
        "integrity_margin_k": round(ceiling_k - peak_skin_temp_k, 2),
        "est_bow_um": round(est_bow_um, 4),
        "bow_ok": est_bow_um <= cfg.max_allowed_bow_um,
    }


if __name__ == "__main__":
    cfg = CombinedHighLoadSpec()
    alloys = [
        CombinedAlloySpec("W-15Cu", 16.8, 0.165, 220.0, 7.2e-6, 3695.0, 1850.0),
        CombinedAlloySpec("Mo-20Cu", 9.95, 0.275, 210.0, 7.8e-6, 2896.0, 1600.0),
        CombinedAlloySpec("W-25Re", 19.7, 0.135, 62.0, 4.5e-6, 3390.0, 1650.0),
    ]
    for t_mm in [15.0, 20.0]:
        print(f"\n=== {cfg.label} | Stack={t_mm} mm ===")
        for al in alloys:
            print(" ", run_combined_design_point(cfg, al, t_mm))
