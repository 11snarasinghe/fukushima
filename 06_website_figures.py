"""Two website figures drawn outside the main notebooks.

Figure 3: the decay-only prediction (formula from notebook 02).
Figure 21: projected year to reach 0.23 uSv/h (results from notebook 03, section 10d).

Requires: numpy, matplotlib.
Output: figures/fig03_decay_prediction.png, figures/fig21_safe_return.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

NEAR, FAR, DECAY = "#D6453D", "#257DE0", "#4A4A4A"
plt.rcParams.update({"figure.facecolor": "white", "savefig.facecolor": "white", "font.size": 12})
Path("figures").mkdir(exist_ok=True)

# Figure 3: decay-only prediction, t in years since 1 July 2011
t = np.linspace(0, 15, 500)
cs134 = 0.715 * np.exp(-np.log(2) * t / 2.0652)
cs137 = 0.285 * np.exp(-np.log(2) * t / 30.08)
years = 2011.5 + t
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(years, cs134 + cs137, color=DECAY, lw=2.5, ls="--", label="Total: decay-only prediction")
ax.plot(years, cs134, color="#9A9A9A", lw=1.5, label="Caesium-134 (half-life 2.07 years)")
ax.plot(years, cs137, color="black", lw=1.5, label="Caesium-137 (half-life 30.1 years)")
ax.axhline(0.5, color="#CCCCCC", lw=0.8)
ax.set_xlabel("Year"); ax.set_ylabel("Dose rate relative to 1 July 2011")
ax.spines[["top", "right"]].set_visible(False); ax.legend(frameon=False)
plt.savefig("figures/fig03_decay_prediction.png", dpi=200, bbox_inches="tight")
plt.close()

# Figure 21: projections for squares that started above 3 uSv/h
# (central estimate, lower and upper 95% bounds from 1,000 coefficient draws, notebook 03 section 10d)
rows = [
    ("Far, trend continues", 2030, 2028.5, 2032, FAR, "o"),
    ("Near, trend continues", 2028, 2027, 2029, NEAR, "o"),
    ("Far, decay only from 2025", 2051.5, 2049, 2054.5, FAR, "s"),
    ("Near, decay only from 2025", 2038, 2035.5, 2041, NEAR, "s"),
]
fig, ax = plt.subplots(figsize=(9, 4.3))
for i, (label, mid, lo, hi, colour, marker) in enumerate(rows):
    y = len(rows) - 1 - i
    ax.plot([lo, hi], [y, y], color=colour, lw=3, solid_capstyle="butt")
    ax.plot(mid, y, marker=marker, color=colour, ms=10, mfc=colour if marker == "o" else "white", mew=2)
    ax.text(hi + 0.6, y, f"{mid:g} ({lo:g}\u2013{hi:g})", va="center", fontsize=11)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1])
ax.set_xlim(2024, 2060); ax.set_xlabel("Projected year to reach 0.23 \u00b5Sv/h")
ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(axis="y", length=0)
plt.tight_layout(rect=(0, 0.07, 1, 1))
fig.text(0.01, 0.01, "Squares that started above 3 \u00b5Sv/h. Marker = central estimate from 1,000 "
         "coefficient draws; bar = 95% range.", fontsize=9, color=DECAY)
plt.savefig("figures/fig21_safe_return.png", dpi=200, bbox_inches="tight")
plt.close()
print("saved figures/fig03_decay_prediction.png and figures/fig21_safe_return.png")
