"""
storage.py
Salva e lê os dados coletados em arquivos CSV.
"""

import csv
import os
from datetime import datetime
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def salvar_coleta(produtos: list[dict], termo: str) -> str:
    """
    Salva a lista de produtos em CSV com timestamp.

    Args:
        produtos: lista de dicts retornada pelo scraper
        termo: termo de busca usado (usado no nome do arquivo)

    Returns:
        Caminho do arquivo salvo.
    """
    if not produtos:
        logger.warning("Nenhum produto para salvar.")
        return ""

    agora = datetime.now()
    nome_arquivo = f"{termo.replace(' ', '_')}_{agora.strftime('%Y%m%d_%H%M%S')}.csv"
    caminho = DATA_DIR / nome_arquivo

    campos = ["titulo", "preco", "vendedor", "avaliacao", "num_avaliacoes", "link", "coletado_em"]

    with open(caminho, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        for produto in produtos:
            produto["coletado_em"] = agora.strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow({k: produto.get(k, "") for k in campos})

    logger.info(f"Dados salvos em: {caminho}")
    return str(caminho)


def carregar_historico(termo: str) -> list[dict]:
    """
    Carrega todos os CSVs de coletas anteriores para um termo.

    Args:
        termo: termo de busca para filtrar os arquivos

    Returns:
        Lista com todos os registros históricos.
    """
    prefix = termo.replace(" ", "_")
    arquivos = sorted(DATA_DIR.glob(f"{prefix}_*.csv"))

    historico = []
    for arq in arquivos:
        with open(arq, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            historico.extend(list(reader))

    logger.info(f"{len(historico)} registros históricos carregados para '{termo}'")
    return historico


def listar_coletas() -> list[str]:
    """Lista todos os arquivos de coleta disponíveis."""
    return [f.name for f in sorted(DATA_DIR.glob("*.csv"))]
