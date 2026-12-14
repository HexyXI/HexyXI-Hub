import sqlite3

# Project Work 21 - UniPegaso
# HexyXI Hub - Creazione del Data Warehouse

# Percorso del database SQLite
percorso_database = "database/hexyxi_hub.db"

# Percorso dello schema SQL
percorso_schema = "sql/schema.sql"

# Connessione al database
connessione = sqlite3.connect(percorso_database)

# Attivazione delle chiavi esterne
connessione.execute("PRAGMA foreign_keys = ON")

# Lettura delle istruzioni SQL
with open(percorso_schema, "r", encoding="utf-8") as file:
    schema_sql = file.read()

# Esecuzione delle istruzioni SQL
connessione.executescript(schema_sql)

# Salvataggio delle modifiche
connessione.commit()

# Verifica delle tabelle create
cursore = connessione.cursor()

cursore.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

tabelle = cursore.fetchall()

# Riepilogo finale
print("HexyXI Hub - Creazione del database")
print("--------------------------------")
print("Database:", percorso_database)
print("Tabelle create:", len(tabelle))

for tabella in tabelle:
    print("-", tabella[0])

# Chiusura della connessione
connessione.close()

print("--------------------------------")
print("Database creato correttamente.")