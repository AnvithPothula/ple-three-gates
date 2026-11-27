# Fig 2: score vs cost per task, every model x harness pair on the 56 hidden test tasks (ple-bench.com, pulled 11-27).
# Data: research/leaderboard_1127.csv (146 pairs, 3 runs each). Hermes pairs highlighted (my entry's harness).
import csv, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from pathlib import Path
P = Path(__file__).resolve().parents[1]
rows = [dict(r, score=float(r['score']), usd=float(r['usd_per_task'])) for r in csv.DictReader(open(P / 'research/leaderboard_1127.csv'))]
assert len(rows) == 146
cheap = [r for r in rows if r['usd'] < 0.65]
assert max(r['score'] for r in cheap) < 0.065  # the whole sub-$0.65 tier sits under 0.065
best = max(rows, key=lambda r: r['score']); assert (best['model'], best['harness']) == ('Gemini 4 Neon', 'hermes')
assert min(r['usd'] for r in rows if r['score'] > 0.4) > 4  # every pair above 0.4 costs over $4 a task
BLUE, ORANGE, GREY, INK, MUTED = '#0072B2', '#E69F00', '#BBBBBB', '#222222', '#666666'
fig, ax = plt.subplots(figsize=(9, 5))
o = [r for r in rows if r['harness'] != 'hermes']; h = [r for r in rows if r['harness'] == 'hermes']
ax.scatter([r['usd'] for r in o], [r['score'] for r in o], s=22, color=GREY, label='other harnesses', zorder=2)
ax.scatter([r['usd'] for r in h], [r['score'] for r in h], s=40, color=BLUE, edgecolor='white', linewidth=1.5,
           label='hermes (my harness)', zorder=3)
lab = {('Gemini 4 Neon', 'hermes'): 'Gemini 4 Neon, hermes: my entry (0.525, $18.13)',
       ('Claude Opus 5.5', 'openhands'): 'Opus 5.5 best pair (0.486)',
       ('Gemini 3.8 Flash', 'hermes'): 'Gemini 3.8 Flash, hermes (0.174)',
       ('gpt-oss 120B', 'hermes'): 'gpt-oss-120b, hermes (0.037)'}
for r in rows:
    k = (r['model'], r['harness'])
    if k in lab:
        ax.annotate(lab[k], (r['usd'], r['score']), xytext=(8, -3) if r['score'] > 0.1 else (-20, 22), textcoords='offset points',
                    fontsize=9, color=INK)
        ax.scatter([r['usd']], [r['score']], s=70, facecolor='none', edgecolor=ORANGE, linewidth=2, zorder=4)
ax.axvspan(0.003, 0.65, color=ORANGE, alpha=0.08, zorder=1)
ax.text(0.0045, 0.30, 'under $0.65 a task:\nno pair reaches 0.065', fontsize=9, color=MUTED)
ax.set_xscale('log'); ax.set_xlim(0.003, 600); ax.set_ylim(-0.01, 0.58)
ax.set_xlabel('cost per task (US$, log scale)', color=MUTED); ax.set_ylabel('mean score, 56 hidden tasks', color=MUTED)
ax.set_title(r'No pair under \$0.65 a task scores above 0.065; every pair above 0.4 costs over \$4', loc='left',
             fontsize=11, color=INK)
ax.legend(frameon=False, loc='upper left', fontsize=9)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(P / 'fig/fig2_score_cost.png', dpi=160)
print('cheap pairs', len(cheap), 'max', max(r['score'] for r in cheap), '| best', best['model'], best['harness'], best['score'])
