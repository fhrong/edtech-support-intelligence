# EdTech Support Intelligence System

A portfolio project that simulates a real support operations workflow for an EdTech / LMS environment.

Synthetic ticket data is analyzed to identify recurring incidents, SLA risk, response-time patterns, and operational bottlenecks. The repository combines Python analysis, SQL investigation, and an interactive dashboard.

---

## English

### What this project demonstrates

- Support troubleshooting and root-cause thinking
- SQL-based investigation
- Ticket triage and classification
- Operational metrics and SLA analysis
- Dashboarding for support leadership
- Clean documentation for handoff and knowledge sharing

### Key results from the included dataset

- Total tickets analyzed: **360**
- Resolved tickets: **261**
- Open / pending tickets: **82**
- Average first response time: **4.90 hours**
- Average resolution time: **14.08 hours**
- SLA breach rate: **16.1%**
- Most frequent issue type: **course_progress**

### Repository structure

```text
edtech-support-intelligence/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── knowledge_base.csv
│   └── tickets.csv
├── docs/
│   ├── executive_summary.md
│   ├── data_quality_checks.csv
│   └── figures/
├── sql/
│   └── queries.sql
├── src/
│   ├── analysis.py
│   ├── classifier.py
│   └── __init__.py
├── LICENSE
├── README.md
└── requirements.txt
```

### Included components

- `src/analysis.py` — generates executive summaries, validation checks, and figures automatically
- `src/classifier.py` — keyword-based ticket classifier
- `sql/queries.sql` — investigation queries for support analysis
- `app/streamlit_app.py` — interactive dashboard for filtering and exploring tickets
- `docs/figures/` — charts generated automatically by the analysis script
- `data/tickets.csv` — synthetic support dataset with realistic support scenarios

### How to run locally

```bash
pip install -r requirements.txt
python src/analysis.py
streamlit run app/streamlit_app.py
```

### Suggested GitHub description

> Synthetic EdTech support intelligence project focused on ticket analysis, SQL investigation, and operational insights for a LMS help desk.

### Recommended README highlights for recruiters

- Realistic LMS support scenarios
- Investigation using SQL and Python
- Data quality checks
- SLA and response-time analysis
- Dashboard for operational visibility

---

## Português (BR)

### O que este projeto demonstra

- Raciocínio de troubleshooting e investigação de causa raiz
- Uso de SQL para análise e diagnóstico
- Triagem e classificação de tickets
- Métricas operacionais e análise de SLA
- Criação de dashboard para acompanhamento
- Documentação clara para repasse e base de conhecimento

### Resultados principais do dataset incluído

- Total de tickets analisados: **360**
- Tickets resolvidos: **261**
- Tickets abertos / pendentes: **82**
- Tempo médio de primeira resposta: **4.90 horas**
- Tempo médio de resolução: **14.08 horas**
- Taxa de quebra de SLA: **16.1%**
- Tipo de problema mais frequente: **course_progress**

### Estrutura do repositório

```text
edtech-support-intelligence/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── knowledge_base.csv
│   └── tickets.csv
├── docs/
│   ├── executive_summary.md
│   ├── data_quality_checks.csv
│   └── figures/
├── sql/
│   └── queries.sql
├── src/
│   ├── analysis.py
│   ├── classifier.py
│   └── __init__.py
├── LICENSE
├── README.md
└── requirements.txt
```

### Componentes incluídos

- `src/analysis.py` — gera resumo executivo e validações
- `src/classifier.py` — classificador de tickets por palavras-chave
- `sql/queries.sql` — consultas para investigação do suporte
- `app/streamlit_app.py` — dashboard interativo para filtrar e explorar tickets
- `docs/figures/` — gráficos prontos para exibir no README do GitHub
- `data/tickets.csv` — base sintética com cenários realistas de suporte

### Como rodar localmente

```bash
pip install -r requirements.txt
python src/analysis.py
streamlit run app/streamlit_app.py
```

### Descrição sugerida para o GitHub

> Projeto sintético de inteligência de suporte para EdTech, focado em análise de tickets, investigação com SQL e geração de insights operacionais para uma operação de help desk/LMS.

### Destaques para recrutadores

- Cenários realistas de suporte em LMS
- Investigação com SQL e Python
- Checagens de qualidade de dados
- Análise de SLA e tempo de resposta
- Dashboard para visibilidade operacional

---

## Figures

### Ticket volume by issue type
![](docs/figures/issue_distribution.png)

### SLA breach rate by severity
![](docs/figures/sla_by_severity.png)

### Weekly ticket trend
![](docs/figures/weekly_trend.png)

### Average resolution time by issue type
![](docs/figures/resolution_by_issue.png)
