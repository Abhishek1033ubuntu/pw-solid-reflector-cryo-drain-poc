# Author: Abhishek Singh | ORCID: https://orcid.org/0009-0004-6913-096X
# GitHub: https://github.com/Abhishek1033ubuntu
# Repository: pw-solid-reflector-cryo-drain-poc
# Collaborative AI Support: Team Gemini AI

import matplotlib.pyplot as plt

labels = ["HX0\n(2x, 1.5k, 5x)", "HX1\n(8x, 5k, 5x)", "HX2\n(16x, 10k, 5x)",
          "HX3\n(2x, 1.5k, 10x)", "HX4\n(8x, 5k, 10x)", "HX5\n(16x, 15k, 10x)"]
drain_w = [4126.61, 7894.90, 8359.09, 5434.89, 14634.72, 16524.72]
hx_share = [51.60, 7.40, 1.96, 67.96, 13.72, 2.58]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
ax1.plot(labels, drain_w, marker="o", linewidth=2)
ax1.set_title("Primary Drain Power Across HX0-HX5 (W-15Cu Reference)")
ax1.set_ylabel("Primary Drain Rate (W)")
ax1.grid(True, linestyle=":", alpha=0.5)

ax2.plot(labels, hx_share, marker="s", linewidth=2)
ax2.axhline(50.0, linestyle="--", color="crimson", alpha=0.7, label="50% Dominance Line")
ax2.set_title("HX Resistance Share (%) Across HX0-HX5")
ax2.set_ylabel("HX Share (%)")
ax2.grid(True, linestyle=":", alpha=0.5)
ax2.legend()

plt.tight_layout()
plt.savefig("hx0_to_hx5_summary.png", dpi=200)
plt.show()
