# Funnel figure: the cross-model table (fig/funnel.json, written by funnel.py) as three gates side by side.
import json
from style import *
from pathlib import Path
P = Path(__file__).resolve().parents[1]
rows = json.load(open(P / 'fig/funnel.json'))
cards = {json.loads(l)['task_id']: json.loads(l) for l in open(P / 'data/task_cards.jsonl')} if (P / 'data/task_cards.jsonl').exists() else None
K = [('opus-5.5', 'template', 'Claude Opus 5.5 · template pi'), ('gemini-3-flash', 'hermes', 'Gemini 3 Flash · hermes + guard'),
     ('gemini-3-flash', 'pi-robust', 'Gemini 3 Flash · pi + robust wrapper'), ('gpt-oss-120b', 'hermes', 'gpt-oss-120b · hermes + guard')]
stats = []
for m, h, lab in K:
    R = [r for r in rows if (r['model'], r['harness']) == (m, h)]
    filed = sum(bool(r['filed']) for r in R); graded = sum(r['filed'] is not None for r in R)
    g = [r['gate2'] for r in R if r['gate2'] and (cards is None or cards.get(r['task'], {}).get('grading', '').startswith('checks'))]
    kept, items = sum(a for a, b in g), sum(b for a, b in g)
    rw = [r['reward'] for r in R if r['reward'] is not None]
    stats.append((lab, m, filed, graded, kept, items, sum(rw) / len(rw)))
assert [(s[2], s[3], s[4], s[5]) for s in stats] == [(27, 29, 3, 38), (5, 5, 0, 14), (27, 30, 0, 37), (13, 24, 0, 6)], stats
fig, axs = plt.subplots(1, 3, figsize=(13, 3.7), sharey=True, gridspec_kw={'wspace': 0.12})
y = range(len(stats))[::-1]
panels = [('Gate 1: filed a deliverable', lambda s: s[2] / s[3], lambda s: f'{s[2]} of {s[3]}'),
          ('Gate 2: every hard rule kept', lambda s: s[4] / s[5], lambda s: f'{s[4]} of {s[5]}'),
          ('Mean dev score', lambda s: s[6], lambda s: f'{s[6]:.3f}')]
for ax, (t, f, l) in zip(axs, panels):
    for yi, s in zip(y, stats):
        ax.barh(yi, 1, color=LIGHT, height=0.6)
        ax.barh(yi, f(s), color=MODEL[s[1]], height=0.6)
        v = f(s); inside = v > 0.55
        ax.text(v - 0.03 if inside else v + 0.03, yi, l(s), va='center', ha='right' if inside else 'left',
                color='white' if inside else INK, fontsize=12.5, weight='bold' if inside else 'normal')
    ax.set_title(t, fontsize=13.5); ax.set_xlim(0, 1.0); ax.set_xticks([])
    ax.spines['bottom'].set_visible(False); ax.spines['left'].set_visible(False); ax.tick_params(length=0)
axs[0].set_yticks(list(y)); axs[0].set_yticklabels([s[0] for s in stats], color=INK)
title(fig, 'Opus files almost every task, then fails the hard-rule gate on 35 of 38 items',
      'The cheaper models never clear it at all. 29 PLE dev tasks, regraded offline with the kit verifiers; grey track = 100%.')
fig.savefig(P / 'fig/fig5_funnel.png'); print([s[-1] for s in stats])
