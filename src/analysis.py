from typing import Dict, List

import numpy as np
import pandas as pd
from scipy import stats

from config import (
    ALPHA,
    COLUNAS_DERIVADAS,
    VARIAVEIS_CATEGORICAS,
    VARIAVEIS_PRINCIPAIS_NUMERICAS,
)
from data_loader import normalizar_texto


def classificar_variaveis(df: pd.DataFrame, dicionario: pd.DataFrame) -> pd.DataFrame:
    coluna_variavel = dicionario.columns[0]
    coluna_descricao = dicionario.columns[1]
    coluna_classificacao = dicionario.columns[2]
    linhas = []

    for coluna in df.columns:
        if coluna.endswith("_cod") or coluna in COLUNAS_DERIVADAS:
            continue

        info = dicionario.loc[dicionario[coluna_variavel] == coluna]
        descricao = info[coluna_descricao].iloc[0] if not info.empty else ""
        classificacao = (
            info[coluna_classificacao].iloc[0] if not info.empty else str(df[coluna].dtype)
        )
        linhas.append(
            {
                "variavel": coluna,
                "tipo_python": str(df[coluna].dtype),
                "classificacao_estatistica": classificacao,
                "descricao": descricao,
            }
        )
    return pd.DataFrame(linhas)


def estatisticas_descritivas(df: pd.DataFrame) -> pd.DataFrame:
    numericas = [c for c in VARIAVEIS_PRINCIPAIS_NUMERICAS if c in df.columns]
    estatisticas = df[numericas].agg(
        ["count", "mean", "median", "var", "std", "min", "max"]
    ).T
    estatisticas["moda"] = df[numericas].mode(dropna=True).iloc[0]
    estatisticas["q1"] = df[numericas].quantile(0.25)
    estatisticas["q2"] = df[numericas].quantile(0.50)
    estatisticas["q3"] = df[numericas].quantile(0.75)
    return estatisticas.round(3)


def interpretar_correlacao(valor: float) -> str:
    intensidade = abs(valor)
    if intensidade < 0.30:
        return "fraca"
    if intensidade < 0.60:
        return "moderada"
    return "forte"


def correlacoes_relevantes(df: pd.DataFrame) -> pd.DataFrame:
    pares = [
        ("experiencia_media_anos", "bugs_total", "pearson"),
        ("experiencia_media_anos", "bugs_total", "spearman"),
        ("complexidade_cod", "atraso_dias", "spearman"),
        ("retrabalho_horas", "satisfacao_cliente", "pearson"),
        ("retrabalho_horas", "satisfacao_cliente", "spearman"),
        ("horas_extras", "entregue_no_prazo_cod", "pointbiserial"),
        ("porte_projeto_cod", "custo_real_mil", "spearman"),
    ]
    resultados = []

    for x, y, metodo in pares:
        if metodo == "pearson":
            r, p = stats.pearsonr(df[x], df[y])
        elif metodo == "spearman":
            r, p = stats.spearmanr(df[x], df[y])
        else:
            r, p = stats.pointbiserialr(df[y], df[x])

        resultados.append(
            {
                "relacao": f"{x} x {y}",
                "metodo": metodo,
                "coeficiente": round(float(r), 4),
                "p_valor": round(float(p), 6),
                "interpretacao": f"Associacao {interpretar_correlacao(r)} "
                f"{'positiva' if r > 0 else 'negativa'}.",
            }
        )
    return pd.DataFrame(resultados)


def intervalo_media(serie: pd.Series, nome: str, justificativa: str) -> Dict[str, object]:
    valores = serie.dropna()
    n = len(valores)
    media = valores.mean()
    erro = stats.t.ppf(1 - ALPHA / 2, df=n - 1) * valores.std(ddof=1) / np.sqrt(n)
    return {
        "parametro": nome,
        "justificativa": justificativa,
        "estimativa": round(media, 3),
        "limite_inferior": round(media - erro, 3),
        "limite_superior": round(media + erro, 3),
    }


def intervalo_proporcao(
    serie_binaria: pd.Series, nome: str, justificativa: str
) -> Dict[str, object]:
    valores = serie_binaria.dropna()
    n = len(valores)
    p = valores.mean()
    z = stats.norm.ppf(1 - ALPHA / 2)
    erro = z * np.sqrt(p * (1 - p) / n)
    return {
        "parametro": nome,
        "justificativa": justificativa,
        "estimativa": round(p, 4),
        "limite_inferior": round(max(0, p - erro), 4),
        "limite_superior": round(min(1, p + erro), 4),
    }


def intervalos_confianca(df: pd.DataFrame) -> pd.DataFrame:
    resultados = [
        intervalo_media(
            df["atraso_dias"],
            "Media de atraso dos projetos",
            "Atraso e um indicador central para avaliar cumprimento de prazo.",
        ),
        intervalo_media(
            df["satisfacao_cliente"],
            "Media de satisfacao do cliente",
            "Satisfacao resume a percepcao final do cliente sobre a entrega.",
        ),
        intervalo_proporcao(
            df["entregue_no_prazo_cod"],
            "Proporcao de projetos entregues no prazo",
            "A proporcao mede diretamente a confiabilidade de entrega da empresa.",
        ),
    ]
    return pd.DataFrame(resultados)


def decisao(p_valor: float) -> str:
    return "Rejeitar H0" if p_valor < ALPHA else "Nao rejeitar H0"


def testes_hipoteses(df: pd.DataFrame) -> pd.DataFrame:
    testes = []

    complexidade_norm = df["complexidade"].map(normalizar_texto)
    alta = df.loc[complexidade_norm.isin(["alta", "muito alta"]), "atraso_dias"]
    baixa_media = df.loc[complexidade_norm.isin(["baixa", "media"]), "atraso_dias"]
    estat, p = stats.mannwhitneyu(alta, baixa_media, alternative="greater")
    testes.append(
        {
            "objetivo": "Verificar se projetos de alta complexidade atrasam mais.",
            "teste": "Mann-Whitney U",
            "H0": "O atraso de projetos de alta/muito alta complexidade nao e maior que o dos demais.",
            "H1": "O atraso de projetos de alta/muito alta complexidade e maior que o dos demais.",
            "estatistica": round(float(estat), 4),
            "p_valor": round(float(p), 6),
            "decisao": decisao(p),
            "interpretacao": (
                "Ha evidencia de maior atraso em projetos mais complexos."
                if p < ALPHA
                else "Nao ha evidencia suficiente de maior atraso por complexidade."
            ),
        }
    )

    grupos = [g["indice_desempenho"].values for _, g in df.groupby("metodologia")]
    estat, p = stats.kruskal(*grupos)
    testes.append(
        {
            "objetivo": "Comparar o desempenho geral entre metodologias.",
            "teste": "Kruskal-Wallis",
            "H0": "A distribuicao do indice de desempenho e igual entre metodologias.",
            "H1": "Pelo menos uma metodologia apresenta desempenho diferente.",
            "estatistica": round(float(estat), 4),
            "p_valor": round(float(p), 6),
            "decisao": decisao(p),
            "interpretacao": (
                "Ha evidencia de diferenca de desempenho entre metodologias."
                if p < ALPHA
                else "Nao ha evidencia suficiente de diferenca entre metodologias."
            ),
        }
    )

    prazo_norm = df["entregue_no_prazo"].map(normalizar_texto)
    sim = df.loc[prazo_norm == "sim", "horas_extras"]
    nao = df.loc[prazo_norm == "nao", "horas_extras"]
    estat, p = stats.ttest_ind(sim, nao, equal_var=False)
    testes.append(
        {
            "objetivo": "Avaliar se horas extras diferem entre entregas no prazo e fora do prazo.",
            "teste": "t de Welch",
            "H0": "A media de horas extras e igual nos dois grupos.",
            "H1": "A media de horas extras e diferente nos dois grupos.",
            "estatistica": round(float(estat), 4),
            "p_valor": round(float(p), 6),
            "decisao": decisao(p),
            "interpretacao": (
                "Horas extras diferem significativamente entre os grupos."
                if p < ALPHA
                else "Nao ha evidencia suficiente de diferenca nas horas extras."
            ),
        }
    )
    return pd.DataFrame(testes)


def resumo_metodologia(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("metodologia")
        .agg(
            projetos=("id_projeto", "count"),
            atraso_medio=("atraso_dias", "mean"),
            bugs_medios=("bugs_total", "mean"),
            retrabalho_medio=("retrabalho_horas", "mean"),
            satisfacao_media=("satisfacao_cliente", "mean"),
            desempenho_medio=("indice_desempenho", "mean"),
            taxa_no_prazo=("entregue_no_prazo_cod", "mean"),
        )
        .round(3)
        .sort_values("desempenho_medio", ascending=False)
    )


def conclusoes_automaticas(
    df: pd.DataFrame,
    correlacoes: pd.DataFrame,
    metodos: pd.DataFrame,
) -> List[str]:
    conclusoes = [
        f"A base possui {len(df)} projetos e {df.shape[1]} variaveis apos os campos derivados.",
        f"O atraso medio foi de {df['atraso_dias'].mean():.2f} dias, com mediana de "
        f"{df['atraso_dias'].median():.2f} dias.",
        f"A satisfacao media do cliente foi {df['satisfacao_cliente'].mean():.2f} em uma escala de 0 a 10.",
        f"A taxa de projetos entregues no prazo foi {df['entregue_no_prazo_cod'].mean() * 100:.1f}%.",
    ]

    rel_retrabalho = correlacoes.loc[
        correlacoes["relacao"] == "retrabalho_horas x satisfacao_cliente"
    ].iloc[0]
    conclusoes.append(
        f"Retrabalho e satisfacao apresentam {str(rel_retrabalho['interpretacao']).lower()} "
        f"(r={rel_retrabalho['coeficiente']})."
    )

    melhor_metodo = metodos.index[0]
    conclusoes.append(
        f"Pelo indice composto de desempenho, a metodologia com melhor resultado medio foi {melhor_metodo}."
    )
    return conclusoes


def frequencias_categoricas(df: pd.DataFrame) -> Dict[str, pd.Series]:
    return {
        coluna: df[coluna].value_counts()
        for coluna in VARIAVEIS_CATEGORICAS
        if coluna in df.columns
    }
