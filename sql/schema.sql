-- Project Work 21 - UniPegaso
-- HexyXI Hub - Schema a stella del Data Warehouse

-- Attivazione del controllo delle chiavi esterne
PRAGMA foreign_keys = ON;

-- Dimensione Cliente
CREATE TABLE IF NOT EXISTS dim_cliente (
    id_cliente INTEGER PRIMARY KEY,
    zona TEXT NOT NULL,
    data_iscrizione TEXT NOT NULL
);

-- Dimensione Fornitore
CREATE TABLE IF NOT EXISTS dim_fornitore (
    id_fornitore INTEGER PRIMARY KEY,
    nome_fornitore TEXT NOT NULL UNIQUE,
    categoria TEXT NOT NULL,
    zona TEXT NOT NULL
);

-- Dimensione Operatore
CREATE TABLE IF NOT EXISTS dim_operatore (
    id_operatore INTEGER PRIMARY KEY,
    zona TEXT NOT NULL,
    tipo_attivita TEXT NOT NULL
);

-- Dimensione Tempo
CREATE TABLE IF NOT EXISTS dim_tempo (
    id_tempo INTEGER PRIMARY KEY,
    data TEXT NOT NULL UNIQUE,
    anno INTEGER NOT NULL,
    mese INTEGER NOT NULL,
    nome_mese TEXT NOT NULL,
    giorno INTEGER NOT NULL,
    giorno_settimana TEXT NOT NULL,
    trimestre INTEGER NOT NULL,
    fine_settimana INTEGER NOT NULL
        CHECK (fine_settimana IN (0, 1))
);

-- Tabella dei fatti Richieste
CREATE TABLE IF NOT EXISTS fatto_richieste (
    id_richiesta INTEGER PRIMARY KEY,
    id_cliente INTEGER NOT NULL,
    id_fornitore INTEGER NOT NULL,
    id_operatore INTEGER NOT NULL,
    id_tempo INTEGER NOT NULL,
    ora_richiesta TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo >= 0),
    tempo_erogazione REAL CHECK (tempo_erogazione > 0),
    stato TEXT NOT NULL CHECK (
        stato IN (
            'Completata',
            'Completata in ritardo',
            'Annullata'
        )
    ),

    FOREIGN KEY (id_cliente)
        REFERENCES dim_cliente(id_cliente),

    FOREIGN KEY (id_fornitore)
        REFERENCES dim_fornitore(id_fornitore),

    FOREIGN KEY (id_operatore)
        REFERENCES dim_operatore(id_operatore),

    FOREIGN KEY (id_tempo)
        REFERENCES dim_tempo(id_tempo),

    CHECK (
        (stato = 'Annullata'
            AND importo = 0
            AND tempo_erogazione IS NULL)
        OR
        (stato IN ('Completata', 'Completata in ritardo')
            AND importo > 0
            AND tempo_erogazione IS NOT NULL)
    )
);