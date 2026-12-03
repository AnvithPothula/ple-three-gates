"""Per-trial compute next to each funnel row -> fig/compute.json (small, committed; trajectories are not).
calls = model requests: Opus = agent steps in the template trajectory; my runs = serve_requests in Harbor's result.json.
tokens/seconds from the eval's results.json where recorded."""
import glob, json, os
from pathlib import Path
OUT = Path(__file__).resolve().parents[1]; PP = Path.home() / 'pele-pilot'
def jl(p):
    try: return json.load(open(p))
    except Exception: return {}
rows = []
for f in glob.glob(str(OUT / 'ext/template/artifacts/*/trajectory.json')):
    t = jl(f); task = Path(f).parent.name
    rows.append(dict(model='opus-5.5', harness='template', task=task, calls=sum(s.get('source') == 'agent' for s in t.get('steps', []))))
for d in sorted(glob.glob(str(PP / 'runs_dev/*'))) + [str(PP / 'runs_robust')]:
    name = os.path.basename(d)
    if name == '1126-1754': continue
    model = 'gpt-oss-120b' if name[:4] in ('1126', '1127') else 'gemini-3-flash'
    harness = 'hermes' if name[:4] in ('1125', '1126', '1127') else ('pi-robust' if name != 'runs_robust' else None)
    for res in glob.glob(d + '/*/attempt*/jobs/dev/*/result.json') + glob.glob(d + '/*/jobs/dev/*/result.json'):
        tr = Path(res).parent; task = tr.name.split('__')[0]
        h = harness or ('pi-control' if '__control' in str(tr) else 'pi-robust')
        a = jl(res).get('agent_result') or {}
        md = a.get('metadata') or {}
        # results.json (one level above attempt*/jobs) carries seconds + tokens per task
        top = next((x for x in (jl(p) for p in glob.glob(str(tr.parents[3] / 'results.json')) + glob.glob(str(tr.parents[2] / 'results.json'))) if x), {})
        tk = next((t for t in top.get('tasks', []) if t.get('id') == task), {})
        rows.append(dict(model=model, harness=h, run=name, task=task, trial=str(tr.relative_to(PP)), calls=md.get('serve_requests'),
                         tokens=(a.get('n_input_tokens') or 0) + (a.get('n_output_tokens') or 0) or None,
                         seconds=tk.get('seconds')))
json.dump(rows, open(OUT / 'fig/compute.json', 'w'), indent=1)
import collections
c = collections.defaultdict(list)
for r in rows: c[(r['model'], r['harness'])].append(r['calls'])
for k, v in c.items(): print(k, len(v), 'calls known', sum(x is not None for x in v), sorted(x for x in v if x)[:3], '...')
