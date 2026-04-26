import pandas as pd

MESES = [
    "Mai/25", "Jun/25", "Jul/25", "Ago/25", "Set/25", "Out/25",
    "Nov/25", "Dez/25", "Jan/26", "Fev/26", "Mar/26", "Abr/26"
]

EMPRESAS_MIL = [8.2, 9.1, 10.4, 11.8, 13.2, 15.0, 17.4, 18.9, 20.1, 22.3, 24.7, 27.0]

MOTIVOS = {
    "motivo": [
        "Automação de atendimento",
        "Redução de custos operacionais",
        "Alta taxa de abertura (98%)",
        "Integração CRM / Omnichannel",
        "Demanda dos próprios clientes",
        "Pagamento integrado no chat",
        "Conformidade e segurança (LGPD)",
    ],
    "percentual": [78, 65, 61, 54, 49, 38, 31],
}

SETORES = {
    "setor": [
        "Varejo", "Financeiro/Bancos", "Saúde", "Educação",
        "Logística", "Tecnologia", "Imobiliário", "Alimentação",
        "Turismo", "Outros",
    ],
    "percentual": [24, 18, 12, 11, 10, 9, 7, 5, 3, 1],
}

CRESCIMENTO_SETORES = {
    "setor": [
        "Varejo", "Financeiro/Bancos", "Saúde", "Educação",
        "Logística", "Tecnologia", "Imobiliário", "Alimentação",
        "Turismo",
    ],
    "mai_25": [1.97, 1.48, 0.98, 0.90, 0.82, 0.74, 0.57, 0.41, 0.25],
    "abr_26": [6.48, 4.86, 3.24, 2.97, 2.70, 2.43, 1.89, 1.35, 0.81],
}


def df_evolucao():
    return pd.DataFrame({"mes": MESES, "empresas_mil": EMPRESAS_MIL})


def df_motivos():
    df = pd.DataFrame(MOTIVOS)
    return df.sort_values("percentual")


def df_setores():
    return pd.DataFrame(SETORES)


def df_crescimento():
    df = pd.DataFrame(CRESCIMENTO_SETORES)
    return df
