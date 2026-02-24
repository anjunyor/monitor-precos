# 🕷️ Monitor de Preços — Mercado Livre

> Ferramenta de web scraping para monitoramento automatizado de preços no Mercado Livre. Coleta, armazena e analisa variações de preço ao longo do tempo.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-4.12-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## 📌 O que faz

- Busca produtos no Mercado Livre por qualquer termo de pesquisa
- Coleta: título, preço, vendedor, avaliação e link do produto
- Salva os dados em **CSV com timestamp** para histórico
- Gera relatório com **estatísticas**, **top ofertas** e **variações de preço** entre coletas
- Suporta múltiplas páginas de resultado por busca

---

## 🧱 Estrutura do Projeto

```
monitor-precos/
├── main.py              # Ponto de entrada (CLI)
├── requirements.txt     # Dependências
├── .gitignore
├── src/
│   ├── scraper.py       # Coleta de dados (requests + BeautifulSoup)
│   ├── storage.py       # Leitura e escrita em CSV
│   └── analysis.py      # Estatísticas e detecção de variação
└── data/                # CSVs gerados (ignorado pelo git)
```

---

## ⚙️ Instalação

**Pré-requisitos:** Python 3.11+

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/monitor-precos.git
cd monitor-precos

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 3. Instale as dependências
pip install -r requirements.txt
```

---

## 🚀 Como usar

### Coleta básica (1 página)
```bash
python main.py --termo "notebook dell"
```

### Coleta com múltiplas páginas
```bash
python main.py --termo "iphone 15" --paginas 3
```

### Coleta + análise de variação histórica
```bash
python main.py --termo "notebook dell" --paginas 2 --historico
```

### Listar coletas salvas
```bash
python main.py --termo "qualquer" --listar
```

---

## 📊 Exemplo de saída

```
🔍 Buscando 'notebook dell' no Mercado Livre (2 páginas)...

✅ 87 produtos salvos em: data/notebook_dell_20250610_143022.csv

============================================================
  RELATÓRIO DE PREÇOS — MERCADO LIVRE
============================================================

📊 ESTATÍSTICAS GERAIS
   Total de produtos : 87
   Preço mínimo      : R$ 1.899,00
   Preço máximo      : R$ 12.499,00
   Preço médio       : R$ 4.231,50
   Mediana           : R$ 3.799,00

🏷️  TOP 5 MENORES PREÇOS
   1. R$ 1.899,00 — Dell Inspiron 15 Core i5 8GB 256GB SSD...
   2. R$ 2.199,00 — Notebook Dell Vostro 3520 Intel Core i5...
   3. R$ 2.499,00 — Dell Inspiron 3511 i5 11ª Geração 8GB...
   ...
```

---

## 📁 Formato do CSV gerado

| Campo | Descrição |
|---|---|
| `titulo` | Nome do produto |
| `preco` | Preço em reais (float) |
| `vendedor` | Nome do vendedor |
| `avaliacao` | Nota média (ex: 4.8) |
| `num_avaliacoes` | Quantidade de avaliações |
| `link` | URL do produto no ML |
| `coletado_em` | Timestamp da coleta |

---

## 🛠️ Stack Técnica

| Tecnologia | Uso |
|---|---|
| `requests` | Requisições HTTP |
| `BeautifulSoup4` | Parsing do HTML |
| `csv` (stdlib) | Armazenamento dos dados |
| `argparse` (stdlib) | Interface de linha de comando |
| `statistics` (stdlib) | Cálculo das métricas |

---

## ⚠️ Aviso Legal

Este projeto é de uso educacional e para fins de pesquisa. Respeite os [Termos de Uso do Mercado Livre](https://www.mercadolivre.com.br/ajuda/Termos-e-condic-es-de-uso_1764) e o arquivo `robots.txt` do site. Use intervalos adequados entre requisições para não sobrecarregar os servidores.

---

## 👨‍💻 Autor

**Anderson** — Engenheiro de Dados Sênior  
📍 Brasília, DF · Atende remoto em todo o Brasil  
🔗 [Perfil no 99freelas](https://99freelas.com.br) · [LinkedIn](https://linkedin.com)

---

## 📄 Licença

MIT License — sinta-se livre para usar, modificar e distribuir.
