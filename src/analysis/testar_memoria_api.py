import requests


API_URL = "http://127.0.0.1:8000"

PERGUNTAS = [
    "Qual estado teve maior desmatamento em 2025?",
    "E no ano anterior?",
    "Quanto ele caiu?",
    "E o Acre?",
    "E em 2024?",
    "Quanto ele mudou?",
    "Volte para o Pará.",
    "E em 2023?",
    "Compare com 2025.",
    "Qual foi o primeiro estado que eu perguntei?",
]


def criar_conversa():
    resposta = requests.post(
        f"{API_URL}/conversas",
        timeout=10,
    )

    resposta.raise_for_status()

    return resposta.json()["id"]


def enviar_pergunta(
    conversa_id: str,
    texto: str,
):
    resposta = requests.post(
        (
            f"{API_URL}/conversas/"
            f"{conversa_id}/mensagens"
        ),
        json={
            "texto": texto,
        },
        timeout=30,
    )

    resposta.raise_for_status()

    return resposta.json()


def consultar_conversa(
    conversa_id: str,
):
    resposta = requests.get(
        (
            f"{API_URL}/conversas/"
            f"{conversa_id}"
        ),
        timeout=10,
    )

    resposta.raise_for_status()

    return resposta.json()


def apagar_conversa(
    conversa_id: str,
):
    resposta = requests.delete(
        (
            f"{API_URL}/conversas/"
            f"{conversa_id}"
        ),
        timeout=10,
    )

    if resposta.status_code != 204:
        resposta.raise_for_status()


print("Criando conversa...")

conversa_id = criar_conversa()

print(
    f"Conversa criada: {conversa_id}"
)


try:

    for numero, pergunta in enumerate(
        PERGUNTAS,
        start=1,
    ):

        resultado = enviar_pergunta(
            conversa_id,
            pergunta,
        )

        print(
            "\n=================================="
        )

        print(
            f"PERGUNTA {numero}:"
        )

        print(
            pergunta
        )

        print(
            f"\nRESPOSTA {numero}:"
        )

        print(
            resultado["resposta"]
        )

        print(
            "\nNOTAS:"
        )

        print(
            resultado["notas"]
        )

    conversa_final = consultar_conversa(
        conversa_id
    )

    print(
        "\n=================================="
    )

    print(
        "RESULTADO FINAL"
    )

    print(
        "=================================="
    )

    print(
        f"Mensagens armazenadas: "
        f"{len(conversa_final['mensagens'])}"
    )

    print(
        "UFs citadas:"
    )

    print(
        conversa_final[
            "notas"
        ][
            "ufs_citadas"
        ]
    )

    print(
        "\nÚltima resposta:"
    )

    print(
        conversa_final[
            "mensagens"
        ][-1]["content"]
    )

finally:

    apagar_conversa(
        conversa_id
    )

    print(
        "\nConversa de teste apagada."
    )