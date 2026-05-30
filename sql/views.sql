CREATE OR REPLACE VIEW avg_temp_por_dispositivo AS
SELECT
    room_id,
    ROUND(AVG(temperatura)::numeric, 2) AS media_temperatura
FROM temperature_readings
GROUP BY room_id;

CREATE OR REPLACE VIEW leituras_por_hora AS
SELECT
    EXTRACT(HOUR FROM data_leitura) AS hora,
    COUNT(*) AS quantidade_leituras
FROM temperature_readings
GROUP BY hora
ORDER BY hora;

CREATE OR REPLACE VIEW temp_max_min_por_dia AS
SELECT
    DATE(data_leitura) AS data,
    MAX(temperatura) AS temperatura_maxima,
    MIN(temperatura) AS temperatura_minima
FROM temperature_readings
GROUP BY DATE(data_leitura)
ORDER BY data;