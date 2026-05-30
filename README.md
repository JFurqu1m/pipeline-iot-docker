# Pipeline de Dados com IoT e Docker

## Descrição do Projeto

Este projeto foi desenvolvido para a disciplina **Disruptive Architectures: IoT, Big Data e IA**.

O objetivo é construir um pipeline de dados capaz de processar leituras de temperatura provenientes de dispositivos IoT, armazenar essas informações em um banco PostgreSQL executado em Docker e disponibilizar visualizações interativas através do Streamlit.

O conjunto de dados utilizado foi o dataset **Temperature Readings: IoT Devices**, disponibilizado no Kaggle.

---

## Tecnologias Utilizadas

* Python 3
* Docker
* PostgreSQL
* Pandas
* SQLAlchemy
* Psycopg2
* Streamlit
* Plotly
* Git
* GitHub

---

## Estrutura do Projeto

```text
pipeline-iot-docker
│
├── data
│   └── temperature_readings.csv
│
├── docs
│
├── sql
│   └── views.sql
│
├── src
│   ├── pipeline.py
│   └── dashboard.py
│
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## Objetivo do Pipeline

O pipeline realiza as seguintes etapas:

1. Leitura do arquivo CSV contendo dados de sensores IoT.
2. Tratamento e padronização dos dados.
3. Conexão com o PostgreSQL executando em Docker.
4. Inserção dos dados na tabela temperature_readings.
5. Criação de views analíticas.
6. Visualização dos dados através de dashboard interativo.

---

## Configuração do Ambiente

### Instalar Dependências Python

```bash
pip install pandas psycopg2-binary sqlalchemy streamlit plotly
```

### Iniciar PostgreSQL com Docker

```bash
docker compose up -d
```

Verificar container:

```bash
docker ps
```

---

## Executando o Pipeline

```bash
python src/pipeline.py
```

O script:

* Lê o arquivo CSV
* Cria a tabela temperature_readings
* Insere os registros
* Cria as views SQL

---

## Views SQL Implementadas

### 1. avg_temp_por_dispositivo

Calcula a temperatura média registrada por ambiente/dispositivo.

Objetivo:

Identificar quais ambientes apresentam temperaturas médias mais elevadas.

---

### 2. leituras_por_hora

Agrupa as leituras por hora do dia.

Objetivo:

Analisar os períodos de maior atividade dos sensores.

---

### 3. temp_max_min_por_dia

Calcula temperaturas máximas e mínimas por dia.

Objetivo:

Identificar variações térmicas ao longo do tempo.

---

## Dashboard Streamlit

Executar:

```bash
streamlit run src/dashboard.py
```

O dashboard apresenta:

* Média de temperatura por ambiente
* Quantidade de leituras por hora
* Temperaturas máximas e mínimas por dia

---

## Comandos Git Utilizados

Inicializar repositório:

```bash
git init
```

Adicionar arquivos:

```bash
git add .
```

Criar commit:

```bash
git commit -m "Projeto inicial Pipeline IoT"
```

Enviar para GitHub:

```bash
git push -u origin main
```

---

## Dataset

Temperature Readings: IoT Devices

Fonte: Kaggle

https://www.kaggle.com/datasets/atulanandjha/temperature-readings-iot-devices

---

## Principais Insights

Durante a análise foi possível identificar:

* Diferenças de temperatura entre ambientes monitorados.
* Horários com maior volume de leituras dos sensores.
* Variações de temperatura máxima e mínima ao longo dos dias.

Essas informações podem ser utilizadas em ambientes industriais, residenciais e comerciais para monitoramento climático, automação predial e otimização do consumo energético.

---

## Autor

Projeto desenvolvido para fins acadêmicos na disciplina:

Disruptive Architectures: IoT, Big Data e IA.
