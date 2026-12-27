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
plateau = [f for f in front if f['usd'] >= 7]; dear = max(r['usd'] for r in rows); assert plateau[0]['score'] == 0.468 and 50 < dear < 60
fig, ax = figure(4.9); opus = max((r for r in rows if r['model'] == 'Claude Opus 5.5'), key=lambda r: r['score']); assert round(opus['score'], 3) == .486
o = [r for r in rows if r['harness'] != 'hermes']; h = [r for r in rows if r['harness'] == 'hermes']
ax.scatter([r['usd'] for r in o], [r['score'] for r in o], s=22, color=FAINT, label='other harnesses', zorder=2)
ax.scatter([r['usd'] for r in h], [r['score'] for r in h], s=42, color=BLUE, edgecolor='white', linewidth=1, label='hermes, the harness I use', zorder=4)
ax.scatter([opus['usd']], [opus['score']], s=64, marker='D', color=ORANGE, edgecolor='white', linewidth=1, label='best Opus 5.5 pair: 0.486', zorder=5)
ax.step([f['usd'] for f in front] + [dear], [f['score'] for f in front] + [front[-1]['score']], where='post', color=INK, lw=1.4, zorder=3, label='best score for that money')
me, fl, gp = (next(r for r in h if r['model'] == m) for m in ('Gemini 4 Neon', 'Gemini 3.8 Flash', 'gpt-oss 120B'))
ax.annotate(f"My entry, Gemini 4 Neon: {me['score']:.3f}", (me['usd'], me['score']), (0, 11), textcoords='offset points', ha='center', weight='bold')
ax.annotate(f"Gemini 3.8 Flash: {fl['score']:.3f}", (fl['usd'], fl['score']), (-11, 0), textcoords='offset points', ha='right', va='center')
ax.annotate(f"gpt-oss-120b: {gp['score']:.3f}", (gp['usd'], gp['score']), (.16, .1), textcoords='data', ha='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=.9, shrinkA=1, shrinkB=5))
ax.set_xscale('log'); ax.set_xlim(.003, 110); ax.set_ylim(-.015, .62); ax.set_xticks([.01, .1, 1, 10, 100], ['\\$0.01', '\\$0.10', '\\$1', '\\$10', '\\$100']); ax.minorticks_off(); ax.set_yticks([0, .1, .2, .3, .4, .5])
ax.set_xlabel('cost per task, log scale'); ax.set_ylabel('mean score on the 56 hidden tasks'); ax.grid(axis='y'); ax.legend(loc='upper left', bbox_to_anchor=(0, .98))
head(fig, 'Money buys score up to about \\$7 a task, then almost nothing', '146 model and harness pairs on the public PLE board, three runs each, pulled 27 November 2026.\nFrom \\$7 to \\$54 a task, the best score only moves from 0.468 to 0.525. Perfect is 1.0.')
save(fig, P / 'fig/fig2_score_cost.png')
print('frontier', [(f['model'], f['harness'], f['usd'], f['score']) for f in plateau])
