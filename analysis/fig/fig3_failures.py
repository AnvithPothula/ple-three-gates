# Failure breakdown: where Opus loses hard constraints on the 8 graded check tasks (template artifacts, regraded 11-17/18).
# Data: gate/scores.json (hand-checked recall of a Flash-written checklist) + gate/REPORT.md (causes of the 18 misses).
import json
from style import *
s = json.load(open('gate/scores.json'))['per_task']
rows = sorted(s.items(), key=lambda kv: kv[1]['hand'][1])
names = [k for k, _ in rows]; known = [v['hand'][0] for _, v in rows]; miss = [v['hand'][1] - v['hand'][0] for _, v in rows]
causes = [('Exclusion: a project\nfact rules the text out', 8), ('Value from another\ndocument', 3), ('Value from a table row', 3),
          ('Allowed by the instruction,\nforbidden by code', 2), ('Threshold only the\ngrader states', 1), ('Value from the\nmodel file', 1)]
assert sum(known) == 24 and sum(miss) == 18 and sum(c for _, c in causes) == 18
fig, (a, b) = plt.subplots(1, 2, figsize=(14, 5.6), gridspec_kw={'width_ratios': [1.25, 1], 'wspace': 0.55})
y = range(len(names))
a.barh(y, known, color=BLUE, height=0.62, edgecolor='white', linewidth=2)
a.barh(y, miss, left=known, color=ORANGE, height=0.62, edgecolor='white', linewidth=2)
a.set_yticks(list(y)); a.set_yticklabels(names, color=INK)
for i, (k, m) in enumerate(zip(known, miss)): a.text(k + m + 0.2, i, f'{k + m}', va='center', color=INK)
a.set_xlabel('hard-rule failures, Claude Opus 5.5'); a.set_title('By task', fontsize=14)
a.text(4.6, 1.0, 'on the checklist,\nbroken anyway (24)', color=BLUE, fontsize=12.5, weight='bold')
a.text(4.6, -0.2, 'not on the checklist (18)', color=ORANGE, fontsize=12.5, weight='bold')
b.barh(range(len(causes)), [c for _, c in causes][::-1], color=ORANGE, height=0.62)
b.set_yticks(range(len(causes))); b.set_yticklabels([n for n, _ in causes][::-1], color=INK)
for i, (_, c) in enumerate(causes[::-1]): b.text(c + 0.12, i, str(c), va='center', color=INK)
b.set_title('What the checklist missed (the 18)', fontsize=14); b.set_xlabel('failures')
title(fig, '42 hard-rule failures: 24 broke a rule a checklist had already written down',
      'Opus 5.5 on the 8 graded check tasks. A Flash checklist named 57% of the rules Opus went on to break.')
fig.savefig('fig/fig3_failures.png'); print('ok')
