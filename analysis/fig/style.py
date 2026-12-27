# Shared look and layout check: figstyle.py. The names below are how the figures print the kit's task ids and my configurations.
from figstyle import *
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']                            # ships with matplotlib, so the figures rebuild the same on any machine
TASK = {'data-hall-device-takeoff': 'Data hall device takeoff', 'wind-diaphragm-shear': 'Wind diaphragm shear', 'seismic-diaphragm-shear': 'Seismic diaphragm shear',
        'roof-deck-design': 'Roof deck design', 'mv-conveyance-study': 'MV conveyance study', 'division-26-specifications': 'Division 26 specifications',
        'heat-rejection-life-cycle-cost': 'Heat rejection life-cycle cost', 'cooling-water-flush-plan': 'Cooling water flush plan'}
def names(ax, labels): ax.set_yticks(range(len(labels)), labels, color=INK); ax.tick_params(axis='y', length=0)
