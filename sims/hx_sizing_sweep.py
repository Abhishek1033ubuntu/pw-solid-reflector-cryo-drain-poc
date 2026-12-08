# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
import math
from typing import Dict, List


@dataclass(frozen=True)
class HXSizingBaseConfig:
    aperture_diameter_mm: float = 200.0
    incidence_angle_deg: float = 45.0
    front_skin_thickness_um: float = 2.0
    ambient_temp_k: float = 300.0
    spike_count_n: int = 10_000_000
    spike_height_um: float = 5.0
    spike_cross_section_um2: float = 100.0
    spike_conductivity_w_m_k: float = 390.0
    diamond_thickness_mm: float = 1.5
    diamond_conductivity_w_m_k: float = 1400.0
    base_spike_diamond_r_th_k_per_w: float = 0.02
    base_diamond_hx_r_th_k_per_w: float = 0.015
    condenser_pre_cool_temp_k: float = 240.0


@dataclass(frozen=True)
class HXOperatingCase:
    label: str
    matching_factor: float
    hx_area_enhancement_factor: float
    hx_convective_h_w_m2_k: float


@dataclass(frozen=True)
class HXAlloySpec:
    name: str
    thermal_conductivity_w_m_k: float


def evaluate_hx_sizing(
    cfg: HXSizingBaseConfig,
    hx_case: HXOperatingCase,
    alloy: HXAlloySpec,
) -> Dict[str, object]:
    cos_theta = max(0.05, math.cos(math.radians(cfg.incidence_angle_deg)))
    radius_m = (cfg.aperture_diameter_mm * 1e-3) / 2.0
    spot_area_m2 = (math.pi * (radius_m ** 2)) / cos_theta

    skin_len_m = max(cfg.front_skin_thickness_um * 1e-6, 1e-8)
    r_skin = skin_len_m / max(alloy.thermal_conductivity_w_m_k * spot_area_m2, 1e-12)

    spike_area_m2 = max(cfg.spike_cross_section_um2 * 1e-12, 1e-16)
    spike_len_m = max(cfg.spike_height_um * 1e-6, 1e-8)
    r_spikes = (spike_len_m / max(cfg.spike_conductivity_w_m_k * spike_area_m2, 1e-12)) / max(
        cfg.spike_count_n, 1
    )

    m = max(hx_case.matching_factor, 1e-6)
    r_int1 = max(cfg.base_spike_diamond_r_th_k_per_w, 0.0) / m
    r_diamond = max(cfg.diamond_thickness_mm * 1e-3, 1e-6) / max(
        cfg.diamond_conductivity_w_m_k * spot_area_m2, 1e-12
    )
    r_int2 = max(cfg.base_diamond_hx_r_th_k_per_w, 0.0) / m

    a_eff_m2 = spot_area_m2 * max(hx_case.hx_area_enhancement_factor, 1.0)
    r_hx = 1.0 / max(hx_case.hx_convective_h_w_m2_k * a_eff_m2, 1e-12)

    r_total = r_skin + r_spikes + r_int1 + r_diamond + r_int2 + r_hx
    delta_t_cond = max(cfg.ambient_temp_k - cfg.condenser_pre_cool_temp_k, 1.0)
    primary_drain_w = delta_t_cond / max(r_total, 1e-12)

    return {
        "case": hx_case.label,
        "match_x": hx_case.matching_factor,
        "hx_area_x": hx_case.hx_area_enhancement_factor,
        "hx_h_w_m2k": hx_case.hx_convective_h_w_m2_k,
        "alloy": alloy.name,
        "r_hx_k_w": float(f"{r_hx:.6f}"),
        "hx_share_pct": round((r_hx / max(r_total, 1e-12)) * 100.0, 2),
        "r_total_k_w": float(f"{r_total:.6f}"),
        "primary_drain_w": round(primary_drain_w, 2),
    }


if __name__ == "__main__":
    base = HXSizingBaseConfig()
    alloys = [
        HXAlloySpec("W-15Cu", 220.0),
        HXAlloySpec("Mo-20Cu", 210.0),
        HXAlloySpec("W-25Re", 62.0),
    ]
    cases: List[HXOperatingCase] = [
        HXOperatingCase("HX0_LowH_2xArea_5xMatch", 5.0, 2.0, 1500.0),
        HXOperatingCase("HX1_Base_8xArea_5kH_5xMatch", 5.0, 8.0, 5000.0),
        HXOperatingCase("HX2_High_16xArea_10kH_5xMatch", 5.0, 16.0, 10000.0),
        HXOperatingCase("HX3_LowH_2xArea_10xMatch", 10.0, 2.0, 1500.0),
        HXOperatingCase("HX4_Base_8xArea_5kH_10xMatch", 10.0, 8.0, 5000.0),
        HXOperatingCase("HX5_High_16xArea_15kH_10xMatch", 10.0, 16.0, 15000.0),
    ]
    for c in cases:
        print(f"\n=== {c.label} ===")
        for al in alloys:
            print(" ", evaluate_hx_sizing(base, c, al))
