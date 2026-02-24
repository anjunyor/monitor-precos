"""
analysis.py
Análise de preços: estatísticas, variações e relatório de oportunidades.
"""

import statistics
from collections import defaultdict
import logging

logger = logging.getLogger(__name__)


def estatisticas(produtos: list[dict]) -> dict:
    """
    Calcula estatísticas gerais de uma lista de produtos.

    Args:
        produtos: lista de dicts com campo 'preco' (float)

    Returns:
        Dicionário com min, max, media, mediana e desvio padrão.
    """
    precos = [p["preco"] for p in produtos if isinstance(p.get("preco"), (int, float))]

    if not precos:
        return {}

    return {
        "total_produtos": len(precos),
        "preco_minimo": min(precos),
        "preco_maximo": max(precos),
        "preco_medio": round(statistics.mean(precos), 2),
        "mediana": round(statistics.median(precos), 2),
        "desvio_padrao": round(statistics.stdev(precos), 2) if len(precos) > 1 else 0,
    }


def detectar_variacao(historico: list[dict], threshold_pct: float = 5.0) -> list[dict]:
    """
    Detecta produtos cujo preço variou mais que o threshold entre coletas.

    Args:
        historico: lista de registros históricos com 'titulo', 'preco', 'coletado_em'
        threshold_pct: percentual mínimo de variação para reportar (padrão: 5%)

    Returns:
        Lista de produtos com variação relevante.
    """
    # Agrupa por título
    por_titulo = defaultdict(list)
    for registro in historico:
        try:
            preco = float(str(registro.get("preco", "0")).replace(",", "."))
            por_titulo[registro["titulo"]].append({
                "preco": preco,
                "coletado_em": registro.get("coletado_em", ""),
            })
        except (ValueError, KeyError):
            continue

    variacoes = []
    for titulo, registros in por_titulo.items():
        if len(registros) < 2:
            continue

        registros_ord = sorted(registros, key=lambda x: x["coletado_em"])
        preco_anterior = registros_ord[-2]["preco"]
        preco_atual = registros_ord[-1]["preco"]

        if preco_anterior == 0:
            continue

        variacao_pct = ((preco_atual - preco_anterior) / preco_anterior) * 100

        if abs(variacao_pct) >= threshold_pct:
            variacoes.append({
                "titulo": titulo,
                "preco_anterior": preco_anterior,
                "preco_atual": preco_atual,
                "variacao_pct": round(variacao_pct, 2),
                "tendencia": "↓ QUEDA" if variacao_pct < 0 else "↑ ALTA",
            })

    variacoes.sort(key=lambda x: abs(x["variacao_pct"]), reverse=True)
    return variacoes


def top_ofertas(produtos: list[dict], n: int = 10) -> list[dict]:
    """
    Retorna os N produtos com menor preço da coleta atual.

    Args:
        produtos: lista de produtos coletados
        n: quantidade de produtos a retornar

    Returns:
        Lista com os N produtos mais baratos.
    """
    validos = [p for p in produtos if isinstance(p.get("preco"), (int, float)) and p["preco"] > 0]
    return sorted(validos, key=lambda x: x["preco"])[:n]


def imprimir_relatorio(stats: dict, variacoes: list[dict], ofertas: list[dict]) -> None:
    """Imprime um relatório formatado no terminal."""
    print("\n" + "=" * 60)
    print("  RELATÓRIO DE PREÇOS — MERCADO LIVRE")
    print("=" * 60)

    if stats:
        print(f"\n📊 ESTATÍSTICAS GERAIS")
        print(f"   Total de produtos : {stats['total_produtos']}")
        print(f"   Preço mínimo      : R$ {stats['preco_minimo']:,.2f}")
        print(f"   Preço máximo      : R$ {stats['preco_maximo']:,.2f}")
        print(f"   Preço médio       : R$ {stats['preco_medio']:,.2f}")
        print(f"   Mediana           : R$ {stats['mediana']:,.2f}")

    if variacoes:
        print(f"\n🔔 VARIAÇÕES DE PREÇO (≥5%)")
        for v in variacoes[:10]:
            print(f"   {v['tendencia']} {v['variacao_pct']:+.1f}% | "
                  f"R$ {v['preco_anterior']:,.2f} → R$ {v['preco_atual']:,.2f} | "
                  f"{v['titulo'][:50]}...")

    if ofertas:
        print(f"\n🏷️  TOP 5 MENORES PREÇOS")
        for i, o in enumerate(ofertas[:5], 1):
            print(f"   {i}. R$ {o['preco']:,.2f} — {o['titulo'][:55]}...")

    print("\n" + "=" * 60 + "\n")
