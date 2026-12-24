"""KT2: proverava da li obrada toka vidi sve što joj treba. Upiti T0 i S1-S5 se dodaju u KT3."""
import socket
import time

SERVISI = {
    "spark-master": 7077,  # izvršava obradu
    "kafka": 9092,         # tok podataka
    "namenode": 9000,      # istorija i sirova kopija toka
    "postgres": 5432,      # rezultati, šema tok
}

while True:
    for ime, port in SERVISI.items():
        try:
            socket.create_connection((ime, port), timeout=5).close()
            print("OK       ", ime)
        except OSError as greska:
            print("NEDOSTUPNO", ime, greska)
    time.sleep(60)