"""Proverava da li Airflow vidi sve delove arhitekture. Ne učitava i ne obrađuje podatke."""
import socket

from airflow.sdk import dag, task

SERVISI = {
    "hdfs": ("namenode", 9000),
    "spark": ("spark-master", 7077),
    "kafka": ("kafka", 9092),
    "postgres": ("postgres", 5432),
    "metabase": ("metabase", 3000),
}


@dag(schedule=None, catchup=False, tags=["KT2"])
def provera_arhitekture():
    for ime, adresa in SERVISI.items():

        @task(task_id=ime)
        def proveri(adresa=adresa):
            socket.create_connection(adresa, timeout=5).close()
            print("Dostupno:", adresa)

        proveri()


provera_arhitekture()
