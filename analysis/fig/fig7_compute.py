# Dev-set score vs model calls per task (my offline dev runs + the template's Opus artifacts). Data: fig/compute.json
# (calls) joined to fig/funnel.json (reward) on (model, harness, run, task); Opus by task. Built by fig/compute.py, fig/funnel.py.
import json, statistics as st
from style import *
calls = {(r['model'], r['harness'], r.get('run'), r['task']): r['calls'] for r in json.load(open('fig/compute.json'))}
pts = {}
for r in json.load(open('fig/funnel.json')):
    c = calls.get((r['model'], r['harness'], r.get('run'), r['task']))
    if c and r['reward'] is not None: pts.setdefault((r['model'], r['harness']), []).append((c, r['reward']))
CFG = [(('opus-5.5', 'template'), 'Opus 5.5, template', ORANGE, 'o', (95, 0.56)), (('gemini-3-flash', 'hermes'), 'Gemini 3 Flash, hermes', BLUE, 's', (240, 0.24)),
       (('gemini-3-flash', 'pi-robust'), 'Gemini 3 Flash, pi + robust wrapper', SKY, '^', (11, 0.60)), (('gpt-oss-120b', 'hermes'), 'gpt-oss-120b, hermes', GREEN, 'D', (11, 0.33))]
op = sorted(pts[CFG[0][0]]); half = len(op) // 2
lo, hi = st.mean(s for _, s in op[:half]), st.mean(s for _, s in op[half:])
assert len(op) == 29 and lo > hi
fig, ax = plt.subplots(figsize=(12, 6))
for k, name, col, m, xy in CFG:
    p = pts[k]; mc, ms = st.median(c for c, _ in p), st.mean(s for _, s in p)
    ax.scatter([c for c, _ in p], [s for _, s in p], s=34, color=col, marker=m, alpha=0.55, edgecolor='none', zorder=2)
    ax.scatter([mc], [ms], s=260, color=col, marker=m, edgecolor=INK, linewidth=1.5, zorder=4)
    ax.annotate(f'{name}\nmedian {mc:.0f} calls, mean {ms:.3f} (n={len(p)})', (mc, ms), xytext=xy, textcoords='data', fontsize=12, color=INK, zorder=5,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.9, shrinkA=2, shrinkB=9))
    print(name, len(p), mc, round(ms, 3))
ax.axhline(1.0, color=MUTED, lw=1, ls=':'); ax.text(11, 0.97, 'max score 1.0', color=MUTED, fontsize=12, va='top')
ax.text(0.99, 0.70, f'Opus, fewer calls than its median: {lo:.3f}\nOpus, more calls than its median: {hi:.3f}\nmore calls ≠ more score',
        transform=ax.transAxes, ha='right', fontsize=12, color='#9a6b00')
ax.set_xscale('log'); ax.set_xlim(10, 800); ax.set_ylim(-0.03, 1.05)
ax.set_xlabel('model calls per task (log scale)'); ax.set_ylabel('task score, 29 PLE dev tasks'); ax.grid(axis='y', color=GRID, lw=0.8)
title(fig, 'The model sets the level; inside Opus, more calls went with lower scores',
      'Small dots = one task run; big markers = median calls and mean score per configuration. Headroom: Opus is 0.51 short of 1.0.')
fig.savefig('fig/fig7_compute.png')
