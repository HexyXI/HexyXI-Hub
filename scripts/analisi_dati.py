import sqlite3

# Project Work 21 - UniPegaso
# HexyXI Hub - Analisi dei dati

# Percorsi dei file
percorso_database = "database/hexyxi_hub.db"
percorso_sql = "sql/analisi.sql"

# Connessione al database
connessione = sqlite3.connect(percorso_database)

# Lettura delle interrogazioni SQL
with open(percorso_sql, "r", encoding="utf-8") as file:
    codice_sql = file.read()

# Separazione delle interrogazioni
interrogazioni = codice_sql.split(";")

print("HexyXI Hub - Analisi dei dati")
print("Periodo: 01/01/2026 - 30/11/2026")
print("Commissione: 12,5%")
print("--------------------------------")

# Esecuzione delle interrogazioni
for interrogazione in interrogazioni:

    if interrogazione.strip():

        cursore = connessione.execute(interrogazione)

        # Recupero dei nomi delle colonne
        colonne = [
            colonna[0]
            for colonna in cursore.description
        ]

        # Recupero dei risultati
        risultati = cursore.fetchall()

        # Visualizzazione dei risultati
        for riga in risultati:

            for nome, valore in zip(colonne, riga):
                print(f"{nome}: {valore}")

            print()

        print("--------------------------------")

# Chiusura della connessione
connessione.close()

print("Analisi completata correttamente.")