# Cene goriva i saobraćaj u Francuskoj: arhitektura

Luka Kešelj, E2 53/2026. Projekat iz predmeta Arhitektura sistema velikih skupova podataka.

## Pokretanje

Potreban je Docker Desktop sa oko 6 GB memorije. Prvi put, ako fajl `.env` ne postoji, napraviti ga od primera i upisati svoju lozinku:

```powershell
Copy-Item .env.example .env
```

Zatim iz ovog foldera:

```powershell
docker compose up -d --build
```

Stanje svih servisa:

```powershell
docker compose ps -a
```

`hdfs-init` i `kafka-init` treba da budu ugašeni sa `Exited (0)`: oni samo naprave zone i teme, pa se završe.

## Adrese

| Servis | Adresa | Šta se vidi |
|---|---|---|
| HDFS | http://localhost:9870/explorer.html#/jezero | tri zone jezera podataka |
| Spark | http://localhost:8000 | radni čvor i pokrenuti poslovi |
| Kafka UI | http://localhost:8092 | tri teme za tok podataka |
| Airflow | http://localhost:8080 | poslovi; `provera_arhitekture` proverava veze |
| Metabase | http://localhost:3000 | grafici |
| PostgreSQL | localhost:5433, baza `gorivo` | šeme `paketna` i `tok` |

Podaci za prijavu na PostgreSQL su u fajlu `.env`.

## Gašenje

```powershell
docker compose stop
```

Podaci ostaju sačuvani. Ponovno pokretanje je `docker compose up -d`.

## Izvori podataka

- Istorija cena: prix-carburants.gouv.fr
- Saobraćaj: Bison Futé
- Trenutne cene: data.economie.gouv.fr

Svi izvori su pod licencom Licence Ouverte.
