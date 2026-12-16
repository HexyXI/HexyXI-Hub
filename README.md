# HexyXI Hub

**Collect · Connect · Play**

## Project Work 21 - Università Telematica Pegaso

- Autore: HexyXI
- Corso di laurea: L-31 - Informatica per le aziende digitali
- Tema 1: La digitalizzazione dell'impresa
- Traccia 21: Progettare l'analisi dei dati per una startup digitale di servizi on-demand

## 1. Presentazione del progetto

HexyXI Hub è una startup digitale simulata, con sede a
Siracusa, specializzata nell'intermediazione di servizi
on-demand nel settore del collezionismo.

La piattaforma mette in relazione clienti, fornitori
e operatori attraverso quattro categorie di servizi:

- Tornei ed eventi TCG;
- Servizi per collezionisti TCG;
- Manga;
- Figure da collezione.

Il progetto interessa cinque aree geografiche della Sicilia:
Siracusa, Catania, Palermo, Messina e Ragusa.

Il modello di business ipotizzato prevede una commissione
del 12,5% sugli importi delle richieste completate.

## 2. Obiettivi

Il progetto ha l'obiettivo di sviluppare un sistema di
analisi dei dati a supporto delle decisioni aziendali.

Le principali attività realizzate sono:

- Generazione di un dataset sintetico;
- Controllo della qualità e della coerenza dei dati;
- Progettazione di un Data Warehouse con schema a stella;
- Implementazione di un processo ETL;
- Analisi dei dati mediante interrogazioni SQL;
- Realizzazione di una dashboard interattiva.

## 3. Tecnologie utilizzate

| Tecnologia | Versione | Utilizzo |
|---|---|---|
| Python | 3.13.5 | Sviluppo degli script |
| SQLite | Integrato in Python | Data Warehouse |
| SQL | SQLite | Interrogazioni e analisi |
| Streamlit | 1.68.0 | Dashboard interattiva |
| Pandas | 3.1.2 | Elaborazione dei dati |
| Plotly | 7.2.0 | Visualizzazione dei dati |
| Visual Studio Code | - | Ambiente di sviluppo |
| Git | - | Controllo delle versioni |
| GitHub | - | Repository pubblico del progetto |
| Streamlit Community Cloud | - | Pubblicazione online della dashboard |
| diagrams.net (draw.io) | - | Rappresentazione dello schema a stella |
| CSV | - | Formato dei dati sorgente |
| CSS | - | Personalizzazione grafica |

## 4. Dataset sintetico

Il dataset contiene complessivamente 1.500 record,
suddivisi in quattro file CSV.

| Entità | Numero di record |
|---|---:|
| Clienti | 300 |
| Fornitori | 300 |
| Operatori | 300 |
| Richieste | 600 |
| Totale | 1500 |

Il periodo di osservazione delle richieste è compreso
tra il 1 gennaio e il 30 novembre 2026.

Tutti i dati sono sintetici e non rappresentano persone,
aziende o transazioni reali.

La generazione utilizza un seed casuale fisso, pari a 21,
per favorire la riproducibilità del dataset.

La simulazione considera differenze di prezzo, durata
dei servizi, distribuzione temporale delle richieste,
ritardi e annullamenti.

## 5. Architettura del Data Warehouse

Il Data Warehouse è stato progettato mediante uno
schema a stella composto da una tabella dei fatti
e quattro tabelle dimensionali.

### Tabella dei fatti

- fatto_richieste

### Tabelle dimensionali

- dim_cliente
- dim_fornitore
- dim_operatore
- dim_tempo

La dimensione temporale contiene 334 record,
corrispondenti ai giorni del periodo analizzato.

Il database utilizza chiavi primarie, chiavi esterne
e vincoli di integrità per garantire la coerenza
delle informazioni.

### Rappresentazione dello schema a stella

Il diagramma dello schema a stella è disponibile
nella cartella docs, sia in formato modificabile
(draw.io) sia in formato PNG.

![Schema a stella di HexyXI Hub](docs/HexyXI-Hub-Star-Schema.png)

## 6. Struttura del progetto

```text
HexyXI-Hub/
|
|-- .streamlit/
|   |-- config.toml
|
|-- assets/
|   |-- HexyXI-Hub.png
|   |-- HexyXI-Simbolo.png
|
|-- data/
|   |-- clienti.csv
|   |-- fornitori.csv
|   |-- operatori.csv
|   |-- richieste.csv
|
|-- database/
|   |-- hexyxi_hub.db
|
|-- scripts/
|   |-- genera_dati.py
|   |-- verifica_dati.py
|   |-- crea_database.py
|   |-- etl.py
|   |-- verifica_database.py
|   |-- analisi_dati.py
|
|-- sql/
|   |-- schema.sql
|   |-- analisi.sql
|
|-- docs/
|   |-- HexyXI-Hub-Star-Schema.drawio
|   |-- HexyXI-Hub-Star-Schema.png
|
|-- dashboard.py
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```
## 7. Installazione e configurazione

### Prerequisiti

- Python 3.13.5;
- Connessione Internet per l'installazione delle librerie;
- Browser web per la visualizzazione della dashboard.

Visual Studio Code e Git sono strumenti utilizzati durante
lo sviluppo, ma non sono indispensabili per eseguire
il progetto.

### Configurazione dell'ambiente virtuale

Aprire un terminale nella cartella principale del progetto.

Creare un ambiente virtuale Python:

```powershell
py -3.13 -m venv .venv
```

Attivare l'ambiente virtuale su Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Qualora PowerShell impedisca l'attivazione, eseguire:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Ripetere quindi il comando di attivazione.

Installare le dipendenze:

```powershell
python -m pip install -r requirements.txt
```

Verificare la compatibilità delle dipendenze:

```powershell
python -m pip check
```

## 8. Riproduzione del progetto

Il progetto include i file CSV sintetici e il database
SQLite già popolato.

Per riprodurre l'intero processo di generazione,
caricamento e analisi dei dati, eseguire nell'ordine
i seguenti comandi dalla cartella principale.

### 8.1 Generazione del dataset sintetico

```powershell
python scripts/genera_dati.py
```

### 8.2 Validazione del dataset

```powershell
python scripts/verifica_dati.py
```

### 8.3 Creazione del Data Warehouse

```powershell
python scripts/crea_database.py
```

### 8.4 Esecuzione del processo ETL

```powershell
python scripts/etl.py
```

### 8.5 Verifica del database

```powershell
python scripts/verifica_database.py
```

### 8.6 Esecuzione delle analisi SQL

```powershell
python scripts/analisi_dati.py
```

Gli script consentono di riprodurre le principali fasi
del processo di analisi, dalla generazione dei dati
sorgente fino al calcolo degli indicatori aziendali.

## 9. Avvio della dashboard

Per avviare la dashboard interattiva, eseguire:

```powershell
python -m streamlit run dashboard.py
```

La dashboard sarà normalmente disponibile all'indirizzo:

http://localhost:8501

L'applicazione viene eseguita localmente e può essere
consultata attraverso un browser web.

Per arrestare l'applicazione, premere CTRL+C
nel terminale.

### Filtri disponibili

- Periodo temporale;
- Zona geografica;
- Categoria di servizio.

I filtri consentono di aggiornare dinamicamente
gli indicatori e le visualizzazioni.

### Visualizzazioni disponibili

- Andamento mensile delle richieste;
- Andamento mensile degli incassi;
- Distribuzione geografica delle richieste;
- Distribuzione geografica degli incassi;
- Distribuzione delle richieste per categoria;
- Classifica dei cinque fornitori con maggiori incassi.

### Consultazione online

La dashboard è disponibile anche attraverso
Streamlit Community Cloud, senza necessità
di installare Python o le librerie sul proprio computer.

- [Dashboard interattiva HexyXI Hub](https://hexyxi-dashboard.streamlit.app/)
- [Repository GitHub del progetto](https://github.com/HexyXI/HexyXI-Hub)

In caso di inattività prolungata, l'applicazione
online potrebbe richiedere un breve tempo di riavvio.

## 10. Indicatori chiave di prestazione (KPI)

### Richieste totali

Numero complessivo delle richieste registrate,
comprese quelle annullate.

### Incassi complessivi

Somma degli importi associati alle richieste.
Le richieste annullate hanno importo pari a zero.

L'indicatore rappresenta il volume economico
transitato attraverso la piattaforma e non
il ricavo effettivo della startup.

### Clienti attivi

Numero di clienti distinti che hanno effettuato
almeno una richiesta nel contesto analizzato.

### Tempo medio di erogazione

Media delle ore necessarie per l'erogazione
dei servizi completati, comprese le richieste
completate in ritardo.

Le richieste annullate sono escluse dal calcolo.

### Ricavi da commissioni

Importo ottenuto applicando una commissione
del 12,5% agli incassi complessivi.

La restante quota dell'87,5% è destinata
ai fornitori secondo il modello di business simulato.

I ricavi da commissioni non rappresentano
l'utile netto della startup.

### Tasso di ritorno dei clienti

Percentuale di clienti attivi che hanno effettuato
almeno due richieste nel contesto analizzato.

## 11. Risultati della simulazione

Considerando l'intero periodo di osservazione
e tutte le zone e categorie di servizio,
si ottengono i seguenti risultati:

| Indicatore | Risultato |
|---|---:|
| Richieste totali | 600 |
| Incassi complessivi | 47.181,00 EUR |
| Clienti attivi | 261 |
| Tempo medio di erogazione | 83,08 ore |
| Ricavi da commissioni | 5.897,63 EUR |
| Tasso di ritorno dei clienti | 69,35% |

I risultati derivano esclusivamente dal dataset
sintetico e hanno finalità dimostrative.

Non costituiscono previsioni economiche
o valutazioni di un'impresa realmente operativa.

## 12. Limiti del progetto

Il sistema rappresenta un prototipo dimostrativo
di Business Intelligence applicato a una startup
digitale di servizi on-demand.

I principali limiti sono:

- Utilizzo esclusivo di dati sintetici;
- Dimensione contenuta del dataset;
- Commissione uniforme per tutte le categorie;
- Assenza di integrazione con sistemi gestionali reali;
- Assenza di aggiornamenti automatici dei dati;
- Assenza di uno storico delle variazioni
  delle informazioni dimensionali;
- Mancata considerazione dei costi operativi aziendali.

## 13. Possibili sviluppi futuri

Il progetto potrebbe essere ampliato attraverso:

- Integrazione con sorgenti di dati reali;
- Aggiornamenti incrementali del Data Warehouse;
- Gestione dello storico delle dimensioni;
- Automazione dei controlli di qualità;
- Introduzione di ulteriori indicatori aziendali;
- Analisi della redditività dei servizi;
- Analisi predittive della domanda;
- Estensione ad altre aree geografiche.

## 14. Finalità accademiche

Il progetto HexyXI Hub è stato sviluppato nell'ambito
del Project Work del corso di laurea L-31
in Informatica per le aziende digitali
dell'Università Telematica Pegaso.

La startup, i fornitori, i clienti, gli operatori
e le transazioni rappresentano una simulazione
realizzata esclusivamente a fini didattici.