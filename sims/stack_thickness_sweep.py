# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

from dataclasses import dataclass
import math
from typing import Dict, List


@dataclass(frozen=True)
class StackAlloy:
    name: str
    cte_per_k: float


def evaluate_stack_bowing(
    alloy: StackAlloy,
    stack_thickness_mm: float,
    q_cum_j: float = 150.0,
    aperture_diameter_mm: float = 100.0,
    delta_t_skin_k: float = 25.0,
    max_bow_um: float = 1.5,
) -> Dict[str, object]:
    radius_m = (aperture_diameter_mm * 1e-3) / 2.0
    t_struct_m = max(stack_thickness_mm * 1e-3, 1e-4)
    bow_um = ((alloy.cte_per_k * delta_t_skin_k * (radius_m ** 2)) / (2.0 * t_struct_m)) * 1e6
    return {
        "q_cum_j": q_cum_j,
        "aperture_mm": aperture_diameter_mm,
        "stack_mm": stack_thickness_mm,
        "alloy": alloy.name,
        "est_bow_um": round(bow_um, 4),
        "bow_ok": bow_um <= max_bow_um,
    }


if __name__ == "__main__":
    alloys: List[StackAlloy] = [
        StackAlloy("W-15Cu", 7.2e-6),
        StackAlloy("Mo-20Cu", 7.8e-6),
        StackAlloy("W-25Re", 4.5e-6),
    ]
    for t_mm in [2.0, 5.0, 10.0, 15.0, 20.0, 30.0]:
        for al in alloys:
            print(evaluate_stack_bowing(al, t_mm))
