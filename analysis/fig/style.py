# Shared look for every writeup figure: Okabe-Ito colours (colour-blind safe), large text for a ~750 px wide column.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, VERM, SKY = '#0072B2', '#E69F00', '#009E73', '#D55E00', '#56B4E9'
INK, MUTED, GRID, LIGHT = '#222222', '#666666', '#dddddd', '#f2f2f2'
MODEL = {'opus-5.5': ORANGE, 'gemini-3-flash': BLUE, 'gpt-oss-120b': GREEN}
plt.rcParams.update({'font.size': 13, 'axes.titlesize': 15, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
                     'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': MUTED, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False,
                     'figure.dpi': 100, 'savefig.dpi': 180, 'savefig.bbox': 'tight', 'savefig.pad_inches': 0.25})
def title(fig, head, sub=None):
    """Takeaway headline + one muted line of context, left-aligned over the whole figure."""
    fig.text(0.01, 1.07 if sub else 1.01, head, fontsize=17, weight='bold', color=INK, ha='left', va='bottom')
    if sub: fig.text(0.01, 1.01, sub, fontsize=12.5, color=MUTED, ha='left', va='bottom')
