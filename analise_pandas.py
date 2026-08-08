"""Versão alternativa da análise financeira usando pandas."""

from pathlib import Path

import pandas as pd


ARQUIVO_CSV = Path(__file__).parent / "transacoes.csv"


def carregar_dados(caminho=ARQUIVO_CSV):
    """Carrega o CSV e mantém somente as transações válidas."""
    dados = pd.read_csv(caminho, dtype=str)

    dados["id"] = pd.to_numeric(dados["id"], errors="coerce")
    dados["valor"] = pd.to_numeric(dados["valor"], errors="coerce")
    dados["data"] = pd.to_datetime(dados["data"], format="%Y-%m-%d", errors="coerce")

    linhas_validas = (
        dados["id"].notna()
        & dados["cliente_id"].notna()
        & dados["cliente_id"].str.strip().ne("")
        & dados["data"].notna()
        & dados["tipo"].isin(["credito", "debito"])
        & dados["valor"].notna()
        & dados["valor"].gt(0)
    )

    dados_validos = dados.loc[linhas_validas].copy()
    dados_validos["mes"] = dados_validos["data"].dt.strftime("%Y-%m")
    return dados_validos


def gerar_resumo_mensal(dados):
    """Agrupa os dados por mês e calcula as principais métricas."""
    dados = dados.copy()
    dados["credito"] = dados["valor"].where(dados["tipo"] == "credito", 0)
    dados["debito"] = dados["valor"].where(dados["tipo"] == "debito", 0)

    resumo = dados.groupby("mes").agg(
        quantidade=("id", "count"),
        total_credito=("credito", "sum"),
        total_debito=("debito", "sum"),
        media=("valor", "mean"),
        maior_valor=("valor", "max"),
        menor_valor=("valor", "min"),
    )
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]

    ordem_colunas = [
        "quantidade",
        "total_credito",
        "total_debito",
        "saldo",
        "media",
        "maior_valor",
        "menor_valor",
    ]
    return resumo[ordem_colunas]


if __name__ == "__main__":
    transacoes = carregar_dados()
    resumo_mensal = gerar_resumo_mensal(transacoes)

    print("===== ANÁLISE ALTERNATIVA COM PANDAS =====")
    print(resumo_mensal.round(2).to_string())
