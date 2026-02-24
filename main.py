"""
main.py
Ponto de entrada do Monitor de Preços — Mercado Livre.

Uso:
    python main.py --termo "notebook dell" --paginas 2
    python main.py --termo "iphone 15" --paginas 1 --historico
"""

import argparse
import sys
from src.scraper import buscar_produtos
from src.storage import salvar_coleta, carregar_historico, listar_coletas
from src.analysis import estatisticas, detectar_variacao, top_ofertas, imprimir_relatorio


def parse_args():
    parser = argparse.ArgumentParser(
        description="🕷️  Monitor de Preços — Mercado Livre",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    parser.add_argument(
        "--termo", "-t",
        type=str,
        required=True,
        help="Termo de busca (ex: 'notebook dell', 'iphone 15')",
    )
    parser.add_argument(
        "--paginas", "-p",
        type=int,
        default=1,
        help="Número de páginas a coletar (padrão: 1, máx recomendado: 5)",
    )
    parser.add_argument(
        "--historico",
        action="store_true",
        help="Exibe variações de preço comparando com coletas anteriores",
    )
    parser.add_argument(
        "--listar",
        action="store_true",
        help="Lista todos os arquivos de coleta salvos",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    if args.listar:
        arquivos = listar_coletas()
        if arquivos:
            print("\n📁 Coletas salvas:")
            for a in arquivos:
                print(f"   - {a}")
        else:
            print("Nenhuma coleta salva ainda.")
        sys.exit(0)

    print(f"\n🔍 Buscando '{args.termo}' no Mercado Livre ({args.paginas} página(s))...\n")

    # 1. Coleta
    produtos = buscar_produtos(args.termo, paginas=args.paginas)

    if not produtos:
        print("❌ Nenhum produto encontrado. Verifique o termo ou tente novamente.")
        sys.exit(1)

    # 2. Salva
    caminho = salvar_coleta(produtos, args.termo)
    print(f"✅ {len(produtos)} produtos salvos em: {caminho}")

    # 3. Análise
    stats = estatisticas(produtos)

    variacoes = []
    if args.historico:
        historico = carregar_historico(args.termo)
        variacoes = detectar_variacao(historico)

    ofertas = top_ofertas(produtos)

    # 4. Relatório
    imprimir_relatorio(stats, variacoes, ofertas)


if __name__ == "__main__":
    main()
