from typing import List

import pandas as pd

from config import RESUMO_FILE, RESULTADOS_DIR, VARIAVEIS_CATEGORICAS


def escrever_resumo(
    df: pd.DataFrame,
    tipos: pd.DataFrame,
    descritivas: pd.DataFrame,
    correlacoes: pd.DataFrame,
    intervalos: pd.DataFrame,
    testes: pd.DataFrame,
    metodos: pd.DataFrame,
    conclusoes: List[str],
) -> None:
    RESULTADOS_DIR.mkdir(exist_ok=True)
    qtd_originais = len(tipos)

    with RESUMO_FILE.open("w", encoding="utf-8") as f:
        f.write("RESUMO ESTATISTICO - TRABALHO FINAL\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"Quantidade de registros: {len(df)}\n")
        f.write(f"Quantidade de variaveis originais: {qtd_originais}\n")
        f.write(f"Quantidade de variaveis analisadas com derivados: {df.shape[1]}\n\n")

        f.write("CLASSIFICACAO DAS VARIAVEIS\n")
        f.write(tipos.to_string(index=False))
        f.write("\n\nESTATISTICAS DESCRITIVAS\n")
        f.write(descritivas.to_string())
        f.write("\n\nFREQUENCIAS CATEGORICAS\n")
        for coluna in VARIAVEIS_CATEGORICAS:
            if coluna in df.columns:
                f.write(f"\n{coluna}\n")
                f.write(df[coluna].value_counts().to_string())
                f.write("\n")

        f.write("\nCORRELACOES RELEVANTES\n")
        f.write(correlacoes.to_string(index=False))
        f.write("\n\nINTERVALOS DE CONFIANCA DE 95%\n")
        f.write(intervalos.to_string(index=False))
        f.write("\n\nTESTES DE HIPOTESES\n")
        f.write(testes.to_string(index=False))
        f.write("\n\nDESEMPENHO POR METODOLOGIA\n")
        f.write(metodos.to_string())
        f.write("\n\nCONCLUSOES AUTOMATICAS\n")
        for i, conclusao in enumerate(conclusoes, start=1):
            f.write(f"{i}. {conclusao}\n")
