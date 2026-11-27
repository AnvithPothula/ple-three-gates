"""E1: gate funnel per (model, harness) from files on disk -> fig/funnel.json + printed table.
Gate 1 = filed (a deliverable was graded); gate 2 = every hard rule kept (checks tasks: items with h=1);
quality = reward. Sources: template Opus manifest + regrade (runs/regrade_checks), pi Flash dev runs
(runs_dev 11-21..11-24, runs_robust), hermes Flash dev runs (runs_dev 11-25)."""
import glob, json, os, re, shutil, sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
# FUNNEL_SRC=repro reads the committed copy (repro/pele, repro/pele-pilot) instead of my local run dirs
REPRO = os.environ.get('FUNNEL_SRC')
PELE = Path(REPRO) / 'pele' if REPRO else OUT
PP = Path(REPRO) / 'pele-pilot' if REPRO else Path.home() / 'pele-pilot'
CARDS = {json.loads(l)['task_id']: json.loads(l) for l in open(PELE / 'data/task_cards.jsonl')}
USED = [PELE / 'data/task_cards.jsonl', PELE / 'ext/template/artifacts/manifest.json']

def jl(p):
    try:
        return json.load(open(p))
    except Exception:
        return {}

def gate2(ver):
    """(items passing all hard rules, items) for a checks verifier dir, else None."""
    m, ps = jl(ver / 'metrics.json'), jl(ver / 'paper_score.json')
    n = ps.get('items')
    rate = m.get('hard_pass_rate', m.get('hard_rate', m.get('G_rate')))
    note = ps.get('note', '')
    if rate is None:
        g = re.search(r'G=(\d)', note) or re.search(r'G_rate=([\d.]+)', note)
        rate = float(g.group(1)) if g else None
    if n is None or rate is None:
        return None
    return round(rate * n), n

def trial(ver):
    txt = ' '.join(open(f, errors='ignore').read() for f in glob.glob(str(ver / '*')) if os.path.isfile(f))
    filed = 'ERR_NO_SUBMISSION' not in txt
    r = jl(ver / 'reward.json')
    reward = r.get('reward', r) if isinstance(r, dict) else r
    if not isinstance(reward, (int, float)) and (ver / 'reward.txt').is_file():  # hermes runs write reward.txt
        try:
            reward = float((ver / 'reward.txt').read_text().split()[0])
        except (ValueError, IndexError):
            pass
    reward = reward if isinstance(reward, (int, float)) else None
    return (filed if reward is not None else None), reward  # no reward = infra failure (Harbor/evaluator), not the model

rows = []
# Opus (template harness = pi-based "my-harness"), committed artifacts
man = jl(PELE / 'ext/template/artifacts/manifest.json')['tasks']
reg = {p.split('/')[-3].split('__')[0]: Path(p).parent
       for p in glob.glob(str(PELE / 'runs/regrade_checks/attempt*/jobs/dev/*/verifier/paper_score.json'))}
USED += reg.values()
for t, v in man.items():
    rows.append(dict(model='opus-5.5', harness='template', task=t, filed=bool(v['files']),
                     reward=v['reward'], gate2=gate2(reg[t]) if t in reg else None))
# Flash dev runs
for d in sorted(glob.glob(str(PP / 'runs_dev/*'))) + [str(PP / 'runs_robust')]:
    name = os.path.basename(d)
    if name == '1126-1754':  # gpt-oss smoke at reasoning=high: empty replies, superseded (JOURNAL 11-26)
        continue
    model = 'gpt-oss-120b' if name[:4] in ('1126', '1127') else 'gemini-3-flash'  # E3 + its 11-27 rerun
    harness = 'hermes' if name[:4] in ('1125', '1126', '1127') else ('pi-robust' if name != 'runs_robust' else None)
    for ver in glob.glob(d + '/*/attempt*/jobs/dev/*/verifier') + glob.glob(d + '/*/jobs/dev/*/verifier'):
        ver = Path(ver)
        t = ver.parent.name.split('__')[0]
        h = harness or ('pi-control' if '__control' in str(ver) else 'pi-robust')
        filed, reward = trial(ver)
        USED.append(ver)
        rows.append(dict(model=model, harness=h, task=t, filed=filed, reward=reward,
                         gate2=gate2(ver), run=name))

# one row per (model, harness, run, task): retried attempts keep the last graded one
dedup = {}
for r in rows:
    k = (r['model'], r['harness'], r.get('run'), r['task'])
    if k not in dedup or r['reward'] is not None or dedup[k]['reward'] is None:
        dedup[k] = r
rows = list(dedup.values())
json.dump(rows, open(OUT / 'fig/funnel.json', 'w'), indent=1)
for key in sorted({(r['model'], r['harness']) for r in rows}):
    R = [r for r in rows if (r['model'], r['harness']) == key]
    ck = [r for r in R if CARDS.get(r['task'], {}).get('grading', '').startswith('checks')]
    g = [r['gate2'] for r in ck if r['gate2']]
    rw = [r['reward'] for r in R if r['reward'] is not None]
    print(f"{key[0]:15} {key[1]:11} runs {len(R):3}  filed {sum(bool(r['filed']) for r in R):3}/{sum(r['filed'] is not None for r in R):<3}"
          f" gate2 items {sum(a for a, b in g)}/{sum(b for a, b in g)} on {len(g)} checks runs"
          f"  mean reward {sum(rw) / max(len(rw), 1):.3f}")

if __name__ == '__main__':
    assert all(r['filed'] in (True, False, None) for r in rows)
    if '--export' in sys.argv:  # copy every input read above into repro/, same layout
        for src in USED:
            root, sub = (OUT, 'pele') if str(src).startswith(str(OUT)) else (PP, 'pele-pilot')
            dst = OUT / 'repro' / sub / src.relative_to(root)
            (dst if src.is_dir() else dst.parent).mkdir(parents=True, exist_ok=True)  # keep empty dirs: infra-failure rows
            for f in (src.iterdir() if src.is_dir() else [src]):
                if f.is_file():
                    shutil.copy2(f, dst / f.name if src.is_dir() else dst)
        print('exported', len(USED), 'inputs to', OUT / 'repro')
