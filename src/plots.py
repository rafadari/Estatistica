import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from config import GRAFICOS_DIR, VARIAVEIS_CATEGORICAS, VARIAVEIS_PRINCIPAIS_NUMERICAS


def salvar_graficos(df: pd.DataFrame) -> None:
    GRAFICOS_DIR.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid", palette="Set2")

    for coluna in VARIAVEIS_PRINCIPAIS_NUMERICAS:
        if coluna not in df.columns:
            continue

        plt.figure(figsize=(8, 5))
        sns.histplot(df[coluna], kde=True, bins=20)
        plt.title(f"Histograma - {coluna}")
        plt.xlabel(coluna)
        plt.ylabel("Frequencia")
        plt.tight_layout()
        plt.savefig(GRAFICOS_DIR / f"histograma_{coluna}.png", dpi=150)
        plt.close()

        plt.figure(figsize=(8, 4))
        sns.boxplot(x=df[coluna])
        plt.title(f"Boxplot - {coluna}")
        plt.xlabel(coluna)
        plt.tight_layout()
        plt.savefig(GRAFICOS_DIR / f"boxplot_{coluna}.png", dpi=150)
        plt.close()

    for coluna in VARIAVEIS_CATEGORICAS:
        if coluna not in df.columns:
            continue

        plt.figure(figsize=(8, 5))
        ordem = df[coluna].value_counts().index
        sns.countplot(data=df, x=coluna, order=ordem)
        plt.title(f"Distribuicao - {coluna}")
        plt.xlabel(coluna)
        plt.ylabel("Quantidade")
        plt.xticks(rotation=30, ha="right")
        plt.tight_layout()
        plt.savefig(GRAFICOS_DIR / f"barras_{coluna}.png", dpi=150)
        plt.close()

    dispersoes = [
        ("experiencia_media_anos", "bugs_total"),
        ("retrabalho_horas", "satisfacao_cliente"),
        ("horas_extras", "atraso_dias"),
        ("custo_estimado_mil", "custo_real_mil"),
    ]
    for x, y in dispersoes:
        plt.figure(figsize=(8, 5))
        sns.regplot(data=df, x=x, y=y, scatter_kws={"alpha": 0.7})
        plt.title(f"Dispersao - {x} x {y}")
        plt.tight_layout()
        plt.savefig(GRAFICOS_DIR / f"dispersao_{x}_x_{y}.png", dpi=150)
        plt.close()

    plt.figure(figsize=(12, 9))
    corr_cols = VARIAVEIS_PRINCIPAIS_NUMERICAS + [
        "complexidade_cod",
        "porte_projeto_cod",
        "entregue_no_prazo_cod",
        "estouro_custo_percentual",
        "indice_desempenho",
    ]
    corr_cols = [c for c in corr_cols if c in df.columns]
    sns.heatmap(df[corr_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
    plt.title("Heatmap de correlacao")
    plt.tight_layout()
    plt.savefig(GRAFICOS_DIR / "heatmap_correlacao.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="complexidade", y="atraso_dias")
    plt.title("Complexidade x atraso")
    plt.tight_layout()
    plt.savefig(GRAFICOS_DIR / "boxplot_complexidade_atraso.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="porte_projeto", y="custo_real_mil")
    plt.title("Porte do projeto x custo real")
    plt.tight_layout()
    plt.savefig(GRAFICOS_DIR / "boxplot_porte_custo_real.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="metodologia", y="indice_desempenho")
    plt.title("Metodologia x indice de desempenho")
    plt.tight_layout()
    plt.savefig(GRAFICOS_DIR / "boxplot_metodologia_desempenho.png", dpi=150)
    plt.close()
