# After-the-fact repairs of gate 2, each regraded offline with the kit verifiers.
# Register rewrite (Flash rewrites Opus's constraint register): gate2/REPORT.md, 11-18.
# Rule-keeping pass (gpt-oss-120b find/replace edits on Opus's deliverable): JOURNAL.md 2026-11-26 (gate3/rulefix.py).
from style import *
reg = [('seismic-diaphragm-shear', .316, .292), ('roof-deck-design', .286, .243), ('wind-diaphragm-shear', .316, .305),
       ('mv-conveyance-study', .353, .350), ('division-26-specifications', .349, .343)]
fix = [('data-hall-device-takeoff', .383, .278), ('cooling-water-flush-plan', .461, .461), ('division-26-specifications', .349, .349)]
assert round(sum(a - b for _, b, a in reg), 3) == -0.087
fig, axes = plt.subplots(1, 2, figsize=(14, 4.6), gridspec_kw={'width_ratios': [5, 3], 'wspace': 0.65})
for ax, rows, head in ((axes[0], reg, 'Flash rewrites Opus\'s rule register: all 5 down'),
                       (axes[1], fix, 'gpt-oss edits the deliverable: 0 up, 1 down')):
    for i, (t, b, a) in enumerate(rows[::-1]):
        ax.plot([b, a], [i, i], color=GRID, lw=5, solid_capstyle='round', zorder=1)
        ax.scatter([b], [i], s=110, color=ORANGE, zorder=3, label='Opus as filed' if i == 0 else None)
        ax.scatter([a], [i], s=110 if a < b else 70, color=VERM if a < b else MUTED, marker='D', zorder=4, edgecolor='white', linewidth=1, label='after the repair' if i == 0 else None)
        ax.text(max(a, b) + 0.012, i, f'{a - b:+.3f}' if a != b else 'no change', va='center', fontsize=12, color=VERM if a < b else MUTED)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([t for t, _, _ in rows[::-1]], color=INK)
    ax.set_xlim(0.22, 0.52); ax.set_ylim(-0.6, len(rows) - 0.4); ax.set_title(head, fontsize=14); ax.set_xlabel('task score (offline regrade)')
    ax.grid(axis='x', color=GRID, lw=0.8)
axes[0].legend(loc='lower right', fontsize=12)
title(fig, 'Repairing gate 2 after the fact lost every time',
      'The weaker checker mostly "fixed" values Opus had right and left the rules Opus broke untouched.')
fig.savefig('fig/fig6_repairs.png'); print('ok')
