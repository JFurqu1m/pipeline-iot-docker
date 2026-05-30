import pandas as pd
from sqlalchemy import create_engine, text

# Configuração da conexão com o PostgreSQL
USUARIO = "postgres"
SENHA = "postgres"
HOST = "localhost"
PORTA = "5432"
BANCO = "iot_db"

CAMINHO_CSV = "data/temperature_readings.csv"

engine = create_engine(
    f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}"
)

print("Lendo arquivo CSV...")

df = pd.read_csv(CAMINHO_CSV)

# Renomeando colunas para facilitar o uso no PostgreSQL
df = df.rename(columns={
    "room_id/id": "room_id",
    "noted_date": "data_leitura",
    "temp": "temperatura",
    "out/in": "local_leitura"
})

# Convertendo a data
df["data_leitura"] = pd.to_datetime(df["data_leitura"], errors="coerce")

# Removendo linhas com data inválida
df = df.dropna(subset=["data_leitura"])

print("Criando tabela e inserindo dados...")

# Insere os dados no PostgreSQL
df.to_sql(
    "temperature_readings",
    engine,
    if_exists="replace",
    index=False
)

print("Criando views SQL...")

with engine.connect() as conn:
    conn.execute(text("""
        CREATE OR REPLACE VIEW avg_temp_por_dispositivo AS
        SELECT 
            room_id,
            ROUND(AVG(temperatura)::numeric, 2) AS media_temperatura
        FROM temperature_readings
        GROUP BY room_id;
    """))

    conn.execute(text("""
        CREATE OR REPLACE VIEW leituras_por_hora AS
        SELECT 
            EXTRACT(HOUR FROM data_leitura) AS hora,
            COUNT(*) AS quantidade_leituras
        FROM temperature_readings
        GROUP BY hora
        ORDER BY hora;
    """))

    conn.execute(text("""
        CREATE OR REPLACE VIEW temp_max_min_por_dia AS
        SELECT 
            DATE(data_leitura) AS data,
            MAX(temperatura) AS temperatura_maxima,
            MIN(temperatura) AS temperatura_minima
        FROM temperature_readings
        GROUP BY DATE(data_leitura)
        ORDER BY data;
    """))

    conn.commit()

print("Pipeline executado com sucesso!")
print("Tabela criada: temperature_readings")
print("Views criadas:")
print("- avg_temp_por_dispositivo")
print("- leituras_por_hora")
print("- temp_max_min_por_dia")