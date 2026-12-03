# Score vs cost per task, every model x harness pair on the 56 hidden test tasks (ple-bench.com, pulled 11-27).
# Data: research/leaderboard_1127.csv (146 pairs, 3 runs each). Step line = Pareto frontier (best score at or below each cost).
import csv
from pathlib import Path
from style import *
P = Path(__file__).resolve().parents[1]
rows = [dict(r, score=float(r['score']), usd=float(r['usd_per_task'])) for r in csv.DictReader(open(P / 'research/leaderboard_1127.csv'))]
assert len(rows) == 146
assert max(r['score'] for r in rows if r['usd'] < 0.65) < 0.065
best = max(rows, key=lambda r: r['score']); assert (best['model'], best['harness']) == ('Gemini 4 Neon', 'hermes')
assert min(r['usd'] for r in rows if r['score'] > 0.4) > 4
front, top = [], -1
for r in sorted(rows, key=lambda r: (r['usd'], -r['score'])):
    if r['score'] > top: front.append(r); top = r['score']
fig, ax = plt.subplots(figsize=(12, 6))
o = [r for r in rows if r['harness'] != 'hermes']; h = [r for r in rows if r['harness'] == 'hermes']
ax.scatter([r['usd'] for r in o], [r['score'] for r in o], s=28, color='#c8c8c8', label='other harnesses', zorder=2)
ax.scatter([r['usd'] for r in h], [r['score'] for r in h], s=55, color=BLUE, edgecolor='white', linewidth=1.5, label='hermes (my harness)', zorder=3)
xs = [f['usd'] for f in front] + [600]; ys = [f['score'] for f in front] + [front[-1]['score']]
ax.step(xs, ys, where='post', color=INK, lw=1.6, zorder=4, label='best score at or below that cost')
plateau = [f for f in front if f['usd'] >= 7]
dear = max(r['usd'] for r in rows); assert plateau[0]['score'] == 0.468 and 50 < dear < 60
ax.fill_between([7, 600], 0.468, best['score'], color=GREEN, alpha=0.12, lw=0, zorder=1)
ax.text(75, 0.395, f'plateau:\n\\$7 → \\${dear:.0f} a task\nbuys 0.468 → 0.525', fontsize=12, color=GREEN, va='center', weight='bold')
ax.axvspan(0.003, 0.65, color=ORANGE, alpha=0.10, zorder=1)
ax.text(0.0045, 0.36, 'under \\$0.65 a task,\nno pair reaches 0.065', fontsize=12, color='#9a6b00')
lab = {('Gemini 4 Neon', 'hermes'): ('my entry: Gemini 4 Neon, hermes\n0.525 at \\$18.13', (-235, 12)),
       ('Claude Opus 5.5', 'openhands'): ('best Opus 5.5 pair: 0.486', (14, -22)),
       ('Gemini 3.8 Flash', 'hermes'): ('Gemini 3.8 Flash, hermes: 0.174', (14, -4)),
       ('gpt-oss 120B', 'hermes'): ('gpt-oss-120b, hermes: 0.037', (-150, 42))}
for r in rows:
    k = (r['model'], r['harness'])
    if k in lab:
        ax.annotate(lab[k][0], (r['usd'], r['score']), xytext=lab[k][1], textcoords='offset points', fontsize=12, color=INK,
                    arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.8, shrinkA=0, shrinkB=7))
        ax.scatter([r['usd']], [r['score']], s=110, facecolor='none', edgecolor=ORANGE, linewidth=2.2, zorder=5)
ax.set_xscale('log'); ax.set_xlim(0.003, 600); ax.set_ylim(-0.01, 0.6)
ax.set_xlabel('cost per task (US$, log scale)'); ax.set_ylabel('mean score, 56 hidden tasks')
ax.grid(axis='y', color=GRID, lw=0.8); ax.legend(loc='upper left', fontsize=12)
title(fig, 'Score climbs with spend up to about \\$7 a task, then flattens near 0.5',
      '146 model x harness pairs on the PLE board, 3 runs each (pulled 2026-11-27). Headroom: the best pair scores 0.525 of 1.')
fig.savefig(P / 'fig/fig2_score_cost.png')
print('frontier', [(f['model'], f['harness'], f['usd'], f['score']) for f in plateau])
