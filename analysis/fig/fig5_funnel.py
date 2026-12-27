# Funnel figure: the cross-model table (fig/funnel.json, written by funnel.py) as three gates side by side.
import json
from style import *
from pathlib import Path
P = Path(__file__).resolve().parents[1]
rows = json.load(open(P / 'fig/funnel.json'))
cards = {json.loads(l)['task_id']: json.loads(l) for l in open(P / 'data/task_cards.jsonl')} if (P / 'data/task_cards.jsonl').exists() else None
K = [('opus-5.5', 'template', 'Claude Opus 5.5\ntemplate pi'), ('gemini-3-flash', 'hermes', 'Gemini 3 Flash\nhermes + guard'),
     ('gemini-3-flash', 'pi-robust', 'Gemini 3 Flash\npi + robust wrapper'), ('gpt-oss-120b', 'hermes', 'gpt-oss-120b\nhermes + guard')]
stats = []
for m, h, lab in K:
    R = [r for r in rows if (r['model'], r['harness']) == (m, h)]
    filed = sum(bool(r['filed']) for r in R); graded = sum(r['filed'] is not None for r in R)
    g = [r['gate2'] for r in R if r['gate2'] and (cards is None or cards.get(r['task'], {}).get('grading', '').startswith('checks'))]
    kept, items = sum(a for a, b in g), sum(b for a, b in g)
    rw = [r['reward'] for r in R if r['reward'] is not None]
    stats.append((lab, m, filed, graded, kept, items, sum(rw) / len(rw)))
assert [(s[2], s[3], s[4], s[5]) for s in stats] == [(27, 29, 3, 38), (5, 5, 0, 14), (27, 30, 0, 37), (13, 24, 0, 6)], stats
fig, axs = figure(3.7, 1, 3, sharey=True); y = range(len(stats))[::-1]
panels = [('Gate 1: filed a file', lambda s: s[2] / s[3], lambda s: f'{s[2]} of {s[3]}'), ('Gate 2: kept every rule', lambda s: s[4] / s[5], lambda s: f'{s[4]} of {s[5]}'), ('Mean score', lambda s: s[6], lambda s: f'{s[6]:.3f}')]
for ax, (t, f, l) in zip(axs, panels):
    for yi, s in zip(y, stats):
        v = f(s); ax.barh(yi, 1, color=TRACK, height=.56); ax.barh(yi, v, color=BLUE, height=.56); ins = v > .45
        ax.text(v - .03 if ins else v + .03, yi, l(s), va='center', ha='right' if ins else 'left', color='white' if ins else INK, weight='bold')
    ax.set_title(t); ax.set_xlim(0, 1); ax.set_xticks([]); ax.spines[['bottom', 'left']].set_visible(False)
axs[0].set_yticks(list(y), [s[0] for s in stats], color=INK, linespacing=1.3); [x.tick_params(length=0) for x in axs]
head(fig, 'Opus files almost everything, then breaks a hard rule on 35 of 38 items', 'The cheaper models never clear gate 2 at all. 29 PLE dev tasks, regraded offline. A full grey track is 100%.')
save(fig, P / 'fig/fig5_funnel.png'); print([s[-1] for s in stats])
