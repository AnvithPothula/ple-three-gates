#!/bin/sh
# Rebuilds the funnel table and all seven figures from the committed grader outputs in repro/.
# A full regrade needs Docker + the kit: eval/run.py --artifacts <entry> --tasks-dir <tasks>.
# fig/compute.json (model calls per run) was built by fig/compute.py from the raw run logs, which are not committed.
set -e
cd "$(dirname "$0")"
FUNNEL_SRC=repro python3 fig/funnel.py
for f in fig1_architecture fig2_score_cost fig3_failures fig4_ceiling fig5_funnel fig6_repairs fig7_compute; do
  (cd fig/.. && python3 fig/$f.py)
done
