# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Companion Suites: subatomic-materials-suite & quantum-cryo-thermal-drains
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class AlloySpec:
    name: str
    density_g_cm3: float
    specific_heat_j_g_k: float
    thermal_conductivity_w_m_k: float
    cte_per_k: float
    melting_point_k: float
    diffusion_limit_k: float

    @property
    def integrity_ceiling_k(self) -> float:
        return min(self.melting_point_k, self.diffusion_limit_k)


@dataclass(frozen=True)
class ReflectorDrainBaseline:
    # Optics & burst baseline
    aperture_diameter_mm: float = 200.0
    incidence_angle_deg: float = 45.0
    ambient_temp_k: float = 300.0
    max_allowed_bow_um: float = 1.5

    # Front skin & structural stack baseline
    front_skin_thickness_um: float = 2.0
    default_structural_stack_mm: float = 10.0

    # Sub-surface N-spike array baseline
    spike_count_n: int = 1_000_000
    spike_height_um: float = 5.0
    spike_cross_section_um2: float = 100.0
    spike_conductivity_w_m_k: float = 390.0

    # Boundary-matched diamond spreader baseline
    diamond_thickness_mm: float = 1.5
    diamond_conductivity_w_m_k: float = 1400.0
    base_spike_diamond_r_th_k_per_w: float = 0.02
    base_diamond_hx_r_th_k_per_w: float = 0.015
    m1_spike_diamond: float = 5.0
    m2_diamond_hx: float = 5.0

    # Pre-cooled condenser, HX & near-blackbody sink baseline
    condenser_pre_cool_temp_k: float = 240.0
    condenser_heat_capacity_j_per_k: float = 250.0
    sink_conductance_w_per_k: float = 25.0
    sink_temp_k: float = 220.0
    emissivity_eff: float = 0.94
    hx_area_enhancement_factor: float = 8.0
    hx_convective_h_w_m2_k: float = 5000.0


ALLOYS: Dict[str, AlloySpec] = {
    "W-15Cu": AlloySpec(
        name="W-15Cu",
        density_g_cm3=16.8,
        specific_heat_j_g_k=0.165,
        thermal_conductivity_w_m_k=220.0,
        cte_per_k=7.2e-6,
        melting_point_k=3695.0,
        diffusion_limit_k=1850.0,
    ),
    "Mo-20Cu": AlloySpec(
        name="Mo-20Cu",
        density_g_cm3=9.95,
        specific_heat_j_g_k=0.275,
        thermal_conductivity_w_m_k=210.0,
        cte_per_k=7.8e-6,
        melting_point_k=2896.0,
        diffusion_limit_k=1600.0,
    ),
    "W-25Re": AlloySpec(
        name="W-25Re",
        density_g_cm3=19.7,
        specific_heat_j_g_k=0.135,
        thermal_conductivity_w_m_k=62.0,
        cte_per_k=4.5e-6,
        melting_point_k=3390.0,
        diffusion_limit_k=1650.0,
    ),
}

BASELINE = ReflectorDrainBaseline()
