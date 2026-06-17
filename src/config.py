import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "Dados_Brutos_estatistica_estudo_caso.xlsx"
DOWNLOADS_FILE = Path.home() / "Downloads" / "Dados_Brutos_estatistica_estudo_caso.xlsx"
GRAFICOS_DIR = BASE_DIR / "graficos"
RESULTADOS_DIR = BASE_DIR / "resultados"
RESUMO_FILE = RESULTADOS_DIR / "resumo_resultados.txt"

os.environ.setdefault("MPLCONFIGDIR", str(BASE_DIR / ".matplotlib"))

ALPHA = 0.05

ORDENS_ORDINAIS = {
    "porte_projeto": {"pequeno": 1, "medio": 2, "grande": 3},
    "complexidade": {"baixa": 1, "media": 2, "alta": 3, "muito alta": 4},
    "entregue_no_prazo": {"nao": 0, "sim": 1},
}

VARIAVEIS_PRINCIPAIS_NUMERICAS = [
    "experiencia_media_anos",
    "duracao_planejada_dias",
    "duracao_real_dias",
    "atraso_dias",
    "horas_extras",
    "bugs_total",
    "bugs_criticos",
    "retrabalho_horas",
    "custo_estimado_mil",
    "custo_real_mil",
    "satisfacao_cliente",
]

VARIAVEIS_CATEGORICAS = [
    "ano_conclusao",
    "setor_cliente",
    "metodologia",
    "equipe",
    "porte_projeto",
    "complexidade",
    "entregue_no_prazo",
]

COLUNAS_DERIVADAS = {
    "estouro_custo_mil",
    "estouro_custo_percentual",
    "indice_desempenho",
}
