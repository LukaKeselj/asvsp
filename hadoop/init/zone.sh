#!/bin/bash
# Tri zone jezera podataka (medaljonska arhitektura)
set -e
hdfs dfsadmin -safemode wait
hdfs dfs -mkdir -p \
  /jezero/raw/cene_istorija \
  /jezero/raw/saobracaj_merenja \
  /jezero/raw/saobracaj_dogadjaji \
  /jezero/raw/cene_trenutne \
  /jezero/transform \
  /jezero/curated \
  /jezero/checkpoints
hdfs dfs -ls -R /jezero
