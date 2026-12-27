# The entry as a flow: the kit's hermes harness on Gemini 4 Neon, then the deliverable guard in solve().
# Source: serve.py in my repo: deliverables(), guard(), relocate(), solve(). hermes stopping and hermes crashing both lead to the guard.
from matplotlib.patches import FancyBboxPatch
from style import *
fig = plt.figure(figsize=(WIDTH, 4.0)); top = head(fig, 'My one addition: a guard that puts the file where the grader looks', 'Grey: the kit\'s hermes sample, byte-identical. Blue: what I added, about 95 lines in serve.py.')
ax = fig.add_axes([0, 0, 1, top]); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis('off')
def box(x, y, w, h, title, body, mine):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=1.4', fc=PALE if mine else TRACK, ec=BLUE if mine else '#8a8a8a', lw=1.6))
    ax.text(x + 1.8, y + h - 2.6, title, size=11, weight='bold', va='top'); ax.text(x + 1.8, y + h - 8.2, body, size=10, va='top', linespacing=1.4)
def arrow(a, b, label=None, at=None, ha='center'):
    ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.6, shrinkA=0, shrinkB=1)); label and ax.text(*at, label, size=10, color=MUTED, ha=ha, va='center')
box(1.5, 31, 23, 26, 'PLE task', 'instruction.md\nproject documents\nMCP tools for docs,\nsheets, email, CAD', False)
box(30, 31, 30, 26, 'hermes + Gemini 4 Neon', 'reads, computes, writes the\ndeliverable with shell and\nfile tools running in the\ntask container', False)
box(72, 31, 26.5, 26, 'Guard: is it there?', 'reads the file path out of\nthe task text and looks for\na non-empty file there', True)
arrow((24.5, 44), (30, 44)); arrow((60, 44), (72, 44), 'stops\nor crashes', (66, 50))
box(72, 5, 26.5, 15.5, 'Graded', 'by the benchmark\'s own\nverifiers', False)
box(30, 5, 30, 15.5, 'Copy into place', 'newest matching file written\nduring this run, if any', True)
arrow((85.2, 31), (85.2, 20.5), 'yes', (86.5, 25.8), 'left'); arrow((76, 31), (60, 17), 'no', (66, 25.8), 'right'); arrow((60, 9), (72, 9))
ax.text(1.5, 18.6, 'What each part can move', size=10, weight='bold', va='top'); ax.text(1.5, 13.6, 'Gate 1, filed: the guard\nGates 2 and 3, rules\nand quality: the model', size=10, color=MUTED, va='top', linespacing=1.35)
save(fig, 'fig/fig1_architecture.png')
