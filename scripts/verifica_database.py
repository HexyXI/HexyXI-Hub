import sqlite3

# Project Work 21 - UniPegaso
# HexyXI Hub - Verifica del Data Warehouse

connessione = sqlite3.connect("database/hexyxi_hub.db")

connessione.execute("PRAGMA foreign_keys = ON")

# Numero di record attesi per ogni tabella
tabelle = {
    "dim_cliente": 300,
    "dim_fornitore": 300,
    "dim_operatore": 300,
    "dim_tempo": 334,
    "fatto_richieste": 600
}

totale_record = 0
errori = 0

print("HexyXI Hub - Verifica del database")
print("--------------------------------")

# Conteggio dei record effettivamente presenti
for tabella, attesi in tabelle.items():

    risultato = connessione.execute(
        f"SELECT COUNT(*) FROM {tabella}"
    ).fetchone()

    numero_record = risultato[0]

    totale_record += numero_record

    if numero_record == attesi:
        print(tabella, ":", numero_record, "- OK")
    else:
        print(tabella, ":", numero_record, "- ERRORE")
        errori += 1

# Controllo delle chiavi esterne
violazioni = connessione.execute(
    "PRAGMA foreign_key_check"
).fetchall()

errori += len(violazioni)

# Controllo dell'integrita del database
integrita = connessione.execute(
    "PRAGMA integrity_check"
).fetchone()[0]

if integrita != "ok":
    errori += 1

# Riepilogo finale
print("--------------------------------")
print("Totale record:", totale_record)
print("Violazioni chiavi esterne:", len(violazioni))
print("Integrita database:", integrita)
print("Errori rilevati:", errori)

if errori == 0:
    print("Tutti i controlli superati correttamente.")
else:
    print("Sono stati rilevati problemi nel database.")

connessione.close()