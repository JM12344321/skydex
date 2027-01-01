#!/bin/bash
# needs numpy, scipy, requests; 9 cores, about 4 minutes
export OPENBLAS_NUM_THREADS=1; rm -f d/mw.npy d/sig.npy
python3 fit.py > fit.txt; python3 sep.py > sep.txt; for x in two mass plant; do python3 $x.py > $x.txt; done
for x in early late; do python3 scan.py $x > scan_$x.txt; done; for x in rest shuffle; do python3 last.py $x > last_$x.txt; done; python3 plot.py
