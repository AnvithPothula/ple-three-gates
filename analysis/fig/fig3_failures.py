# Fig 3: where Opus loses hard constraints on the 8 graded check tasks (template artifacts, regraded 11-17/18).
# Data: gate/REPORT.md + gate/scores.json (hand-checked recall of a Flash-written checklist).
import json, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
s = json.load(open('gate/scores.json'))['per_task']
rows = sorted(s.items(), key=lambda kv: kv[1]['hand'][1])
names = [k for k, _ in rows]; known = [v['hand'][0] for _, v in rows]; miss = [v['hand'][1] - v['hand'][0] for _, v in rows]
causes = [('Exclusion (text a project fact rules out)', 8), ('Cross-document value', 3), ('Table-row value', 3),
          ('Allowed by instruction, forbidden by code', 2), ('Grader-only threshold', 1), ('Model-file value', 1)]
assert sum(known) == 24 and sum(miss) == 18 and sum(c for _, c in causes) == 18
BLUE, ORANGE, INK, MUTED = '#0072B2', '#E69F00', '#222222', '#666666'
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={'width_ratios': [1.25, 1]})
y = range(len(names))
a.barh(y, known, color=BLUE, height=0.6, label='On the checklist, still failed (24)', edgecolor='white', linewidth=2)
a.barh(y, miss, left=known, color=ORANGE, height=0.6, label='Not on the checklist (18)', edgecolor='white', linewidth=2)
a.set_yticks(list(y)); a.set_yticklabels(names, color=INK)
for i, (k, m) in enumerate(zip(known, miss)): a.text(k + m + 0.15, i, f'{k + m}', va='center', color=MUTED, fontsize=9)
a.set_xlabel('hard-constraint failures by Claude Opus 5.5 (template harness)', color=MUTED)
a.set_title('42 hard failures: 57% were constraints a checklist already named', loc='left', fontsize=11, color=INK)
a.legend(frameon=False, loc='lower right', fontsize=9)
b.barh(range(len(causes)), [c for _, c in causes][::-1], color=ORANGE, height=0.6)
b.set_yticks(range(len(causes))); b.set_yticklabels([n for n, _ in causes][::-1], color=INK, fontsize=9)
for i, (_, c) in enumerate(causes[::-1]): b.text(c + 0.1, i, str(c), va='center', color=MUTED, fontsize=9)
b.set_title('Why the other 18 were missed', loc='left', fontsize=11, color=INK)
b.set_xlabel('failures', color=MUTED)
for ax in (a, b):
    for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    ax.spines['left'].set_color('#cccccc'); ax.spines['bottom'].set_color('#cccccc'); ax.tick_params(colors=MUTED)
fig.tight_layout(); fig.savefig('fig/fig3_failures.png', dpi=200); print('ok')
