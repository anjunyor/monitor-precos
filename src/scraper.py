"""
scraper.py
Coleta preços de produtos no Mercado Livre usando requests + BeautifulSoup.
"""

import requests
from bs4 import BeautifulSoup
import time
import random
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "pt-BR,pt;q=0.9",
}


def buscar_produtos(termo: str, paginas: int = 1) -> list[dict]:
    """
    Busca produtos no Mercado Livre pelo termo informado.

    Args:
        termo: palavra-chave da busca (ex: 'notebook dell')
        paginas: número de páginas a coletar (cada página tem ~48 produtos)

    Returns:
        Lista de dicionários com os dados dos produtos.
    """
    produtos = []

    for pagina in range(1, paginas + 1):
        offset = (pagina - 1) * 48
        url = f"https://lista.mercadolivre.com.br/{termo.replace(' ', '-')}_Desde_{offset + 1}"

        logger.info(f"Coletando página {pagina} → {url}")

        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            response.raise_for_status()
        except requests.RequestException as e:
            logger.error(f"Erro ao acessar página {pagina}: {e}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        itens = soup.select("li.ui-search-layout__item")

        if not itens:
            logger.warning(f"Nenhum item encontrado na página {pagina}. Verifique se o seletor mudou.")
            break

        for item in itens:
            produto = _extrair_produto(item)
            if produto:
                produtos.append(produto)

        # Pausa aleatória para evitar bloqueio
        time.sleep(random.uniform(2.0, 4.5))

    logger.info(f"Total de produtos coletados: {len(produtos)}")
    return produtos


def _extrair_produto(item) -> Optional[dict]:
    """Extrai os dados de um card de produto."""
    try:
        # Título
        titulo_el = item.select_one("h2.poly-box a, a.poly-component__title")
        titulo = titulo_el.get_text(strip=True) if titulo_el else None

        # Link
        link_el = item.select_one("a.poly-component__title, h2.poly-box a")
        link = link_el["href"].split("#")[0] if link_el and link_el.has_attr("href") else None

        # Preço principal (parte inteira)
        preco_int_el = item.select_one("span.andes-money-amount__fraction")
        preco_int = preco_int_el.get_text(strip=True).replace(".", "") if preco_int_el else None

        # Centavos (opcional)
        preco_dec_el = item.select_one("span.andes-money-amount__cents")
        preco_dec = preco_dec_el.get_text(strip=True) if preco_dec_el else "00"

        if not titulo or not preco_int:
            return None

        preco_float = float(f"{preco_int}.{preco_dec}")

        # Vendedor
        vendedor_el = item.select_one("span.poly-component__seller")
        vendedor = vendedor_el.get_text(strip=True) if vendedor_el else "N/A"

        # Avaliação
        rating_el = item.select_one("span.poly-reviews__rating")
        rating = rating_el.get_text(strip=True) if rating_el else None

        # Quantidade de avaliações
        qtd_av_el = item.select_one("span.poly-reviews__total")
        qtd_avaliacoes = qtd_av_el.get_text(strip=True).strip("()") if qtd_av_el else None

        return {
            "titulo": titulo,
            "preco": preco_float,
            "vendedor": vendedor,
            "avaliacao": rating,
            "num_avaliacoes": qtd_avaliacoes,
            "link": link,
        }

    except Exception as e:
        logger.debug(f"Erro ao extrair produto: {e}")
        return None
