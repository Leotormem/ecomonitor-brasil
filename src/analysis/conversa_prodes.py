import re
from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]

PRODES_PATH = (
    ROOT_DIR
    / "data"
    / "processed"
    / "desmatamento_prodes.csv"
)


def carregar_prodes():
    if not PRODES_PATH.exists():
        raise FileNotFoundError(
            "Arquivo PRODES não encontrado."
        )

    return pd.read_csv(
        PRODES_PATH
    )


def maior_desmatamento_no_ano(
    ano: int,
):
    df = carregar_prodes()

    dados_ano = df[
        df["Ano"] == ano
    ]

    if dados_ano.empty:
        raise ValueError(
            f"Não existem dados PRODES para {ano}."
        )

    linha = dados_ano.loc[
        dados_ano["Area_km2"].idxmax()
    ]

    return {
        "uf": str(
            linha["UF"]
        ),
        "ano": int(
            linha["Ano"]
        ),
        "area_km2": float(
            linha["Area_km2"]
        ),
    }


def desmatamento_uf_ano(
    uf: str,
    ano: int,
):
    df = carregar_prodes()

    dados = df[
        (
            df["UF"]
            .astype(str)
            .str.lower()
            == uf.lower()
        )
        & (
            df["Ano"]
            == ano
        )
    ]

    if dados.empty:
        raise ValueError(
            f"Não existem dados para {uf} em {ano}."
        )

    linha = dados.iloc[0]

    return {
        "uf": str(
            linha["UF"]
        ),
        "ano": int(
            linha["Ano"]
        ),
        "area_km2": float(
            linha["Area_km2"]
        ),
    }


def comparar_anos(
    uf: str,
    ano_inicial: int,
    ano_final: int,
):
    dado_inicial = desmatamento_uf_ano(
        uf,
        ano_inicial,
    )

    dado_final = desmatamento_uf_ano(
        uf,
        ano_final,
    )

    diferenca = (
        dado_final["area_km2"]
        - dado_inicial["area_km2"]
    )

    if dado_inicial["area_km2"] == 0:
        variacao_percentual = None

    else:
        variacao_percentual = (
            diferenca
            / dado_inicial["area_km2"]
            * 100
        )

    return {
        "uf": uf,
        "ano_inicial": ano_inicial,
        "ano_final": ano_final,
        "area_inicial":
            dado_inicial["area_km2"],
        "area_final":
            dado_final["area_km2"],
        "diferenca":
            diferenca,
        "variacao_percentual":
            variacao_percentual,
    }


def gerar_fato_comparacao(
    uf: str,
    ano_inicial: int,
    ano_final: int,
):
    dado = comparar_anos(
        uf,
        ano_inicial,
        ano_final,
    )

    diferenca = dado[
        "diferenca"
    ]

    percentual = dado[
        "variacao_percentual"
    ]

    if diferenca < 0:
        movimento = "redução"
        valor_diferenca = abs(
            diferenca
        )

    elif diferenca > 0:
        movimento = "aumento"
        valor_diferenca = diferenca

    else:
        movimento = "estabilidade"
        valor_diferenca = 0

    if percentual is None:
        texto_percentual = (
            "Não foi possível calcular "
            "a variação percentual."
        )

    else:
        texto_percentual = (
            f"A variação foi de "
            f"{percentual:.2f}%."
        )

    return (
        f"Em {uf}, entre {ano_inicial} "
        f"e {ano_final}, houve {movimento} "
        f"de {valor_diferenca:.2f} km². "
        f"{texto_percentual}"
    )


def extrair_anos(
    texto: str,
):
    encontrados = re.findall(
        r"\b(19\d{2}|20\d{2})\b",
        texto,
    )

    return [
        int(ano)
        for ano in encontrados
    ]


def listar_ufs():
    df = carregar_prodes()

    return sorted(
        df["UF"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )


def extrair_uf(
    texto: str,
):
    texto_lower = texto.lower()

    ufs = listar_ufs()

    for uf in sorted(
        ufs,
        key=len,
        reverse=True,
    ):
        if uf.lower() in texto_lower:
            return uf

    return None


def interpretar_pergunta(
    texto: str,
    notas: dict | None = None,
):
    texto_lower = texto.lower()

    anos = extrair_anos(
        texto
    )

    uf = extrair_uf(
        texto
    )

    if notas is None:
        notas = {}

    uf_atual = notas.get(
        "uf_atual"
    )

    ano_atual = notas.get(
        "ano_atual"
    )

    ano_anterior = notas.get(
        "ano_anterior"
    )

    ufs_citadas = notas.get(
        "ufs_citadas",
        [],
    )

    # =====================================================
    # NOVO CASO:
    # "Qual foi o primeiro estado que eu perguntei?"
    # =====================================================

    if (
        "primeiro" in texto_lower
        and "estado" in texto_lower
        and (
            "perguntei" in texto_lower
            or "citei" in texto_lower
            or "mencionei" in texto_lower
        )
    ):
        return {
            "tipo":
                "primeira_uf_citada",
            "uf":
                (
                    ufs_citadas[0]
                    if ufs_citadas
                    else None
                ),
        }

    # =====================================================
    # "Compare com 2025."
    # =====================================================

    if (
        "compar" in texto_lower
        and uf is None
        and len(anos) == 1
        and uf_atual is not None
        and ano_atual is not None
    ):
        return {
            "tipo":
                "comparacao_com_ano_contextual",
            "uf":
                uf_atual,
            "ano_inicial":
                ano_atual,
            "ano_final":
                anos[0],
        }

    # =====================================================
    # "Volte para o Pará."
    # =====================================================

    if (
        uf is not None
        and ano_atual is not None
        and (
            "volte" in texto_lower
            or "voltar" in texto_lower
            or "retorne" in texto_lower
        )
    ):
        if uf in ufs_citadas:
            return {
                "tipo":
                    "retorno_uf_contextual",
                "uf":
                    uf,
                "ano":
                    ano_atual,
            }

    # =====================================================
    # "E em 2024?"
    # =====================================================

    if (
        uf is None
        and len(anos) == 1
        and uf_atual is not None
        and (
            texto_lower.startswith("e ")
            or texto_lower.startswith("em ")
        )
    ):
        return {
            "tipo":
                "ano_contextual",
            "uf":
                uf_atual,
            "ano":
                anos[0],
        }

    # =====================================================
    # "E o Acre?"
    # =====================================================

    if (
        uf is not None
        and not anos
        and ano_atual is not None
        and (
            texto_lower.startswith("e ")
            or texto_lower.startswith("e o ")
            or texto_lower.startswith("e a ")
        )
    ):
        return {
            "tipo":
                "troca_uf_contextual",
            "uf":
                uf,
            "ano":
                ano_atual,
        }

    # =====================================================
    # "Quanto ele caiu?" / "Quanto ele mudou?"
    # =====================================================

    if (
        "quanto" in texto_lower
        and (
            "caiu" in texto_lower
            or "diminuiu" in texto_lower
            or "reduziu" in texto_lower
            or "mudou" in texto_lower
        )
        and uf is None
        and not anos
        and uf_atual is not None
        and ano_atual is not None
        and ano_anterior is not None
    ):
        return {
            "tipo":
                "comparacao_contextual",
            "uf":
                uf_atual,
            "ano_inicial":
                min(
                    ano_atual,
                    ano_anterior,
                ),
            "ano_final":
                max(
                    ano_atual,
                    ano_anterior,
                ),
        }

    # =====================================================
    # "E no ano anterior?"
    # =====================================================

    if (
        "ano anterior" in texto_lower
        and uf is None
        and not anos
        and uf_atual is not None
        and ano_atual is not None
    ):
        return {
            "tipo":
                "ano_anterior",
            "uf":
                uf_atual,
            "ano":
                int(ano_atual) - 1,
        }

    # =====================================================
    # Maior desmatamento
    # =====================================================

    if (
        "maior" in texto_lower
        and "desmat" in texto_lower
        and anos
    ):
        return {
            "tipo":
                "maior_desmatamento",
            "ano":
                anos[0],
            "uf":
                None,
        }

    # =====================================================
    # UF + um ano
    # =====================================================

    if (
        uf is not None
        and len(anos) == 1
    ):
        return {
            "tipo":
                "uf_ano",
            "ano":
                anos[0],
            "uf":
                uf,
        }

    # =====================================================
    # UF + dois anos
    # =====================================================

    if (
        uf is not None
        and len(anos) >= 2
    ):
        return {
            "tipo":
                "comparacao",
            "ano_inicial":
                anos[0],
            "ano_final":
                anos[1],
            "uf":
                uf,
        }

    return {
        "tipo":
            "nao_identificado",
        "uf":
            uf,
        "anos":
            anos,
    }


def responder_pergunta(
    texto: str,
    notas: dict | None = None,
):
    if notas is None:
        notas = {}

    uf_atual = notas.get(
        "uf_atual"
    )

    ano_atual = notas.get(
        "ano_atual"
    )

    interpretacao = interpretar_pergunta(
        texto,
        notas=notas,
    )

    tipo = interpretacao[
        "tipo"
    ]

    if tipo == "primeira_uf_citada":

        primeira_uf = interpretacao.get(
            "uf"
        )

        if primeira_uf is None:

            return {
                "resposta": (
                    "Ainda não há nenhum estado "
                    "registrado na memória "
                    "desta conversa."
                ),
                "uf":
                    uf_atual,
                "ano":
                    ano_atual,
                "tipo":
                    tipo,
            }

        return {
            "resposta": (
                f"O primeiro estado registrado "
                f"na memória desta conversa "
                f"foi {primeira_uf}."
            ),
            "uf":
                uf_atual,
            "ano":
                ano_atual,
            "tipo":
                tipo,
        }

    if tipo == "maior_desmatamento":

        dado = maior_desmatamento_no_ano(
            interpretacao["ano"]
        )

        return {
            "resposta": (
                f"Em {dado['ano']}, o estado com maior "
                f"área desmatada foi {dado['uf']}, "
                f"com {dado['area_km2']:.2f} km²."
            ),
            "uf":
                dado["uf"],
            "ano":
                dado["ano"],
            "tipo":
                tipo,
        }

    if tipo in {
        "uf_ano",
        "troca_uf_contextual",
        "retorno_uf_contextual",
        "ano_contextual",
        "ano_anterior",
    }:

        dado = desmatamento_uf_ano(
            interpretacao["uf"],
            interpretacao["ano"],
        )

        return {
            "resposta": (
                f"Em {dado['ano']}, {dado['uf']} "
                f"registrou {dado['area_km2']:.2f} km² "
                f"de área desmatada."
            ),
            "uf":
                dado["uf"],
            "ano":
                dado["ano"],
            "tipo":
                tipo,
        }

    if tipo in {
        "comparacao",
        "comparacao_contextual",
        "comparacao_com_ano_contextual",
    }:

        resposta = gerar_fato_comparacao(
            interpretacao["uf"],
            interpretacao["ano_inicial"],
            interpretacao["ano_final"],
        )

        return {
            "resposta":
                resposta,
            "uf":
                interpretacao["uf"],
            "ano":
                interpretacao["ano_final"],
            "tipo":
                tipo,
        }

    return {
        "resposta": (
            "Ainda não consegui identificar "
            "uma consulta PRODES válida "
            "nessa pergunta."
        ),
        "uf":
            uf_atual,
        "ano":
            ano_atual,
        "tipo":
            "nao_identificado",
    }