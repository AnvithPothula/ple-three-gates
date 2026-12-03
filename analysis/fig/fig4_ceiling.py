# Gates figure: on the 4 check tasks with O' recorded, how much of each Opus score the all-or-nothing hard gate took.
# Item score = 0.4 p + 0.6 [h=1] O'. Actual = the template manifest reward; ceiling = same p and O' with h=1
# (research/council_1125/question.md; device p 22/23, O' 0.932; wind O' 0.82; roof O' 0.72).
from style import *
T = [('data-hall-device-takeoff', 0.383, 0.94), ('wind-diaphragm-shear', 0.316, 0.81),
     ('seismic-diaphragm-shear', 0.316, 0.77), ('roof-deck-design', 0.286, 0.72)]
assert round(sum(a for _, a, _ in T), 2) == 1.30 and round(sum(c for *_, c in T), 2) == 3.24
fig, ax = plt.subplots(figsize=(11, 3.9))
for i, (n, a, c) in enumerate(T[::-1]):
    ax.barh(i, a, color=ORANGE, height=0.62)
    ax.barh(i, c - a, left=a, color='white', edgecolor=ORANGE, hatch='///', height=0.62, lw=1.2)
    ax.text(a / 2, i, f'{a:.2f}', ha='center', va='center', color=INK, weight='bold')
    ax.text(c + 0.015, i, f'{c:.2f} with every hard rule kept', va='center', color=MUTED, fontsize=12)
ax.set_yticks(range(len(T))); ax.set_yticklabels([n for n, *_ in T[::-1]], color=INK)
ax.set_xlim(0, 1.32); ax.set_xticks([0, 0.25, 0.5, 0.75, 1]); ax.set_xlabel('task score (Claude Opus 5.5, template harness)')
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=ORANGE, label='scored'), Patch(fc='white', ec=ORANGE, hatch='///', label='lost at the hard-rule gate')],
          loc='upper center', bbox_to_anchor=(0.5, -0.22), ncol=2)
title(fig, 'One broken hard rule cost Opus more than it scored: 1.30 → 3.24 on four tasks',
      "Check items score 0.4·p + 0.6·[every hard rule kept]·O'. Same analysis, same checks passed; only the switch differs.")
fig.savefig('fig/fig4_ceiling.png'); print('ok')
