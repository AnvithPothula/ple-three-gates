# Failure breakdown: where Opus loses hard constraints on the 8 graded check tasks (template artifacts, regraded 11-17/18).
# Data: gate/scores.json (hand-checked recall of a Flash-written checklist) + gate/REPORT.md (causes of the 18 misses).
import json
from style import *
s = json.load(open('gate/scores.json'))['per_task']
rows = sorted(s.items(), key=lambda kv: kv[1]['hand'][1])
names = [k for k, _ in rows]; known = [v['hand'][0] for _, v in rows]; miss = [v['hand'][1] - v['hand'][0] for _, v in rows]
causes = [('Exclusion: a project fact rules the text out', 8), ('Value from another document', 3), ('Value from a table row', 3),
          ('Allowed by the instruction, forbidden by code', 2), ('Threshold only the grader states', 1), ('Value from the model file', 1)]
assert sum(known) == 24 and sum(miss) == 18 and sum(c for _, c in causes) == 18
fig, (a, b) = figure(6.3, 2, 1, gridspec_kw={'height_ratios': [8, 6]}); y = range(len(names_ := names)); from style import names as label
a.barh(y, known, color=BLUE, height=.62, edgecolor='white', linewidth=1.5, label='on the checklist, broken anyway (24)'); a.barh(y, miss, left=known, color=ORANGE, height=.62, edgecolor='white', linewidth=1.5, label='not on the checklist (18)')
label(a, [TASK[n] for n in names_]); [a.text(k + m + .15, i, f'{k + m}', va='center') for i, (k, m) in enumerate(zip(known, miss))]
a.set_title('All 42, by task'); a.legend(loc='lower right')
b.barh(range(len(causes)), [c for _, c in causes][::-1], color=ORANGE, height=.62); label(b, [n for n, _ in causes][::-1]); [b.text(c + .15, i, str(c), va='center') for i, (_, c) in enumerate(causes[::-1])]
b.set_title('Why the checklist missed 18 of them')
for x in (a, b): x.set_xlim(0, 12); x.set_xticks([]); x.spines['bottom'].set_visible(False)
head(fig, 'Opus broke 24 rules that a cheap checklist had already written down', "Claude Opus 5.5's 42 hard-rule failures on the 8 graded checks tasks. The checklist was written by Gemini Flash.")
save(fig, 'fig/fig3_failures.png')
