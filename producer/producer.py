"""KT2: proverava da li su Kafka i teme dostupne. Prikupljanje podataka se dodaje u KT3."""
import os
import time

from confluent_kafka.admin import AdminClient

TEME = {
    "saobracaj.merenja": "Bison Fute, protok i brzina (XML)",
    "saobracaj.dogadjaji": "Bison Fute, nesrece i radovi (XML)",
    "cene.trenutne": "data.economie.gouv.fr, trenutne cene (JSON)",
}

kafka = AdminClient({"bootstrap.servers": os.environ["KAFKA_BOOTSTRAP"]})
while True:
    postojece = kafka.list_topics(timeout=10).topics
    for tema, izvor in TEME.items():
        print(("OK       " if tema in postojece else "NEDOSTAJE"), tema, "<-", izvor)
    time.sleep(360)
