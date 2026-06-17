import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

from analysis import (
    classificar_variaveis,
    conclusoes_automaticas,
    correlacoes_relevantes,
    estatisticas_descritivas,
    intervalos_confianca,
    resumo_metodologia,
    testes_hipoteses,
)
from config import GRAFICOS_DIR, RESUMO_FILE
from data_loader import carregar_dados, preparar_dados
from plots import salvar_graficos
from report import escrever_resumo


def main() -> None:
    dados, dicionario = carregar_dados()
    dados = preparar_dados(dados)

    tipos = classificar_variaveis(dados, dicionario)
    descritivas = estatisticas_descritivas(dados)
    correlacoes = correlacoes_relevantes(dados)
    intervalos = intervalos_confianca(dados)
    testes = testes_hipoteses(dados)
    metodos = resumo_metodologia(dados)
    conclusoes = conclusoes_automaticas(dados, correlacoes, metodos)

    salvar_graficos(dados)
    escrever_resumo(
        dados, tipos, descritivas, correlacoes, intervalos, testes, metodos, conclusoes
    )

    print("Analise concluida com sucesso.")
    print(f"Graficos salvos em: {GRAFICOS_DIR}")
    print(f"Resumo salvo em: {RESUMO_FILE}")
    print("\nPrincipais conclusoes:")
    for conclusao in conclusoes:
        print(f"- {conclusao}")


if __name__ == "__main__":
    main()
