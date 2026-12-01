import os

import requests
import streamlit as st


# =========================================================
# CONFIGURAÇÃO
# =========================================================

API_BASE_URL = os.getenv(
    "ECOMONITOR_API_URL",
    "http://127.0.0.1:8000",
)


# =========================================================
# TÍTULO
# =========================================================

st.title("💬 Conversa Ambiental")

st.write(
    "Faça perguntas sobre os dados de "
    "desmatamento do PRODES mantendo "
    "o contexto da conversa."
)

st.info(
    "Na execução local, a primeira resposta pode "
    "levar alguns segundos porque o modelo "
    "Qwen2.5-1.5B-Instruct precisa ser carregado "
    "na memória."
)


# =========================================================
# ESTADO DA SESSÃO
# =========================================================

if "conversa_id" not in st.session_state:
    st.session_state.conversa_id = None

if "mensagens_conversa" not in st.session_state:
    st.session_state.mensagens_conversa = []

if "notas_conversa" not in st.session_state:
    st.session_state.notas_conversa = {
        "ufs_citadas": [],
        "uf_atual": None,
        "ano_atual": None,
        "ano_anterior": None,
        "ultimo_tipo_consulta": None,
    }


# =========================================================
# FUNÇÕES DA API
# =========================================================

def criar_conversa():
    resposta = requests.post(
        f"{API_BASE_URL}/conversas",
        timeout=10,
    )

    resposta.raise_for_status()

    return resposta.json()


def enviar_mensagem(
    conversa_id: str,
    texto: str,
):
    resposta = requests.post(
        (
            f"{API_BASE_URL}/conversas/"
            f"{conversa_id}/mensagens"
        ),
        json={
            "texto": texto,
        },
        timeout=120,
    )

    resposta.raise_for_status()

    return resposta.json()


def apagar_conversa(
    conversa_id: str,
):
    resposta = requests.delete(
        (
            f"{API_BASE_URL}/conversas/"
            f"{conversa_id}"
        ),
        timeout=10,
    )

    if resposta.status_code != 204:
        resposta.raise_for_status()


# =========================================================
# CRIAR CONVERSA
# =========================================================

if st.session_state.conversa_id is None:

    try:

        with st.spinner(
            "Iniciando nova conversa..."
        ):

            conversa = criar_conversa()

        st.session_state.conversa_id = (
            conversa["id"]
        )

        st.session_state.notas_conversa = (
            conversa["notas"]
        )

    except requests.RequestException:

        st.error(
            "Não foi possível iniciar a conversa. "
            "Verifique se a FastAPI está rodando."
        )

        st.stop()


# =========================================================
# BOTÕES E EXEMPLOS
# =========================================================

col1, col2 = st.columns(
    [1, 4]
)

with col1:

    if st.button(
        "🗑️ Nova conversa",
        use_container_width=True,
    ):

        try:

            with st.spinner(
                "Criando uma nova conversa..."
            ):

                if st.session_state.conversa_id:

                    apagar_conversa(
                        st.session_state.conversa_id
                    )

                conversa = criar_conversa()

            st.session_state.conversa_id = (
                conversa["id"]
            )

            st.session_state.mensagens_conversa = []

            st.session_state.notas_conversa = (
                conversa["notas"]
            )

            st.rerun()

        except requests.RequestException:

            st.error(
                "Não foi possível reiniciar "
                "a conversa."
            )


with col2:

    st.caption(
        "Exemplos: "
        "\"Qual estado teve maior desmatamento em 2025?\" "
        "• \"E no ano anterior?\" "
        "• \"Quanto ele caiu?\""
    )


st.divider()


# =========================================================
# CONTEXTO DA MEMÓRIA
# =========================================================

st.subheader("🧠 Contexto da memória")

notas = st.session_state.notas_conversa

ufs_citadas = notas.get(
    "ufs_citadas",
    [],
)

uf_atual = notas.get(
    "uf_atual"
)

ano_atual = notas.get(
    "ano_atual"
)

ano_anterior = notas.get(
    "ano_anterior"
)

ultimo_tipo = notas.get(
    "ultimo_tipo_consulta"
)


col_uf, col_ano, col_anterior, col_total = (
    st.columns(4)
)

with col_uf:

    st.metric(
        "UF atual",
        uf_atual
        if uf_atual
        else "Nenhuma",
    )

with col_ano:

    st.metric(
        "Ano atual",
        ano_atual
        if ano_atual
        else "-",
    )

with col_anterior:

    st.metric(
        "Ano anterior",
        ano_anterior
        if ano_anterior
        else "-",
    )

with col_total:

    st.metric(
        "UFs citadas",
        len(
            ufs_citadas
        ),
    )


if ufs_citadas:

    st.caption(
        "Estados lembrados: "
        + ", ".join(
            ufs_citadas
        )
    )

if ultimo_tipo:

    st.caption(
        "Último tipo de consulta: "
        f"{ultimo_tipo}"
    )


st.divider()


# =========================================================
# HISTÓRICO
# =========================================================

for mensagem in (
    st.session_state.mensagens_conversa
):

    papel = mensagem[
        "role"
    ]

    conteudo = mensagem[
        "content"
    ]

    with st.chat_message(
        papel
    ):

        st.write(
            conteudo
        )


# =========================================================
# CAMPO DE MENSAGEM
# =========================================================

pergunta = st.chat_input(
    "Digite sua pergunta sobre os dados PRODES..."
)


# =========================================================
# ENVIO
# =========================================================

if pergunta:

    st.session_state.mensagens_conversa.append(
        {
            "role": "user",
            "content": pergunta,
        }
    )

    with st.chat_message(
        "user"
    ):

        st.write(
            pergunta
        )

    try:

        with st.chat_message(
            "assistant"
        ):

            with st.spinner(
                "Carregando o modelo local e "
                "processando sua pergunta..."
            ):

                resultado = enviar_mensagem(
                    st.session_state.conversa_id,
                    pergunta,
                )

                resposta = resultado[
                    "resposta"
                ]

            st.write(
                resposta
            )

        st.session_state.mensagens_conversa.append(
            {
                "role": "assistant",
                "content": resposta,
            }
        )

        st.session_state.notas_conversa = (
            resultado["notas"]
        )

        st.rerun()

    except requests.Timeout:

        st.error(
            "O processamento demorou mais do que "
            "o esperado. Tente novamente."
        )

    except requests.HTTPError as erro:

        st.error(
            "A API não conseguiu processar "
            "a pergunta."
        )

        st.caption(
            str(
                erro
            )
        )

    except requests.RequestException:

        st.error(
            "Não foi possível conectar à API."
        )