from src.analysis.conversa_prodes import (
    responder_pergunta,
)


notas = {
    "ufs_citadas": [],
    "uf_atual": None,
    "ano_atual": None,
    "ano_anterior": None,
    "ultimo_tipo_consulta": None,
}


def aplicar_resultado(
    resultado: dict,
):
    uf = resultado.get(
        "uf"
    )

    ano = resultado.get(
        "ano"
    )

    tipo = resultado.get(
        "tipo"
    )

    if uf is not None:

        notas[
            "uf_atual"
        ] = uf

        if (
            uf
            not in notas[
                "ufs_citadas"
            ]
        ):
            notas[
                "ufs_citadas"
            ].append(
                uf
            )

    if ano is not None:

        if (
            notas[
                "ano_atual"
            ] is not None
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

    notas[
        "ultimo_tipo_consulta"
    ] = tipo


perguntas = [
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

for numero, pergunta in enumerate(
    perguntas,
    start=1,
):

    resultado = responder_pergunta(
        pergunta,
        notas=notas,
    )

    print(
        f"\nPERGUNTA {numero}:"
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

    aplicar_resultado(
        resultado
    )

    print(
        "\nNOTAS:"
    )

    print(
        notas
    )

    print(
        "\n------------------------------"
    )