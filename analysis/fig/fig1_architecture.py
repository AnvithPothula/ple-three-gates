# Fig 1: my entry = the kit's hermes harness on Gemini 4 Neon + a deliverable guard in solve()
# (source: entry/serve.py in my repo, deliverables()/guard()/solve()).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
INK, MUTED, BLUE, GREY = '#222222', '#666666', '#0072B2', '#f2f2f2'
fig, ax = plt.subplots(figsize=(12, 4.4)); ax.set_xlim(0, 12); ax.set_ylim(0, 4.4); ax.axis('off')
def box(x, y, w, h, title, body, edge, fill='white'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', fc=fill, ec=edge, lw=1.6))
    ax.text(x + 0.15, y + h - 0.22, title, fontsize=10.5, color=INK, weight='bold', va='top')
    ax.text(x + 0.15, y + h - 0.6, body, fontsize=8.8, color=MUTED, va='top', linespacing=1.35)
def arrow(x1, y1, x2, y2, label='', c=MUTED):
    ax.annotate('', (x2, y2), (x1, y1), arrowprops=dict(arrowstyle='->', color=c, lw=1.4))
    if label: ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, label, fontsize=8, color=c, ha='center')
box(0.2, 0.9, 2.3, 2.3, 'PLE task container', 'instruction.md\nproject documents\nMCP: docs, sheets,\nemail, CAD\n2 CPU / 4 GB / 6 h', '#999999', GREY)
box(3.1, 0.9, 2.9, 2.3, 'Kit hermes harness', 'hermes-agent v0.22.2\nmodel: Gemini 4 Neon\nshell + file tools run in\nthe container via relay\nprompt and budget unchanged', '#999999', GREY)
box(6.6, 0.9, 2.7, 2.3, '1  Deliverable guard', 'read the path from the\ninstruction ("deliverable\nto /abs/path"); missing or\nempty when hermes stops?\ncopy the newest same-name\nfile written this run there', BLUE)
box(9.9, 0.9, 1.9, 2.3, '2  Always done', 'hermes crash:\ncaught, guard\nstill runs,\nharness returns\ndone, never error', BLUE)
arrow(2.5, 2.05, 3.1, 2.05, 'WebSocket'); arrow(6.0, 2.05, 6.6, 2.05, 'stops'); arrow(9.3, 2.05, 9.9, 2.05)
ax.text(0.2, 4.05, 'Blue = what I added (about 95 lines in serve.py; submission.yaml swaps the model). Grey = the kit\'s hermes-opus sample, byte-identical.', fontsize=9.5, color=INK)
ax.text(0.2, 0.35, 'Gate 1 (filed) is the only gate the guard touches. Gates 2 and 3 are the model\'s job.', fontsize=9, color=MUTED)
fig.tight_layout(); fig.savefig('fig/fig1_architecture.png', dpi=200); print('ok')
