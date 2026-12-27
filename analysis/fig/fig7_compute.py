# Dev-set score vs model calls per task (my offline dev runs + the template's Opus artifacts). Data: fig/compute.json
# (calls) joined to fig/funnel.json (reward) on (model, harness, run, task); Opus by task. Built by fig/compute.py, fig/funnel.py.
import json, statistics as st
from style import *
calls = {(r['model'], r['harness'], r.get('run'), r['task']): r['calls'] for r in json.load(open('fig/compute.json'))}
pts = {}
for r in json.load(open('fig/funnel.json')):
    c = calls.get((r['model'], r['harness'], r.get('run'), r['task']))
    if c and r['reward'] is not None: pts.setdefault((r['model'], r['harness']), []).append((c, r['reward']))
CFG = [(('opus-5.5', 'template'), 'Claude Opus 5.5, template pi'), (('gemini-3-flash', 'hermes'), 'Gemini 3 Flash, hermes'),
       (('gemini-3-flash', 'pi-robust'), 'Gemini 3 Flash, pi + wrapper'), (('gpt-oss-120b', 'hermes'), 'gpt-oss-120b, hermes')]
op = sorted(pts[CFG[0][0]]); half = len(op) // 2
lo, hi = st.mean(s for _, s in op[:half]), st.mean(s for _, s in op[half:])
assert len(op) == 29 and lo > hi
fig, axs = figure(5.4, 2, 2, sharex=True, sharey=True); every = [q for k, _ in CFG for q in pts[k]]
for ax, (k, name) in zip(axs.flat, CFG):
    p = pts[k]; mc, ms = st.median(c for c, _ in p), st.mean(s for _, s in p); ax.scatter(*zip(*every), s=12, color=GRID, zorder=1); ax.scatter(*zip(*p), s=34, color=BLUE, edgecolor='white', linewidth=.8, zorder=3)
    ax.set_title(name, pad=19); ax.text(0, 1.025, f'{len(p)} tasks, median {mc:.0f} calls, mean score {ms:.3f}', transform=ax.transAxes, color=MUTED); ax.grid(axis='y'); print(name, len(p), mc, round(ms, 3))
o = axs[0, 0]; mid = st.median(c for c, _ in op)
for x, v in (([20, mid], lo), ([mid, 160], hi)): o.plot(x, [v, v], color=ORANGE, lw=3, zorder=2, solid_capstyle='butt')
o.set_xscale('log'); o.set_xlim(10, 800); o.set_ylim(-.05, 1.05); o.set_xticks([10, 30, 100, 300], ['10', '30', '100', '300']); o.minorticks_off(); fig.supxlabel('model calls per task, log scale', size=10, color=MUTED); fig.supylabel('task score', size=10, color=MUTED)
head(fig, 'The model sets the level; more calls did not come with more score', f'One dot per dev task; pale dots are the other three setups. Orange: Opus averaged\n{lo:.3f} on its 14 tasks with the fewest calls and {hi:.3f} on the other 15.')
save(fig, 'fig/fig7_compute.png')
