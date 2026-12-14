import csv
import sqlite3
from datetime import date, time, timedelta

# Project Work 21 - UniPegaso
# HexyXI Hub - Processo ETL

percorso_database = "database/hexyxi_hub.db"

# Periodo della simulazione
data_inizio = date(2026, 1, 1)
data_fine = date(2026, 11, 30)

# ==========================================
# EXTRACT - Estrazione dei dati
# ==========================================

with open("data/clienti.csv", "r", encoding="utf-8") as file:
    clienti = list(csv.DictReader(file))

with open("data/fornitori.csv", "r", encoding="utf-8") as file:
    fornitori = list(csv.DictReader(file))

with open("data/operatori.csv", "r", encoding="utf-8") as file:
    operatori = list(csv.DictReader(file))

with open("data/richieste.csv", "r", encoding="utf-8") as file:
    richieste = list(csv.DictReader(file))

print("EXTRACT - Estrazione completata.")

# ==========================================
# TRANSFORM - Trasformazione dei dati
# ==========================================

# Trasformazione dei clienti
dati_clienti = []

for cliente in clienti:

    dati_clienti.append((
        int(cliente["id_cliente"]),
        cliente["zona"].strip(),
        date.fromisoformat(cliente["data_iscrizione"]).isoformat()
    ))

# Trasformazione dei fornitori
dati_fornitori = []

for fornitore in fornitori:

    dati_fornitori.append((
        int(fornitore["id_fornitore"]),
        fornitore["nome_fornitore"].strip(),
        fornitore["categoria"].strip(),
        fornitore["zona"].strip()
    ))

# Trasformazione degli operatori
dati_operatori = []

for operatore in operatori:

    dati_operatori.append((
        int(operatore["id_operatore"]),
        operatore["zona"].strip(),
        operatore["tipo_attivita"].strip()
    ))

# Generazione della dimensione Tempo
nomi_mesi = [
    "Gennaio", "Febbraio", "Marzo",
    "Aprile", "Maggio", "Giugno",
    "Luglio", "Agosto", "Settembre",
    "Ottobre", "Novembre", "Dicembre"
]

nomi_giorni = [
    "Lunedi", "Martedi", "Mercoledi",
    "Giovedi", "Venerdi", "Sabato", "Domenica"
]

dati_tempo = []

giorno_corrente = data_inizio

while giorno_corrente <= data_fine:

    id_tempo = int(giorno_corrente.strftime("%Y%m%d"))

    trimestre = (giorno_corrente.month - 1) // 3 + 1

    fine_settimana = 1 if giorno_corrente.weekday() >= 5 else 0

    dati_tempo.append((
        id_tempo,
        giorno_corrente.isoformat(),
        giorno_corrente.year,
        giorno_corrente.month,
        nomi_mesi[giorno_corrente.month - 1],
        giorno_corrente.day,
        nomi_giorni[giorno_corrente.weekday()],
        trimestre,
        fine_settimana
    ))

    giorno_corrente += timedelta(days=1)

# Trasformazione delle richieste
dati_richieste = []

for richiesta in richieste:

    data_richiesta = date.fromisoformat(
        richiesta["data_richiesta"]
    )

    id_tempo = int(data_richiesta.strftime("%Y%m%d"))

    importo = float(richiesta["importo"])

    # Gestione dei valori mancanti
    if richiesta["tempo_erogazione"].strip() == "":
        tempo_erogazione = None
    else:
        tempo_erogazione = float(richiesta["tempo_erogazione"])

    dati_richieste.append((
        int(richiesta["id_richiesta"]),
        int(richiesta["id_cliente"]),
        int(richiesta["id_fornitore"]),
        int(richiesta["id_operatore"]),
        id_tempo,
        time.fromisoformat(richiesta["ora_richiesta"]).isoformat(),
        importo,
        tempo_erogazione,
        richiesta["stato"].strip()
    ))

print("TRANSFORM - Trasformazione completata.")

# ==========================================
# LOAD - Caricamento nel database
# ==========================================

connessione = sqlite3.connect(percorso_database)

connessione.execute("PRAGMA foreign_keys = ON")

try:

    # Inizio della transazione
    connessione.execute("BEGIN")

    # Rimozione dei dati precedenti
    # La tabella dei fatti deve essere svuotata per prima
    connessione.execute("DELETE FROM fatto_richieste")
    connessione.execute("DELETE FROM dim_cliente")
    connessione.execute("DELETE FROM dim_fornitore")
    connessione.execute("DELETE FROM dim_operatore")
    connessione.execute("DELETE FROM dim_tempo")

    # Caricamento della dimensione Cliente
    connessione.executemany("""
        INSERT INTO dim_cliente (
            id_cliente,
            zona,
            data_iscrizione
        )
        VALUES (?, ?, ?)
    """, dati_clienti)

    # Caricamento della dimensione Fornitore
    connessione.executemany("""
        INSERT INTO dim_fornitore (
            id_fornitore,
            nome_fornitore,
            categoria,
            zona
        )
        VALUES (?, ?, ?, ?)
    """, dati_fornitori)

    # Caricamento della dimensione Operatore
    connessione.executemany("""
        INSERT INTO dim_operatore (
            id_operatore,
            zona,
            tipo_attivita
        )
        VALUES (?, ?, ?)
    """, dati_operatori)

    # Caricamento della dimensione Tempo
    connessione.executemany("""
        INSERT INTO dim_tempo (
            id_tempo,
            data,
            anno,
            mese,
            nome_mese,
            giorno,
            giorno_settimana,
            trimestre,
            fine_settimana
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, dati_tempo)

    # Caricamento della tabella dei fatti
    connessione.executemany("""
        INSERT INTO fatto_richieste (
            id_richiesta,
            id_cliente,
            id_fornitore,
            id_operatore,
            id_tempo,
            ora_richiesta,
            importo,
            tempo_erogazione,
            stato
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, dati_richieste)

    # Salvataggio delle modifiche
    connessione.commit()

    print("LOAD - Caricamento completato.")

except Exception:

    # Annullamento delle modifiche in caso di errore
    connessione.rollback()
    raise

finally:

    connessione.close()

# Riepilogo finale
print("--------------------------------")
print("HexyXI Hub - Processo ETL")
print("--------------------------------")
print("Clienti caricati:", len(dati_clienti))
print("Fornitori caricati:", len(dati_fornitori))
print("Operatori caricati:", len(dati_operatori))
print("Giorni caricati:", len(dati_tempo))
print("Richieste caricate:", len(dati_richieste))

totale_record = (
    len(dati_clienti)
    + len(dati_fornitori)
    + len(dati_operatori)
    + len(dati_tempo)
    + len(dati_richieste)
)

print("Totale record:", totale_record)
print("--------------------------------")
print("Processo ETL completato correttamente.")