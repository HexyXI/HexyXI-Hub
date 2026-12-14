import random
import csv
from datetime import date, datetime, timedelta

# Project Work 21 - UniPegaso
# HexyXI Hub - Generazione dei dati sintetici

# Seme casuale per la riproducibilita dei dati
random.seed(21)

# Configurazione della startup
nome_startup = "HexyXI Hub"
sede = "Siracusa"

# Quantita di dati da generare
numero_clienti = 300
numero_fornitori = 300
numero_operatori = 300
numero_richieste = 600

# Periodo della simulazione
data_inizio = "2026-01-01"
data_fine = "2026-11-30"

inizio = date.fromisoformat(data_inizio)
fine = date.fromisoformat(data_fine)
giorni = (fine - inizio).days

# Zone geografiche
zone = [
    "Siracusa",
    "Catania",
    "Palermo",
    "Messina",
    "Ragusa"
]

# Categorie dei servizi
categorie = [
    "Tornei ed eventi TCG",
    "Servizi per collezionisti TCG",
    "Manga",
    "Figure da collezione"
]

# Tipologie di attivita degli operatori
tipi_attivita = [
    "Gestione eventi TCG",
    "Assistenza e supporto al grading TCG",
    "Ricerca manga",
    "Ricerca figure da collezione"
]

# Associazione tra categorie e attivita
associazione_attivita = {
    "Tornei ed eventi TCG": "Gestione eventi TCG",
    "Servizi per collezionisti TCG": "Assistenza e supporto al grading TCG",
    "Manga": "Ricerca manga",
    "Figure da collezione": "Ricerca figure da collezione"
}

# Stati delle richieste
stati = [
    "Completata",
    "Completata in ritardo",
    "Annullata"
]

probabilita_stati = [80, 15, 5]

# Orari operativi e distribuzione delle richieste
ore_richieste = list(range(9, 21))

probabilita_orari = [
    3, 4, 5, 6, 5, 4,
    6, 10, 14, 17, 16, 10
]

# Fasce di prezzo delle figure da collezione
fasce_figure = [
    (20, 50),
    (51, 150),
    (151, 500),
    (501, 2000)
]

probabilita_figure = [60, 25, 12, 3]

# Parole per generare i nomi dei fornitori
prefissi = [
    "Dragon", "Phoenix", "Mystic", "Crystal",
    "Shadow", "Cosmic", "Legend", "Pixel",
    "Infinity", "Magic", "Galaxy", "Titan",
    "Moon", "Star", "Nexus", "Crimson",
    "Emerald", "Golden", "Silver", "Royal",
    "Phantom", "Eternal", "Omega", "Astral",
    "Obsidian"
]

suffissi = [
    "Cards", "Manga", "Collectibles", "TCG",
    "Store", "Comics", "Hub", "World",
    "Zone", "Shop", "Vault", "Arena",
    "Kingdom", "Realm", "Empire", "Corner",
    "Universe", "Club", "Station", "Palace"
]

# Creazione dei nomi sintetici dei fornitori
nomi_possibili = []

for prefisso in prefissi:
    for suffisso in suffissi:
        nomi_possibili.append(prefisso + " " + suffisso)

nomi_fornitori = random.sample(
    nomi_possibili,
    numero_fornitori
)

# Generazione del file dei clienti
with open("data/clienti.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "id_cliente",
        "zona",
        "data_iscrizione"
    ])

    for id_cliente in range(1, numero_clienti + 1):

        zona_cliente = random.choice(zone)

        data_iscrizione = inizio + timedelta(
            days=random.randint(0, giorni)
        )

        writer.writerow([
            id_cliente,
            zona_cliente,
            data_iscrizione
        ])

print("File clienti.csv generato correttamente.")

# Generazione del file dei fornitori
with open("data/fornitori.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "id_fornitore",
        "nome_fornitore",
        "categoria",
        "zona"
    ])

    for id_fornitore in range(1, numero_fornitori + 1):

        nome_fornitore = nomi_fornitori[id_fornitore - 1]
        categoria_fornitore = random.choice(categorie)
        zona_fornitore = random.choice(zone)

        writer.writerow([
            id_fornitore,
            nome_fornitore,
            categoria_fornitore,
            zona_fornitore
        ])

print("File fornitori.csv generato correttamente.")

# Generazione del file degli operatori
with open("data/operatori.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "id_operatore",
        "zona",
        "tipo_attivita"
    ])

    for id_operatore in range(1, numero_operatori + 1):

        zona_operatore = random.choice(zone)
        tipo_attivita = random.choice(tipi_attivita)

        writer.writerow([
            id_operatore,
            zona_operatore,
            tipo_attivita
        ])

print("File operatori.csv generato correttamente.")

# Lettura dei clienti
with open("data/clienti.csv", "r", encoding="utf-8") as file:
    clienti = list(csv.DictReader(file))

# Lettura dei fornitori
with open("data/fornitori.csv", "r", encoding="utf-8") as file:
    fornitori = list(csv.DictReader(file))

# Lettura degli operatori
with open("data/operatori.csv", "r", encoding="utf-8") as file:
    operatori = list(csv.DictReader(file))

# Generazione del file delle richieste
with open("data/richieste.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "id_richiesta",
        "id_cliente",
        "id_fornitore",
        "id_operatore",
        "data_richiesta",
        "ora_richiesta",
        "importo",
        "tempo_erogazione",
        "stato"
    ])

    for id_richiesta in range(1, numero_richieste + 1):

        # Selezione del cliente
        cliente = random.choice(clienti)
        zona_richiesta = cliente["zona"]

        # Selezione dei fornitori compatibili
        fornitori_disponibili = []

        for fornitore in fornitori:

            if fornitore["zona"] == zona_richiesta:

                attivita = associazione_attivita[
                    fornitore["categoria"]
                ]

                if any(
                    operatore["zona"] == zona_richiesta
                    and operatore["tipo_attivita"] == attivita
                    for operatore in operatori
                ):
                    fornitori_disponibili.append(fornitore)

        fornitore = random.choice(fornitori_disponibili)
        categoria = fornitore["categoria"]

        # Selezione degli operatori compatibili
        operatori_disponibili = []

        for operatore in operatori:

            if (
                operatore["zona"] == zona_richiesta
                and operatore["tipo_attivita"] == associazione_attivita[categoria]
            ):
                operatori_disponibili.append(operatore)

        operatore = random.choice(operatori_disponibili)

        # Generazione della data della richiesta
        iscrizione = date.fromisoformat(
            cliente["data_iscrizione"]
        )

        giorni_disponibili = (fine - iscrizione).days

        while True:

            data_richiesta = iscrizione + timedelta(
                days=random.randint(0, giorni_disponibili)
            )

            # Maggiore probabilita nel fine settimana
            if data_richiesta.weekday() >= 4 or random.random() < 0.6:
                break

        # Generazione dell'orario
        ora = random.choices(
            ore_richieste,
            weights=probabilita_orari
        )[0]

        minuto = random.randint(0, 59)

        momento_richiesta = datetime(
            data_richiesta.year,
            data_richiesta.month,
            data_richiesta.day,
            ora,
            minuto
        )

        # Generazione dello stato della richiesta
        stato = random.choices(
            stati,
            weights=probabilita_stati
        )[0]

        # Calcolo dei prezzi e dei tempi per categoria

        # Tornei ed eventi TCG
        if categoria == "Tornei ed eventi TCG":

            importo = random.randint(5, 25)
            durata_torneo = random.randint(3, 15)

            if durata_torneo > 5:
                attesa = random.randint(1, 7)
            else:
                attesa = random.randint(0, 3)

            giorno_torneo = data_richiesta + timedelta(
                days=attesa
            )

            inizio_torneo = datetime(
                giorno_torneo.year,
                giorno_torneo.month,
                giorno_torneo.day,
                18 if durata_torneo <= 5 else 9
            )

            if inizio_torneo < momento_richiesta:
                inizio_torneo += timedelta(days=1)

            # I tornei lunghi si svolgono nel fine settimana
            if durata_torneo > 5:

                while inizio_torneo.weekday() not in [4, 5, 6]:
                    inizio_torneo += timedelta(days=1)

            # Eventuale rinvio del torneo
            if stato == "Completata in ritardo":

                inizio_torneo += timedelta(
                    days=random.randint(1, 2)
                )

                if durata_torneo > 5:

                    while inizio_torneo.weekday() not in [4, 5, 6]:
                        inizio_torneo += timedelta(days=1)

            fine_torneo = inizio_torneo + timedelta(
                hours=durata_torneo
            )

            tempo_erogazione = (
                fine_torneo - momento_richiesta
            ).total_seconds() / 3600

        # Servizi per collezionisti TCG
        elif categoria == "Servizi per collezionisti TCG":

            numero_carte = random.randint(1, 5)

            importo = 50 + (numero_carte - 1) * 40 + 10

            # Tempo per assistenza e decisione del cliente
            fine_assistenza = momento_richiesta + timedelta(
                hours=random.randint(12, 48)
            )

            # Spedizioni previste alle ore 16
            spedizione = fine_assistenza.replace(
                hour=16,
                minute=0,
                second=0
            )

            # Spedizioni effettuate il mercoledi e il venerdi
            while (
                spedizione.weekday() not in [2, 4]
                or spedizione < fine_assistenza
            ):
                spedizione += timedelta(days=1)

            # Eventuale rinvio alla spedizione successiva
            if stato == "Completata in ritardo":

                spedizione += timedelta(days=1)

                while spedizione.weekday() not in [2, 4]:
                    spedizione += timedelta(days=1)

            tempo_erogazione = (
                spedizione - momento_richiesta
            ).total_seconds() / 3600

        # Manga
        elif categoria == "Manga":

            importo = random.randint(5, 25)
            tempo_erogazione = random.randint(48, 72)

            if stato == "Completata in ritardo":
                tempo_erogazione += random.randint(12, 48)

        # Figure da collezione
        else:

            fascia = random.choices(
                fasce_figure,
                weights=probabilita_figure
            )[0]

            importo = random.randint(
                fascia[0],
                fascia[1]
            )

            tempo_erogazione = random.randint(24, 96)

            if stato == "Completata in ritardo":
                tempo_erogazione += random.randint(12, 48)

        # Gestione degli annullamenti
        if stato == "Annullata":

            importo = 0
            tempo_erogazione = ""

        else:

            tempo_erogazione = round(
                tempo_erogazione,
                2
            )

        # Scrittura della richiesta nel CSV
        writer.writerow([
            id_richiesta,
            cliente["id_cliente"],
            fornitore["id_fornitore"],
            operatore["id_operatore"],
            data_richiesta,
            momento_richiesta.strftime("%H:%M:%S"),
            f"{importo:.2f}",
            tempo_erogazione,
            stato
        ])

print("File richieste.csv generato correttamente.")

# Riepilogo finale
print("--------------------------------")
print(nome_startup, "-", sede)
print("Generazione dei dati completata.")
print("Clienti:", numero_clienti)
print("Fornitori:", numero_fornitori)
print("Operatori:", numero_operatori)
print("Richieste:", numero_richieste)
print(
    "Totale record:",
    numero_clienti
    + numero_fornitori
    + numero_operatori
    + numero_richieste
)