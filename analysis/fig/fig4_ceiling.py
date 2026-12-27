# Gates figure: on the 4 check tasks with O' recorded, how much of each Opus score the all-or-nothing hard gate took.
# Item score = 0.4 p + 0.6 [h=1] O'. Actual = the template manifest reward; ceiling = same p and O' with h=1
# (research/council_1125/question.md; device p 22/23, O' 0.932; wind O' 0.82; roof O' 0.72).
from style import *
T = [('data-hall-device-takeoff', 0.383, 0.94), ('wind-diaphragm-shear', 0.316, 0.81),
     ('seismic-diaphragm-shear', 0.316, 0.77), ('roof-deck-design', 0.286, 0.72)]
assert round(sum(a for _, a, _ in T), 2) == 1.30 and round(sum(c for *_, c in T), 2) == 3.24
fig, ax = figure(3.3)
for i, (n, a, c) in enumerate(T[::-1]):
    ax.barh(i, a, color=BLUE, height=.6, label='scored' if i == 0 else None); ax.barh(i, c - a, left=a, color='white', edgecolor=ORANGE, hatch='////', height=.6, lw=1.2, label='lost because one or more hard rules were broken' if i == 0 else None)
    ax.text(a - .012, i, f'{a:.2f}', ha='right', va='center', color='white', weight='bold'); ax.text(c + .012, i, f'{c:.2f}', va='center', weight='bold')
names(ax, [TASK[n] for n, *_ in T[::-1]]); ax.set_xlim(0, 1.03); ax.set_ylim(-.5, 4.25); ax.set_xticks([0, .25, .5, .75, 1]); ax.set_xlabel('task score'); ax.legend(loc='upper left', ncol=2, borderaxespad=0, handlelength=1.6)
head(fig, 'Four designs scored 1.30 in total. With every hard rule kept: about 3.24', 'Claude Opus 5.5. An estimate: same quality and same checks passed,\nonly the all-or-nothing switch flipped.')
save(fig, 'fig/fig4_ceiling.png')
