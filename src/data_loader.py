import unicodedata
from pathlib import Path
from typing import Tuple

import pandas as pd
from scipy import stats

from config import DATA_FILE, DOWNLOADS_FILE, ORDENS_ORDINAIS


def localizar_planilha() -> Path:
    """Localiza a planilha no projeto ou, como alternativa, na pasta Downloads."""
    if DATA_FILE.exists():
        return DATA_FILE
    if DOWNLOADS_FILE.exists():
        return DOWNLOADS_FILE
    raise FileNotFoundError(
        "Planilha nao encontrada. Coloque o arquivo em data/ ou na pasta Downloads."
    )


def normalizar_texto(valor: object) -> str:
    texto = str(valor).strip().lower()
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(ch for ch in texto if not unicodedata.combining(ch))


def carregar_dados() -> Tuple[pd.DataFrame, pd.DataFrame]:
    arquivo = localizar_planilha()
    dados = pd.read_excel(arquivo, sheet_name="Dados_Brutos", engine="openpyxl")
    dicionario = pd.read_excel(arquivo, sheet_name="Dicionario", engine="openpyxl")
    return dados, dicionario


def preparar_dados(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for coluna, mapa in ORDENS_ORDINAIS.items():
        if coluna in df.columns:
            df[f"{coluna}_cod"] = df[coluna].map(
                lambda valor: mapa.get(normalizar_texto(valor))
            )

    df["estouro_custo_mil"] = df["custo_real_mil"] - df["custo_estimado_mil"]
    df["estouro_custo_percentual"] = (
        df["estouro_custo_mil"] / df["custo_estimado_mil"]
    ) * 100

    indicadores_ruins = [
        "atraso_dias",
        "bugs_total",
        "retrabalho_horas",
        "estouro_custo_percentual",
    ]
    z_ruins = df[indicadores_ruins].apply(stats.zscore, nan_policy="omit")
    z_satisfacao = stats.zscore(df["satisfacao_cliente"], nan_policy="omit")
    df["indice_desempenho"] = z_satisfacao - z_ruins.mean(axis=1)
    return df
