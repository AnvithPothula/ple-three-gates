#!/bin/sh
# Rebuilds the funnel table and all three figures from the committed grader outputs in repro/.
# A full regrade needs Docker + the kit: eval/run.py --artifacts <entry> --tasks-dir <tasks>.
set -e
cd "$(dirname "$0")"
FUNNEL_SRC=repro python3 fig/funnel.py
python3 fig/fig1_architecture.py
python3 fig/fig2_score_cost.py
python3 fig/fig3_failures.py
