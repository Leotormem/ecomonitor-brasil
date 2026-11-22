import json
import re
from pathlib import Path
from uuid import uuid4


ROOT_DIR = Path(__file__).resolve().parents[2]

CONVERSAS_DIR = (
    ROOT_DIR
    / "data"
    / "conversas"
)

PADRAO_ID = re.compile(
    r"^[0-9a-f]{32}$"
)


def garantir_diretorio():
    CONVERSAS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )


def validar_id_conversa(
    conversa_id: str,
):
    if not PADRAO_ID.fullmatch(
        conversa_id
    ):
        raise ValueError(
            "ID de conversa inválido."
        )


def caminho_conversa(
    conversa_id: str,
):
    validar_id_conversa(
        conversa_id
    )

    return (
        CONVERSAS_DIR
        / f"{conversa_id}.json"
    )


def criar_conversa():
    garantir_diretorio()

    conversa_id = uuid4().hex

    dados = {
        "id": conversa_id,
        "mensagens": [],
        "notas": {
            "ufs_citadas": [],
            "uf_atual": None,
            "ano_atual": None,
            "ano_anterior": None,
            "ultimo_tipo_consulta": None,
        },
    }

    caminho = caminho_conversa(
        conversa_id
    )

    with caminho.open(
        "w",
        encoding="utf-8",
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            ensure_ascii=False,
            indent=2,
        )

    return dados


def carregar_conversa(
    conversa_id: str,
):
    garantir_diretorio()

    caminho = caminho_conversa(
        conversa_id
    )

    if not caminho.exists():
        raise FileNotFoundError(
            "Conversa não encontrada."
        )

    with caminho.open(
        "r",
        encoding="utf-8",
    ) as arquivo:

        conversa = json.load(
            arquivo
        )

    conversa.setdefault(
        "mensagens",
        [],
    )

    conversa.setdefault(
        "notas",
        {},
    )

    conversa["notas"].setdefault(
        "ufs_citadas",
        [],
    )

    conversa["notas"].setdefault(
        "uf_atual",
        None,
    )

    conversa["notas"].setdefault(
        "ano_atual",
        None,
    )

    conversa["notas"].setdefault(
        "ano_anterior",
        None,
    )

    conversa["notas"].setdefault(
        "ultimo_tipo_consulta",
        None,
    )

    return conversa


def salvar_conversa(
    dados: dict,
):
    garantir_diretorio()

    conversa_id = dados[
        "id"
    ]

    caminho = caminho_conversa(
        conversa_id
    )

    with caminho.open(
        "w",
        encoding="utf-8",
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            ensure_ascii=False,
            indent=2,
        )


def adicionar_mensagem(
    conversa_id: str,
    papel: str,
    conteudo: str,
):
    conversa = carregar_conversa(
        conversa_id
    )

    conversa[
        "mensagens"
    ].append(
        {
            "role": papel,
            "content": conteudo,
        }
    )

    salvar_conversa(
        conversa
    )

    return conversa


def atualizar_notas(
    conversa_id: str,
    uf: str | None = None,
    ano: int | None = None,
    tipo_consulta: str | None = None,
):
    conversa = carregar_conversa(
        conversa_id
    )

    notas = conversa[
        "notas"
    ]

    if uf is not None:

        notas[
            "uf_atual"
        ] = uf

        if (
            uf
            not in notas["ufs_citadas"]
        ):
            notas[
                "ufs_citadas"
            ].append(
                uf
            )

    if ano is not None:

        if (
            notas.get(
                "ano_atual"
            )
            is not None
            and notas[
                "ano_atual"
            ] != ano
        ):
            notas[
                "ano_anterior"
            ] = notas[
                "ano_atual"
            ]

        notas[
            "ano_atual"
        ] = ano

    if tipo_consulta is not None:

        notas[
            "ultimo_tipo_consulta"
        ] = tipo_consulta

    salvar_conversa(
        conversa
    )

    return conversa


def apagar_conversa(
    conversa_id: str,
):
    caminho = caminho_conversa(
        conversa_id
    )

    if not caminho.exists():
        raise FileNotFoundError(
            "Conversa não encontrada."
        )

    caminho.unlink()