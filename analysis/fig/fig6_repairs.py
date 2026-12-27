# After-the-fact repairs of gate 2, each regraded offline with the kit verifiers.
# Register rewrite (Flash rewrites Opus's constraint register): gate2/REPORT.md, 11-18.
# Rule-keeping pass (gpt-oss-120b find/replace edits on Opus's deliverable): JOURNAL.md 2026-11-26 (gate3/rulefix.py).
from style import *
reg = [('seismic-diaphragm-shear', .316, .292), ('roof-deck-design', .286, .243), ('wind-diaphragm-shear', .316, .305),
       ('mv-conveyance-study', .353, .350), ('division-26-specifications', .349, .343)]
fix = [('data-hall-device-takeoff', .383, .278), ('cooling-water-flush-plan', .461, .461), ('division-26-specifications', .349, .349)]
assert round(sum(a - b for _, b, a in reg), 3) == -0.087
fig, axes = figure(4.7, 2, 1, sharex=True, gridspec_kw={'height_ratios': [5, 3]})
for ax, rows, t in ((axes[0], reg, "Flash rewrites Opus's rule list: 5 of 5 go down"), (axes[1], fix, 'gpt-oss edits the finished file: 1 down, 2 unchanged')):
    for i, (n, b, a) in enumerate(rows[::-1]):
        ax.plot([b, a], [i, i], color=FAINT, lw=3, zorder=1); ax.scatter([b], [i], s=80, color=BLUE, zorder=3, edgecolor='white', linewidth=1, label='as Opus filed it' if i == 0 else None); ax.scatter([a], [i], s=62 if a < b else 26, color=ORANGE, marker='D', zorder=4, edgecolor='white', linewidth=1, label='after the repair' if i == 0 else None)
        ax.text(.505, i, f'{a - b:+.3f}'.replace('-', '\u2212') if a != b else 'no change', va='center', ha='right', weight='bold' if a < b else 'normal', color=INK if a < b else MUTED)
    names(ax, [TASK[n] for n, _, _ in rows[::-1]]); ax.set_xlim(.23, .507); ax.set_ylim(-.6, len(rows) - .4); ax.set_title(t); ax.grid(axis='x')
axes[0].legend(loc='upper right', bbox_to_anchor=(.9, 1)); axes[1].set_xlabel('task score, regraded offline'); axes[1].set_xticks([.25, .3, .35, .4, .45])
head(fig, 'Repairing the file afterwards never raised a score', 'The weaker checker mostly "fixed" values Opus had right and left the rules it broke untouched.')
save(fig, 'fig/fig6_repairs.png')
