# Plot template for HX0-HX5 primary_drain_w and hx_share_pct across W-15Cu, Mo-20Cu, and W-25Re
import matplotlib.pyplot as plt

labels = ["HX0", "HX1", "HX2", "HX3", "HX4", "HX5"]
drain_w = [4126.6, 7894.9, 8359.1, 5434.9, 14634.7, 16524.7]
hx_share = [51.6, 7.4, 2.0, 68.0, 13.7, 2.6]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ax1.plot(labels, drain_w, marker="o", linewidth=2)
ax1.set_title("Primary Drain Power (W-15Cu Reference)")
ax1.set_ylabel("Primary Drain Rate (W)")
ax1.grid(True, linestyle=":", alpha=0.5)

ax2.plot(labels, hx_share, marker="s", linewidth=2)
ax2.axhline(50.0, linestyle="--", color="crimson", alpha=0.7)
ax2.set_title("HX Resistance Share (%)")
ax2.set_ylabel("HX Share (%)")
ax2.grid(True, linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("hx0_to_hx5_summary.png", dpi=200)
plt.show()
