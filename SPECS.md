# SPECS.md — Petawatt Laser Solid Reflector & Cryo Thermal Drain Specification

**Repository:** `pw-solid-reflector-cryo-drain-poc`  
**Author:** Abhishek Singh (`ORCID: https://orcid.org/0009-0004-6913-096X` | `GitHub: https://github.com/Abhishek1033ubuntu`)  
**Companion Suites:** `subatomic-materials-suite` & `quantum-cryo-thermal-drains`  
**Artifact Classification:** Research-based simulated proof-of-concept (POC) technological IP (Python / Colab lumped-physics baseline; non-FEM/non-CFD POC).  
**Collaborative AI Support:** Team Gemini AI  

---

## 1. System Architecture & Governing Equations

The thermal-optical stack consists of four series-coupled stages plus near-blackbody radiative rejection:
1. **Front Alloy Skin:** Absorbs incident burst energy $Q_{\text{cum}}$ over oblique illuminated area $A_{\text{spot}} = \frac{\pi (D/2)^2}{\cos\theta_i}$ and rejects radiative flux $q_{\text{rad}} = \varepsilon_{\text{eff}} \sigma (T_{\text{skin}}^4 - T_{\text{sink}}^4)$.
2. **Sub-Surface $N$-Spike Array:** Parallel micro-pillars ($N$ spikes of height $h_{\text{spike}}$ and cross-section $A_{\text{spike}}$) conducting heat out of the front skin.
3. **Boundary-Matched Diamond Spreader:** High-conductivity diamond layer ($t_{\text{dia}} = 1.5\text{ mm}$, $k_{\text{dia}} = 1,400\text{ W/(m}\cdot\text{K)}$) bounded by impedance-matched interfaces ($m_1$ spike-to-diamond, $m_2$ diamond-to-HX).
4. **Pre-Cooled Condenser & Convective Heat Exchanger (`HX`):** Pre-cooled condenser ($240.0\text{ K}$) coupled to an area-enhanced convective `HX` ($A_{\text{eff}} = F_{\text{area}} A_{\text{spot}}$) and cryogenic sink ($220.0\text{ K}$).

Total series thermal resistance:
$$R_{\text{total}} = R_{\text{skin}} + R_{\text{spikes}} + \frac{R_{\text{int,1}}}{m_1} + R_{\text{diamond}} + \frac{R_{\text{int,2}}}{m_2} + R_{\text{HX}}$$

Estimated optical thermal bowing (spherical-cap approximation):
$$\delta_{\text{bow}} = \frac{\alpha_{\text{CTE}} \, \Delta T_{\text{skin}} \, R_{\text{aperture}}^2}{2 \, t_{\text{struct}}}$$

---

## 2. Candidate Front-Skin Alloy Specifications

| Alloy | Density ($\text{g/cm}^3$) | Specific Heat ($\text{J/(g}\cdot\text{K)}$) | Thermal Conductivity ($\text{W/(m}\cdot\text{K)}$) | CTE ($\text{K}^{-1}$) | Melting Point ($\text{K}$) | Diffusion / Integrity Ceiling ($\text{K}$) | Primary Engineering Role |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`W-15Cu`** | `16.80` | `0.165` | `220.0` | `7.2e-6` | `3,695.0` | `1,850.0` | Widest thermal integrity margin; balanced bowing |
| **`Mo-20Cu`** | `9.95` | `0.275` | `210.0` | `7.8e-6` | `2,896.0` | `1,600.0` | Lowest thermal ceiling; requires thicker stack for bowing |
| **`W-25Re`** | `19.70` | `0.135` | `62.0` | `4.5e-6` | `3,390.0` | `1,650.0` | Lowest CTE and lowest thermal bowing; lower bulk conductivity |

---

## 3. Master Parameter Specification Table

| Subsystem | Parameter | Nominal Baseline | Validated Sweep Range | Specification Limit / Engineering Role |
| :--- | :--- | :--- | :--- | :--- |
| **Optics & Burst** | `aperture_diameter_mm` | `200.0 mm` | `8.0 mm` to `200.0 mm` | Defines aperture radius $R = D/2$ and spot area ($444.29\text{ cm}^2$ at $D=200\text{ mm}$, $\theta_i=45^\circ$). |
| **Optics & Burst** | `incidence_angle_deg` | `45.0 deg` | `45.0 deg` | Sets oblique beam projection factor $1/\cos\theta_i$. |
| **Optics & Burst** | `q_cum_j` / `q_per_burst_j` | `1.875 J` / `15.0 J` | `1.875 J` to `600.0 J` (`200` bursts) | Absorbed burst energy load driving $\Delta T_{\text{skin}}$ and bowing. |
| **Optics & Burst** | `burst_interval_ms` | `50.0 ms` | `25.0 ms` to `50.0 ms` | Inter-burst cooling and condenser sink-rejection window. |
| **Front Skin & Stack** | `front_skin_thickness_um` | `2.0 um` | `0.05 um` to `2.0 um` | Front optical absorption and conduction thickness. |
| **Front Skin & Stack** | `structural_stack_thickness_mm` | `10.0–20.0 mm` (load-dependent) | `2.0 mm` to `30.0 mm` | `>= 5.0 mm` ($150\text{ J}$, $100\text{ mm}$); `>= 10.0 mm` ($300\text{ J}$, $50\text{ mm}$); `>= 20.0 mm` ($600\text{ J}$, $35\text{ mm}$) across all alloys. |
| **$N$-Spike Array** | `spike_count_n` | `1.0e6` to `1.0e7` | `1.0e6` to `1.0e8` | Parallel sub-surface thermal conduction channels. |
| **$N$-Spike Array** | `spike_height_um` | `5.0 um` | `1.0 um` to `20.0 um` | Governs diffusive transit time ($\tau_{\text{diff}} \propto h^2$: $8.93\text{ ns}$ at $1\text{ um}$ vs. $223.2\text{ ns}$ at $5\text{ um}$). |
| **$N$-Spike Array** | `spike_cross_section_um2` | `100.0 um^2` | `100.0 um^2` to `500.0 um^2` | Sets individual pillar conduction cross-section and areal coverage. |
| **Diamond & Interfaces** | `diamond_thickness_mm` / `k` | `1.5 mm` / `1,400 W/(m*K)` | `1.5 mm` fixed | Primary high-conductivity lateral/axial thermal spreader. |
| **Diamond & Interfaces** | `base_spike_diamond_r_th_k_per_w` | `0.020 K/W` | `0.020 K/W` baseline | Unmatched interfacial thermal resistance ($R_{\text{int,1}}$). |
| **Diamond & Interfaces** | `base_diamond_hx_r_th_k_per_w` | `0.015 K/W` | `0.015 K/W` baseline | Unmatched interfacial thermal resistance ($R_{\text{int,2}}$). |
| **Diamond & Interfaces** | `m1` (`spike-diamond`) / `m2` (`diamond-HX`) | `5.0x` to `10.0x` | `1.0x` to `10.0x` | Must be `>= 5.0x` to reduce boundary resistance share below $92.5\%$ ($85.4\%$ at $10.0\text{x}$). |
| **Condenser & HX** | `condenser_pre_cool_temp_k` | `240.0 K` | `240.0 K` | Initial condenser operating temperature above `220.0 K` sink. |
| **Condenser & HX** | `c_cond_j_per_k` / `g_sink_w_per_k` | `250.0 J/K` / `25.0–50.0 W/K` | `C: 150–500 J/K`, `G: 20–60 W/K` | Holds condenser rise bounded under continuous multi-burst duty cycles (`<= 1,000 W` avg). |
| **Condenser & HX** | `hx_area_enhancement_factor` | `8.0x` | `2.0x` to `16.0x` | Must be `>= 8.0x` with $h \ge 5,000\text{ W/(m}^2\cdot\text{K)}$ so `HX` share stays `<= 13.7%` at `10.0x` matching. |
| **Condenser & HX** | `hx_convective_h_w_m2_k` | `5,000 W/(m^2*K)` | `1,500` to `15,000 W/(m^2*K)` | Convective heat-transfer coefficient at the `HX` boundary. |
| **Radiation & Sink** | `emissivity_eff` / `sink_temp_k` | `0.94` / `220.0 K` | `0.94` / `220.0 K` | Near-blackbody radiative boundary condition and cryogenic heat sink. |

---

## 4. Pass / Fail Design Acceptance Criteria

A candidate reflector operating point passes specification if and only if **all three conditions** hold simultaneously:
1. **Optical Wavefront Bowing (`BOW_LIMIT`):** $\delta_{\text{bow}} \le 1.50\ \mu\text{m}$ instantaneously post-burst.
2. **Thermal Integrity Margin (`TEMP_LIMIT`):** $T_{\text{skin,peak}} < \min(T_{\text{melt}}, T_{\text{diff}})$ with positive safety margin across the full burst train.
3. **Condenser Thermal Stability:** Peak condenser temperature remains bounded without thermal runaway across multi-burst repetition ($T_{\text{cond,eq}} = T_{\text{sink}} + \frac{P_{\text{avg}}}{G_{\text{sink}}}$).
