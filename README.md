# 🍕 ETL Pizzas

Pipeline ETL completa que extrai dados de uma API de pizzas, transforma o JSON bruto em dados limpos e padronizados, e carrega numa base de dados SQLite.

🔗 **Repositório:** [github.com/GuiAstolfi/etl-pizzas](https://github.com/GuiAstolfi/etl-pizzas)

---

## 📋 Sobre o Projeto

Os dados chegavam da API em formato JSON com preços aninhados dentro de listas e dicionários, com nomes de campos inconsistentes e impossíveis de analisar diretamente. O objetivo foi transformar esse JSON bagunçado numa tabela limpa e carregá-la numa base de dados para consultas SQL.

---

## ⚙️ Etapas da Pipeline

### 🔵 Extract
- Consumo da API `pizza-and-desserts` via `requests`
- Dados armazenados em JSON bruto

### 🟡 Transform
- Desaninhamento dos preços por tipo de massa com dictionary comprehension
- Tratamento de campos inconsistentes com `fillna()`
- Padronização e renomeação das colunas
- Organização dos dados em DataFrame com `Pandas`

### 🟢 Load
- Carregamento da tabela final numa base de dados SQLite com `SQLAlchemy`
- Validação dos dados com consultas SQL no DBeaver

---

## 🗂️ Estrutura do Projeto

```
etl-pizzas/
├── analise.ipynb       # Notebook com a pipeline ETL
├── .env.example        # Exemplo de variáveis de ambiente
├── requirements.txt    # Dependências do projeto
├── .gitignore
└── README.md
```

---

## 🚀 Como Usar

**1. Clone o repositório:**
```bash
git clone https://github.com/GuiAstolfi/etl-pizzas.git
cd etl-pizzas
```

**2. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**3. Configure as variáveis de ambiente:**
```bash
# Cria o ficheiro .env com base no exemplo
cp .env.example .env
# Adiciona a tua chave da RapidAPI no .env
```

**4. Corre o notebook:**
```bash
jupyter notebook analise.ipynb
```

---

## 🛠️ Stack

- Python
- Pandas
- Requests
- SQLAlchemy
- SQLite
- DBeaver