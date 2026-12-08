# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
import math
from typing import Dict, List


@dataclass(frozen=True)
class SpikeGeomCase:
    spike_count_n: int
    spike_height_um: float
    spike_cross_section_um2: float


def evaluate_spike_geometry(
    geom: SpikeGeomCase,
    aperture_diameter_mm: float = 200.0,
    incidence_angle_deg: float = 45.0,
    spike_k_w_mk: float = 390.0,
    alpha_diff_m2_s: float = 1.12e-4,
    r_fixed_other_k_w: float = 0.00759,
    delta_t_cond_k: float = 60.0,
) -> Dict[str, object]:
    cos_theta = max(0.05, math.cos(math.radians(incidence_angle_deg)))
    radius_m = (aperture_diameter_mm * 1e-3) / 2.0
    spot_area_m2 = (math.pi * (radius_m ** 2)) / cos_theta

    spike_area_m2 = geom.spike_cross_section_um2 * 1e-12
    spike_len_m = geom.spike_height_um * 1e-6
    total_spike_area_m2 = geom.spike_count_n * spike_area_m2
    coverage_pct = (total_spike_area_m2 / max(spot_area_m2, 1e-12)) * 100.0

    r_spikes = (spike_len_m / max(spike_k_w_mk * spike_area_m2, 1e-12)) / max(geom.spike_count_n, 1)
    r_total = r_fixed_other_k_w + r_spikes
    spike_diff_ps = ((spike_len_m ** 2) / max(alpha_diff_m2_s, 1e-12)) * 1e12

    return {
        "n_spikes": geom.spike_count_n,
        "height_um": geom.spike_height_um,
        "area_um2": geom.spike_cross_section_um2,
        "coverage_pct": round(coverage_pct, 2),
        "spike_share_pct": round((r_spikes / max(r_total, 1e-12)) * 100.0, 2),
        "r_total_k_w": round(r_total, 6),
        "spike_diff_ps": round(spike_diff_ps, 1),
        "primary_drain_w": round(delta_t_cond_k / max(r_total, 1e-12), 2),
    }


if __name__ == "__main__":
    cases: List[SpikeGeomCase] = [
        SpikeGeomCase(1_000_000, 1.0, 100.0),
        SpikeGeomCase(10_000_000, 5.0, 100.0),
        SpikeGeomCase(10_000_000, 20.0, 250.0),
        SpikeGeomCase(100_000_000, 5.0, 100.0),
    ]
    for c in cases:
        print(evaluate_spike_geometry(c))
