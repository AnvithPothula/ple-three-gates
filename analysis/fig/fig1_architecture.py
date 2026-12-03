# Architecture: my entry = the kit's hermes harness on Gemini 4 Neon + a deliverable guard in solve()
# (source: serve.py in my repo, deliverables()/guard()/solve()). Gate bands show which gate each part can move.
from matplotlib.patches import FancyBboxPatch
from style import *
fig = plt.figure(figsize=(13, 3.0)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 13.1); ax.set_ylim(1.0, 4.0); ax.axis('off')
def box(x, w, head, body, edge, fill):
    ax.add_patch(FancyBboxPatch((x, 1.95), w, 1.95, boxstyle='round,pad=0.02,rounding_size=0.12', fc=fill, ec=edge, lw=2))
    ax.text(x + 0.18, 3.72, head, fontsize=14, color=INK, weight='bold', va='top')
    ax.text(x + 0.18, 3.25, body, fontsize=12, color=INK, va='top', linespacing=1.45)
def arrow(x1, x2, label=''):
    ax.annotate('', (x2, 2.9), (x1, 2.9), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.8))
    if label: ax.text((x1 + x2) / 2, 3.03, label, fontsize=11, color=MUTED, ha='center')
box(0.1, 2.95, 'PLE task container', 'instruction.md\nproject documents\nMCP: docs, sheets,\nemail, CAD', '#999999', LIGHT)
box(3.45, 3.35, 'Kit hermes harness', 'hermes-agent v0.22.2\nmodel: Gemini 4 Neon\nshell + file tools run in\nthe container via a relay', '#999999', LIGHT)
box(7.4, 3.0, 'Deliverable guard', 'path read from the task\nfile missing when hermes\nstops? copy the newest\nsame-name file there', BLUE, '#e8f1f8')
box(10.95, 1.95, 'Crash catch', 'hermes crash:\nguard still runs,\nreturns "done"', BLUE, '#e8f1f8')
arrow(3.05, 3.45); arrow(6.8, 7.4, 'stops'); arrow(10.4, 10.95)
# which gate each part can move
ax.add_patch(FancyBboxPatch((0.1, 1.1), 6.7, 0.6, boxstyle='round,pad=0.02,rounding_size=0.1', fc='white', ec=ORANGE, lw=2))
ax.text(3.45, 1.4, 'gates 2 and 3 (rules kept, quality): the model', ha='center', va='center', fontsize=12.5, color=INK)
ax.add_patch(FancyBboxPatch((7.4, 1.1), 5.5, 0.6, boxstyle='round,pad=0.02,rounding_size=0.1', fc='white', ec=BLUE, lw=2))
ax.text(10.15, 1.4, 'gate 1 (filed): the guard', ha='center', va='center', fontsize=12.5, color=INK)
title(fig, 'The entry: the kit\'s hermes harness on Gemini 4 Neon, plus a guard for gate 1',
      'Grey = the kit sample, byte-identical. Blue = what I added (about 95 lines in serve.py).')
fig.savefig('fig/fig1_architecture.png'); print('ok')
