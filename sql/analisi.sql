-- Project Work 21 - UniPegaso
-- HexyXI Hub - Analisi dei dati

-- 1. Richieste totali
SELECT COUNT(*) AS richieste_totali
FROM fatto_richieste;

-- 2. Incassi complessivi
SELECT ROUND(SUM(importo), 2) AS incassi_totali
FROM fatto_richieste;

-- 3. Ricavi da commissioni HexyXI Hub
SELECT ROUND(SUM(importo) * 0.125, 2) AS ricavi_startup
FROM fatto_richieste;

-- 4. Quota destinata ai fornitori
SELECT ROUND(
    SUM(importo) - ROUND(SUM(importo) * 0.125, 2),
    2
) AS quota_fornitori
FROM fatto_richieste;

-- 5. Tempo medio di erogazione in ore
SELECT ROUND(AVG(tempo_erogazione), 2) AS tempo_medio
FROM fatto_richieste
WHERE stato <> 'Annullata';

-- 6. Clienti attivi
SELECT COUNT(DISTINCT id_cliente) AS clienti_attivi
FROM fatto_richieste;

-- 7. Clienti ricorrenti
SELECT COUNT(*) AS clienti_ricorrenti
FROM (
    SELECT id_cliente
    FROM fatto_richieste
    GROUP BY id_cliente
    HAVING COUNT(*) >= 2
);

-- 8. Tasso di ritorno dei clienti
SELECT ROUND(
    100.0 * (
        SELECT COUNT(*)
        FROM (
            SELECT id_cliente
            FROM fatto_richieste
            GROUP BY id_cliente
            HAVING COUNT(*) >= 2
        )
    ) / NULLIF(COUNT(DISTINCT id_cliente), 0),
    2
) AS tasso_ritorno
FROM fatto_richieste;

-- 9. Distribuzione delle richieste per stato
SELECT
    stato,
    COUNT(*) AS numero_richieste
FROM fatto_richieste
GROUP BY stato;

-- 10. Tasso di annullamento
SELECT ROUND(
    100.0 * SUM(
        CASE WHEN stato = 'Annullata' THEN 1 ELSE 0 END
    ) / COUNT(*),
    2
) AS tasso_annullamento
FROM fatto_richieste;

-- 11. Tasso di completamento
SELECT ROUND(
    100.0 * SUM(
        CASE WHEN stato <> 'Annullata' THEN 1 ELSE 0 END
    ) / COUNT(*),
    2
) AS tasso_completamento
FROM fatto_richieste;

-- 12. Tasso di ritardo sulle richieste concluse
SELECT ROUND(
    100.0 * SUM(
        CASE WHEN stato = 'Completata in ritardo' THEN 1 ELSE 0 END
    ) / COUNT(*),
    2
) AS tasso_ritardo
FROM fatto_richieste
WHERE stato <> 'Annullata';

-- ==========================================
-- ANALISI MULTIDIMENSIONALI
-- ==========================================

-- 13. Andamento mensile delle richieste e degli incassi
SELECT
    t.anno,
    t.mese,
    t.nome_mese,
    COUNT(*) AS numero_richieste,
    ROUND(SUM(r.importo), 2) AS incassi
FROM fatto_richieste AS r
JOIN dim_tempo AS t
    ON r.id_tempo = t.id_tempo
GROUP BY t.anno, t.mese, t.nome_mese
ORDER BY t.anno, t.mese;

-- 14. Primi cinque fornitori per incassi
SELECT
    f.nome_fornitore,
    f.categoria,
    f.zona,
    ROUND(SUM(r.importo), 2) AS incassi
FROM fatto_richieste AS r
JOIN dim_fornitore AS f
    ON r.id_fornitore = f.id_fornitore
GROUP BY f.id_fornitore, f.nome_fornitore,
         f.categoria, f.zona
ORDER BY incassi DESC, f.id_fornitore
LIMIT 5;

-- 15. Richieste e incassi per zona geografica
SELECT
    c.zona,
    COUNT(*) AS numero_richieste,
    ROUND(SUM(r.importo), 2) AS incassi
FROM fatto_richieste AS r
JOIN dim_cliente AS c
    ON r.id_cliente = c.id_cliente
GROUP BY c.zona
ORDER BY numero_richieste DESC;

-- 16. Richieste e incassi per categoria
SELECT
    f.categoria,
    COUNT(*) AS numero_richieste,
    ROUND(SUM(r.importo), 2) AS incassi
FROM fatto_richieste AS r
JOIN dim_fornitore AS f
    ON r.id_fornitore = f.id_fornitore
GROUP BY f.categoria
ORDER BY numero_richieste DESC;

-- 17. Tempo medio di erogazione per categoria
SELECT
    f.categoria,
    ROUND(AVG(r.tempo_erogazione), 2) AS tempo_medio_ore
FROM fatto_richieste AS r
JOIN dim_fornitore AS f
    ON r.id_fornitore = f.id_fornitore
WHERE r.stato <> 'Annullata'
GROUP BY f.categoria
ORDER BY tempo_medio_ore DESC;