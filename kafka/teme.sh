#!/bin/sh
# Po jedna tema za svaki tok podataka
set -e
for t in saobracaj.merenja saobracaj.dogadjaji cene.trenutne; do
  /opt/kafka/bin/kafka-topics.sh --bootstrap-server kafka:9092 --create --if-not-exists \
    --topic "$t" --partitions 2 --replication-factor 1 --config retention.ms=604800000
done
/opt/kafka/bin/kafka-topics.sh --bootstrap-server kafka:9092 --list
