"""One look for every figure, plus a layout check that refuses to save one with text too small, cut off or overlapping at Kaggle's ~700 px width.
python3 figstyle.py -> self-test."""
import math, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.transforms import Bbox
# dataviz reference palette, slots 1-3: the only three that stay apart in a scatter for colour-blind readers
BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'
INK, MUTED, FAINT, GRID, TRACK, PALE = '#191919', '#5f5f5f', '#bdbdbd', '#e4e4e4', '#efefef', '#dbe9fb'
WIDTH, PAGE_PX, MIN_PX = 8.0, 700, 11
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'DejaVu Sans'], 'font.size': 10, 'axes.titlesize': 11,
                     'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'axes.titlecolor': INK, 'axes.edgecolor': FAINT, 'axes.labelcolor': MUTED, 'text.color': INK,
                     'xtick.color': MUTED, 'ytick.color': MUTED, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': False, 'grid.color': GRID, 'axes.axisbelow': True,
                     'legend.frameon': False, 'lines.linewidth': 2, 'hatch.linewidth': 1, 'figure.dpi': 100, 'savefig.dpi': 240, 'pdf.fonttype': 42})

def figure(height, rows=1, cols=1, width=WIDTH, **kw):
    """constrained layout, so labels get room instead of being cut off"""
    return plt.subplots(rows, cols, figsize=(width, height), layout='constrained', **kw)

def head(fig, title, sub=None, size=13):
    """headline = the finding, sub = how to read it; space is reserved above the axes. Long lines: put the break in yourself"""
    w, h = fig.get_size_inches(); n = title.count('\n') + 1; m = sub.count('\n') + 1 if sub else 0; a = n * size * 1.25 / 72; b = m * 10 * 1.35 / 72; top = .1 + a + b + .12
    fig.text(.012, 1 - .08 / h, title, size=size, weight='bold', va='top', linespacing=1.2)
    if sub: fig.text(.012, 1 - (.08 + a + .03) / h, sub, size=10, color=MUTED, va='top', linespacing=1.3)
    if fig.get_layout_engine(): fig.get_layout_engine().set(rect=(.005, .01, .985, 1 - top / h - .01))
    return 1 - top / h                                                     # top of the free area, for hand-placed axes

def check(fig, page=PAGE_PX, least=MIN_PX, skip=()):
    """-> list of faults: text too small at the page's width, off the canvas, on other text, on points, or across a bar's edge. skip = (start of a text, ...) you looked at and accept"""
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; k = page / W; out, T = [], []
    ticks = {t for a in fig.axes for x in (a.xaxis, a.yaxis) for t in (*x.get_ticklabels(which='both'), x.get_offset_text())}; shown = {t for a in fig.axes if a.axison and a.get_visible() for x, (lo, hi) in ((a.xaxis, sorted(a.get_xlim())), (a.yaxis, sorted(a.get_ylim()))) for q in x.get_major_ticks() + x.get_minor_ticks() if lo - 1e-9 <= q.get_loc() <= hi + 1e-9 for t in (q.label1, q.label2)}
    for t in fig.findobj(plt.Text):
        s = t.get_text().strip()
        if not s or not t.get_visible() or (t in ticks and t not in shown): continue
        b = Bbox.from_extents(*plt.Text.get_window_extent(t, r).extents); name = s.replace('\n', ' ')[:40]; T.append((name, b, t)); px = t.get_size() * fig.dpi / 72 * k
        if px < least - .05: out.append(f'{px:.1f} px at {page} px wide: "{name}"')
        if b.x0 < -1 or b.y0 < -1 or b.x1 > W + 1 or b.y1 > H + 1: out.append(f'off the canvas: "{name}"')
    hit = lambda a, b, p=0: a.x0 + p < b.x1 and b.x0 + p < a.x1 and a.y0 + p < b.y1 and b.y0 + p < a.y1
    for i, (n, b, _) in enumerate(T):
        for m, c, _ in T[i + 1:]: hit(b, c, 1) and out.append(f'text on text: "{n}" / "{m}"')
    for t in fig.findobj(plt.Annotation):                                    # an arrow, bracket or leader line through somebody else's text
        if t.arrow_patch is not None and t.get_visible():
            q = [v for g in t.arrow_patch.get_transform().transform_path(t.arrow_patch.get_path()).to_polygons(closed_only=False) for v in g]; q = [(a[0] + (b[0] - a[0]) * i / 40, a[1] + (b[1] - a[1]) * i / 40) for a, b in zip(q, q[1:]) for i in range(41)]
            for n, b, u in T: u is not t and any(b.x0 < x < b.x1 and b.y0 < y < b.y1 for x, y in q) and out.append(f'line through text: "{n}"')
    for a in fig.axes:
        P = []
        for c in a.collections:
            if isinstance(c, PathCollection) and c.get_visible():
                z = c.get_sizes(); P += [(x, y, math.sqrt(float(z[i % len(z)]) if len(z) else 36) / 2 * fig.dpi / 72) for i, (x, y) in enumerate(c.get_offset_transform().transform(c.get_offsets()))]
        for l in a.lines:
            if l.get_visible() and l.get_marker() not in ('None', None, '', ' '): P += [(x, y, l.get_markersize() / 2 * fig.dpi / 72) for x, y in l.get_transform().transform(l.get_xydata())]
        R = [p.get_window_extent(r) for p in a.patches if type(p) in (Rectangle, FancyBboxPatch) and p.get_visible() and p.get_alpha() is None]
        for n, b, t in T:
            q = sum(b.x0 - s * .6 < x < b.x1 + s * .6 and b.y0 - s * .6 < y < b.y1 + s * .6 for x, y, s in P); q and out.append(f'{q} point(s) under text: "{n}"')
            any(hit(b, c, 2) and not (c.x0 <= b.x0 + 1 and b.x1 <= c.x1 + 1 and c.y0 <= b.y0 + 2 and b.y1 <= c.y1 + 2) for c in R if c.width > 1 and c.height > 1) and out.append(f'text across a bar edge: "{n}"')
    return [o for o in dict.fromkeys(out) if not any(f'"{s}' in o for s in skip)]

def save(fig, path, **kw):
    bad = check(fig, **kw); fig.savefig(path); w, h = fig.get_size_inches(); print(f'{os.path.basename(path)}: {w:.1f} x {h:.1f} in', 'OK' if not bad else 'FAULTS'); [print('   ', b) for b in bad]; plt.close(fig); assert not bad, path

if __name__ == '__main__':
    fig, ax = figure(3); ax.scatter([1, 2, 3], [1, 2, 3], s=40); ax.set_xlabel('x'); head(fig, 'Fine', 'nothing wrong'); assert not check(fig), check(fig)
    ax.text(2, 2, 'on a point'); ax.text(1.2, 1.5, 'tiny', size=5); ax.text(2.5, 1.2, 'one two'); ax.text(2.52, 1.2, 'three four'); fig.text(.9, .5, 'far too long to fit on this canvas'); ax.barh([2.6], [1.5], left=0, height=.2); ax.text(1.4, 2.57, 'edge label'); ax.text(1.9, 2.8, 'crossed'); ax.annotate('', (1.5, 2.83), (3, 2.83), arrowprops=dict(arrowstyle='-')); B = ' | '.join(check(fig)); print(B)
    for w in ('point(s) under text: "on a', 'px at 700', 'text on text: "one', 'off the canvas: "far', 'bar edge: "edge', 'line through text: "cross'): assert w in B, w
    print('self-test OK')
