import csv
from datetime import date, time

# Project Work 21 - UniPegaso
# HexyXI Hub - Verifica della qualita dei dati

# Lettura dei quattro file CSV
with open("data/clienti.csv", "r", encoding="utf-8") as file:
    clienti = list(csv.DictReader(file))

with open("data/fornitori.csv", "r", encoding="utf-8") as file:
    fornitori = list(csv.DictReader(file))

with open("data/operatori.csv", "r", encoding="utf-8") as file:
    operatori = list(csv.DictReader(file))

with open("data/richieste.csv", "r", encoding="utf-8") as file:
    richieste = list(csv.DictReader(file))

# Lista degli errori rilevati
errori = []

# Controllo del numero di record
if len(clienti) != 300:
    errori.append("Numero di clienti non corretto")

if len(fornitori) != 300:
    errori.append("Numero di fornitori non corretto")

if len(operatori) != 300:
    errori.append("Numero di operatori non corretto")

if len(richieste) != 600:
    errori.append("Numero di richieste non corretto")

# Creazione dei dizionari per identificativo
clienti_per_id = {
    cliente["id_cliente"]: cliente
    for cliente in clienti
}

fornitori_per_id = {
    fornitore["id_fornitore"]: fornitore
    for fornitore in fornitori
}

operatori_per_id = {
    operatore["id_operatore"]: operatore
    for operatore in operatori
}

# Controllo degli identificativi duplicati
if len(clienti_per_id) != len(clienti):
    errori.append("Identificativi clienti duplicati")

if len(fornitori_per_id) != len(fornitori):
    errori.append("Identificativi fornitori duplicati")

if len(operatori_per_id) != len(operatori):
    errori.append("Identificativi operatori duplicati")

id_richieste = {
    richiesta["id_richiesta"]
    for richiesta in richieste
}

if len(id_richieste) != len(richieste):
    errori.append("Identificativi richieste duplicati")

# Controllo dei nomi dei fornitori
nomi_fornitori = {
    fornitore["nome_fornitore"]
    for fornitore in fornitori
}

if len(nomi_fornitori) != len(fornitori):
    errori.append("Nomi dei fornitori duplicati")

# Associazione tra categorie e attivita
associazione_attivita = {
    "Tornei ed eventi TCG": "Gestione eventi TCG",
    "Servizi per collezionisti TCG": "Assistenza e supporto al grading TCG",
    "Manga": "Ricerca manga",
    "Figure da collezione": "Ricerca figure da collezione"
}

# Controllo delle singole richieste
for richiesta in richieste:

    id_richiesta = richiesta["id_richiesta"]

    cliente = clienti_per_id.get(richiesta["id_cliente"])
    fornitore = fornitori_per_id.get(richiesta["id_fornitore"])
    operatore = operatori_per_id.get(richiesta["id_operatore"])

    # Controllo dell'esistenza dei collegamenti
    if cliente is None or fornitore is None or operatore is None:
        errori.append(f"Richiesta {id_richiesta}: collegamento non valido")
        continue

    # Controllo della zona geografica
    if not (
        cliente["zona"] == fornitore["zona"] == operatore["zona"]
    ):
        errori.append(f"Richiesta {id_richiesta}: zone incompatibili")

    # Controllo della compatibilita dell'operatore
    categoria = fornitore["categoria"]

    if associazione_attivita.get(categoria) != operatore["tipo_attivita"]:
        errori.append(f"Richiesta {id_richiesta}: attivita incompatibile")

    # Controllo delle date
    data_richiesta = date.fromisoformat(richiesta["data_richiesta"])
    data_iscrizione = date.fromisoformat(cliente["data_iscrizione"])

    if data_richiesta < data_iscrizione:
        errori.append(f"Richiesta {id_richiesta}: precedente all'iscrizione")

    if not date(2026, 1, 1) <= data_richiesta <= date(2026, 11, 30):
        errori.append(f"Richiesta {id_richiesta}: fuori dal periodo")

    # Controllo degli orari
    ora_richiesta = time.fromisoformat(richiesta["ora_richiesta"])

    if not time(9, 0) <= ora_richiesta < time(21, 0):
        errori.append(f"Richiesta {id_richiesta}: orario non valido")

    # Controllo dello stato
    stato = richiesta["stato"]

    if stato not in ["Completata", "Completata in ritardo", "Annullata"]:
        errori.append(f"Richiesta {id_richiesta}: stato non valido")

    # Controllo degli importi e dei tempi
    importo = float(richiesta["importo"])

    if stato == "Annullata":

        if importo != 0:
            errori.append(f"Richiesta {id_richiesta}: importo annullato non valido")

        if richiesta["tempo_erogazione"] != "":
            errori.append(f"Richiesta {id_richiesta}: tempo annullato non valido")

    else:

        if importo <= 0:
            errori.append(f"Richiesta {id_richiesta}: importo non valido")

        if richiesta["tempo_erogazione"] == "":
            errori.append(f"Richiesta {id_richiesta}: tempo mancante")

        elif float(richiesta["tempo_erogazione"]) <= 0:
            errori.append(f"Richiesta {id_richiesta}: tempo non valido")

        # Controllo delle tariffe per categoria
        if categoria == "Tornei ed eventi TCG":
            if not 5 <= importo <= 25:
                errori.append(f"Richiesta {id_richiesta}: prezzo torneo non valido")

        elif categoria == "Servizi per collezionisti TCG":
            if importo not in [60, 100, 140, 180, 220]:
                errori.append(f"Richiesta {id_richiesta}: prezzo grading non valido")

        elif categoria == "Manga":
            if not 5 <= importo <= 25:
                errori.append(f"Richiesta {id_richiesta}: prezzo manga non valido")

        elif categoria == "Figure da collezione":
            if not 20 <= importo <= 2000:
                errori.append(f"Richiesta {id_richiesta}: prezzo figura non valido")

# Risultato finale della verifica
print("HexyXI Hub - Verifica dei dati")
print("--------------------------------")
print("Clienti controllati:", len(clienti))
print("Fornitori controllati:", len(fornitori))
print("Operatori controllati:", len(operatori))
print("Richieste controllate:", len(richieste))
print("Errori rilevati:", len(errori))

if len(errori) == 0:
    print("Tutti i controlli superati correttamente.")
else:
    for errore in errori:
        print(errore)