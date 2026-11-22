import os
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

import pandas as pd
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field, field_validator

from src.analysis.conversa_prodes import responder_pergunta
from src.analysis.memoria_conversacional import (
    adicionar_mensagem,
    apagar_conversa,
    atualizar_notas,
    carregar_conversa,
    criar_conversa,
)


# =========================================================
# AMBIENTE DE EXECUÇÃO
# =========================================================

EM_RENDER = (
    os.getenv(
        "RENDER",
        "",
    ).lower()
    == "true"
)


# =========================================================
# IMPORTAÇÃO DOS MODELOS LOCAIS
# =========================================================

if not EM_RENDER:

    from src.analysis.analisador_llm import (
        carregar_modelo,
        classificar_texto,
    )

    from src.analysis.motor_conversa_llm import (
        gerar_resposta_conversacional,
    )

else:

    carregar_modelo = None
    classificar_texto = None
    gerar_resposta_conversacional = None


# =========================================================
# CAMINHOS
# =========================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

PRODES_PATH = (
    ROOT_DIR
    / "data"
    / "processed"
    / "desmatamento_prodes.csv"
)

NOTICIAS_PATH = (
    ROOT_DIR
    / "data"
    / "processed"
    / "noticias_inpe.csv"
)

REGISTROS_PATH = (
    ROOT_DIR
    / "data"
    / "processed"
    / "registros_ambientais.csv"
)


# =========================================================
# CONFIGURAÇÃO DE TIMEOUT
# =========================================================

LLM_TIMEOUT_SECONDS = float(
    os.getenv(
        "LLM_TIMEOUT_SECONDS",
        "30",
    )
)


# =========================================================
# MOTOR LLM
# =========================================================

MOTORES = {}


@asynccontextmanager
async def lifespan(_: FastAPI):

    if EM_RENDER:

        MOTORES["analise"] = None

        print(
            "[LLM] Execução no Render detectada."
        )

        print(
            "[LLM] Modelos locais desativados "
            "no ambiente de produção."
        )

    else:

        try:

            MOTORES["analise"] = (
                carregar_modelo()
            )

            print(
                "[LLM] Modelo mDeBERTa "
                "carregado com sucesso."
            )

        except Exception as erro:

            MOTORES["analise"] = None

            print(
                "[LLM] Modelo não carregado:",
                erro,
            )

    yield

    MOTORES.clear()


# =========================================================
# CONFIGURAÇÃO DA API
# =========================================================

app = FastAPI(
    title="EcoMonitor Brasil API",
    description=(
        "API para consulta, envio, análise "
        "e memória conversacional de dados "
        "ambientais utilizados pela plataforma "
        "EcoMonitor Brasil."
    ),
    version="1.6.0",
    lifespan=lifespan,
)


# =========================================================
# MODELO DO POST — REGISTRO AMBIENTAL
# =========================================================

class RegistroAmbiental(BaseModel):

    localidade: str = Field(
        ...,
        min_length=2,
        description=(
            "Nome da localidade do registro."
        ),
        examples=[
            "Cuiabá - MT"
        ],
    )

    indicador: str = Field(
        ...,
        min_length=2,
        description=(
            "Indicador ambiental registrado."
        ),
        examples=[
            "Temperatura Máxima"
        ],
    )

    valor: float = Field(
        ...,
        description=(
            "Valor numérico do indicador."
        ),
        examples=[
            35.8
        ],
    )

    unidade: str = Field(
        ...,
        min_length=1,
        description=(
            "Unidade de medida do indicador."
        ),
        examples=[
            "°C"
        ],
    )

    fonte: str = Field(
        default="Usuário",
        description=(
            "Fonte do dado informado."
        ),
        examples=[
            "Coleta manual"
        ],
    )


# =========================================================
# MODELOS — ANÁLISE COM LLM
# =========================================================

CategoriaAmbiental = Literal[
    "queimada",
    "desmatamento",
    "clima",
    "biodiversidade",
    "poluicao",
    "monitoramento_ambiental",
]


class PedidoAnalise(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        json_schema_extra={
            "examples": [
                {
                    "texto": (
                        "Satélites registram "
                        "aumento da área desmatada "
                        "em região da Amazônia."
                    ),
                    "tipo_analise":
                        "classificacao",
                }
            ]
        },
    )

    texto: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description=(
            "Texto ambiental que será "
            "classificado pelo modelo local."
        ),
    )

    tipo_analise: Literal[
        "classificacao"
    ] = "classificacao"

    @field_validator(
        "texto"
    )
    @classmethod
    def validar_texto(
        cls,
        valor: str,
    ):

        if not valor.strip():

            raise ValueError(
                "O texto não pode estar vazio."
            )

        if len(
            valor.strip()
        ) < 15:

            raise ValueError(
                "O texto deve possuir pelo menos "
                "15 caracteres."
            )

        return valor.strip()


class ResultadoAnalise(BaseModel):

    tipo_analise: Literal[
        "classificacao"
    ]

    texto: str

    categoria_sugerida: (
        CategoriaAmbiental | None
    )

    confianca: float = Field(
        ...,
        ge=0,
        le=1,
    )

    pistas: list[str]

    motor: str


# =========================================================
# MODELO — MENSAGEM DA CONVERSA
# =========================================================

class PedidoMensagem(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        json_schema_extra={
            "examples": [
                {
                    "texto": (
                        "Qual estado teve maior "
                        "desmatamento em 2025?"
                    )
                }
            ]
        },
    )

    texto: str = Field(
        ...,
        min_length=3,
        max_length=1000,
        description=(
            "Mensagem enviada pelo usuário "
            "para a conversa."
        ),
    )


# =========================================================
# ROTA INICIAL
# =========================================================

@app.get(
    "/",
    summary="Verificar funcionamento da API",
)
def inicio():

    return {
        "aplicacao":
            "EcoMonitor Brasil API",

        "status":
            "online",

        "versao":
            "1.6.0",

        "llm_local_disponivel":
            not EM_RENDER,

        "memoria_conversacional":
            True,
    }


# =========================================================
# GET — PRODES
# =========================================================

@app.get(
    "/prodes",
    summary="Consultar dados de desmatamento PRODES",
)
def consultar_prodes(
    uf: str | None = None,
    ano: int | None = None,
):

    if not PRODES_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail=(
                "Arquivo de dados PRODES "
                "não encontrado."
            ),
        )

    df = pd.read_csv(
        PRODES_PATH
    )

    if uf:

        df = df[
            df["UF"]
            .astype(str)
            .str.lower()
            == uf.lower()
        ]

    if ano is not None:

        df = df[
            df["Ano"]
            == ano
        ]

    if df.empty:

        raise HTTPException(
            status_code=404,
            detail=(
                "Nenhum registro encontrado "
                "para os filtros informados."
            ),
        )

    return {
        "total_registros":
            len(df),

        "dados":
            df.to_dict(
                orient="records"
            ),
    }


# =========================================================
# GET — NOTÍCIAS
# =========================================================

@app.get(
    "/noticias",
    summary="Consultar notícias ambientais do INPE",
)
def consultar_noticias():

    if not NOTICIAS_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail=(
                "Arquivo de notícias "
                "não encontrado."
            ),
        )

    df = pd.read_csv(
        NOTICIAS_PATH
    )

    return {
        "total_noticias":
            len(df),

        "dados":
            df[
                [
                    "titulo",
                    "url",
                ]
            ].to_dict(
                orient="records"
            ),
    }


# =========================================================
# POST — REGISTROS
# =========================================================

@app.post(
    "/registros",
    status_code=201,
    summary="Enviar novo registro ambiental",
)
def criar_registro(
    registro: RegistroAmbiental
):

    novo_registro = pd.DataFrame(
        [
            {
                "localidade":
                    registro.localidade,

                "indicador":
                    registro.indicador,

                "valor":
                    registro.valor,

                "unidade":
                    registro.unidade,

                "fonte":
                    registro.fonte,
            }
        ]
    )

    if REGISTROS_PATH.exists():

        df_existente = pd.read_csv(
            REGISTROS_PATH
        )

        df_final = pd.concat(
            [
                df_existente,
                novo_registro,
            ],
            ignore_index=True,
        )

    else:

        df_final = novo_registro

    df_final.to_csv(
        REGISTROS_PATH,
        index=False,
        encoding="utf-8-sig",
    )

    return {
        "mensagem": (
            "Registro ambiental "
            "criado com sucesso."
        ),

        "registro":
            registro.model_dump(),
    }


# =========================================================
# GET — REGISTROS
# =========================================================

@app.get(
    "/registros",
    summary="Consultar registros ambientais enviados",
)
def consultar_registros():

    if not REGISTROS_PATH.exists():

        return {
            "total_registros": 0,
            "dados": [],
        }

    df = pd.read_csv(
        REGISTROS_PATH
    )

    return {
        "total_registros":
            len(df),

        "dados":
            df.to_dict(
                orient="records"
            ),
    }


# =========================================================
# POST — PROCESSAR TEXTO
# =========================================================

@app.post(
    "/processar_texto",
    response_model=ResultadoAnalise,
    summary="Classificar texto ambiental com IA local",
)
def processar_texto(
    pedido: PedidoAnalise
):

    classificador = MOTORES.get(
        "analise"
    )

    if classificador is None:

        raise HTTPException(
            status_code=503,
            detail=(
                "Modelo de análise indisponível "
                "neste ambiente. "
                "O processamento com mDeBERTa "
                "deve ser executado localmente."
            ),
        )

    executor = ThreadPoolExecutor(
        max_workers=1
    )

    try:

        futuro = executor.submit(
            classificar_texto,
            classificador,
            pedido.texto,
        )

        resultado = futuro.result(
            timeout=LLM_TIMEOUT_SECONDS
        )

    except TimeoutError:

        raise HTTPException(
            status_code=504,
            detail=(
                "O processamento do modelo "
                f"excedeu o limite de "
                f"{LLM_TIMEOUT_SECONDS} segundos."
            ),
        )

    except Exception as erro:

        print(
            "[LLM] Erro durante classificação:",
            erro,
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Erro interno durante "
                "o processamento do texto."
            ),
        )

    finally:

        executor.shutdown(
            wait=False,
            cancel_futures=True,
        )

    return ResultadoAnalise(
        tipo_analise=
            pedido.tipo_analise,

        texto=
            pedido.texto,

        categoria_sugerida=
            resultado[
                "categoria_sugerida"
            ],

        confianca=
            resultado[
                "confianca"
            ],

        pistas=
            resultado[
                "pistas"
            ],

        motor=
            resultado[
                "motor"
            ],
    )


# =========================================================
# POST — CRIAR CONVERSA
# =========================================================

@app.post(
    "/conversas",
    status_code=201,
    summary="Criar nova conversa",
)
def nova_conversa():

    conversa = criar_conversa()

    return conversa


# =========================================================
# GET — CONSULTAR CONVERSA
# =========================================================

@app.get(
    "/conversas/{conversa_id}",
    summary="Consultar conversa",
)
def consultar_conversa(
    conversa_id: str,
):

    try:

        return carregar_conversa(
            conversa_id
        )

    except ValueError:

        raise HTTPException(
            status_code=422,
            detail=(
                "ID de conversa inválido."
            ),
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail=(
                "Conversa não encontrada."
            ),
        )


# =========================================================
# POST — MENSAGEM COM MEMÓRIA + LLM
# =========================================================

@app.post(
    "/conversas/{conversa_id}/mensagens",
    status_code=201,
    summary="Enviar mensagem para a conversa",
    description=(
        "Processa perguntas sobre dados PRODES, "
        "mantém o contexto através da memória "
        "e utiliza um modelo local para gerar "
        "a resposta conversacional."
    ),
)
def enviar_mensagem(
    conversa_id: str,
    pedido: PedidoMensagem,
):

    try:

        conversa = carregar_conversa(
            conversa_id
        )

        # =================================================
        # SALVA PERGUNTA DO USUÁRIO
        # =================================================

        adicionar_mensagem(
            conversa_id,
            "user",
            pedido.texto,
        )

        # =================================================
        # PYTHON / PANDAS CALCULA O FATO
        # =================================================

        resultado = responder_pergunta(
            pedido.texto,
            notas=conversa[
                "notas"
            ],
        )

        fato_calculado = resultado[
            "resposta"
        ]

        # =================================================
        # ATUALIZA A MEMÓRIA ESTRUTURADA
        # =================================================

        atualizar_notas(
            conversa_id,
            uf=resultado.get(
                "uf"
            ),
            ano=resultado.get(
                "ano"
            ),
            tipo_consulta=resultado.get(
                "tipo"
            ),
        )

        conversa_com_notas = (
            carregar_conversa(
                conversa_id
            )
        )

        # =================================================
        # LLM GERA A RESPOSTA CONVERSACIONAL
        # =================================================

        resposta_final = fato_calculado

        motor_conversa = (
            "python-fallback"
        )

        if (
            not EM_RENDER
            and
            gerar_resposta_conversacional
            is not None
        ):

            try:

                resposta_final = (
                    gerar_resposta_conversacional(
                        pergunta=
                            pedido.texto,

                        fato=
                            fato_calculado,

                        notas=
                            conversa_com_notas[
                                "notas"
                            ],
                    )
                )

                motor_conversa = (
                    "Qwen2.5-1.5B-Instruct-local"
                )

            except Exception as erro_llm:

                print(
                    "[CONVERSA LLM] "
                    "Falha no modelo. "
                    "Usando resposta factual:",
                    erro_llm,
                )

                resposta_final = (
                    fato_calculado
                )

                motor_conversa = (
                    "python-fallback"
                )

        # =================================================
        # SALVA RESPOSTA FINAL
        # =================================================

        adicionar_mensagem(
            conversa_id,
            "assistant",
            resposta_final,
        )

        conversa_atualizada = (
            carregar_conversa(
                conversa_id
            )
        )

    except ValueError as erro:

        raise HTTPException(
            status_code=422,
            detail=str(
                erro
            ),
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail=(
                "Conversa ou arquivo "
                "de dados não encontrado."
            ),
        )

    except Exception as erro:

        print(
            "[CONVERSA] Erro:",
            erro,
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Erro interno durante "
                "o processamento da conversa."
            ),
        )

    return {
        "id":
            conversa_atualizada[
                "id"
            ],

        "resposta":
            resposta_final,

        "fato_calculado":
            fato_calculado,

        "motor_conversa":
            motor_conversa,

        "mensagens":
            conversa_atualizada[
                "mensagens"
            ],

        "notas":
            conversa_atualizada[
                "notas"
            ],
    }


# =========================================================
# DELETE — APAGAR CONVERSA
# =========================================================

@app.delete(
    "/conversas/{conversa_id}",
    status_code=204,
    summary="Apagar conversa",
)
def excluir_conversa(
    conversa_id: str,
):

    try:

        apagar_conversa(
            conversa_id
        )

    except ValueError:

        raise HTTPException(
            status_code=422,
            detail=(
                "ID de conversa inválido."
            ),
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail=(
                "Conversa não encontrada."
            ),
        )

    return Response(
        status_code=204
    )