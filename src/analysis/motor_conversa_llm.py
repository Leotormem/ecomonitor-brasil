from pathlib import Path

from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
)


ROOT_DIR = Path(__file__).resolve().parents[2]

MODELO = "Qwen/Qwen2.5-1.5B-Instruct"


_tokenizer = None
_modelo = None


def carregar_motor_conversa():
    global _tokenizer
    global _modelo

    if (
        _tokenizer is not None
        and _modelo is not None
    ):
        return

    print(
        "[CONVERSA LLM] Carregando tokenizer..."
    )

    _tokenizer = AutoTokenizer.from_pretrained(
        MODELO,
        local_files_only=True,
    )

    print(
        "[CONVERSA LLM] Carregando modelo..."
    )

    _modelo = AutoModelForCausalLM.from_pretrained(
        MODELO,
        local_files_only=True,
    )

    _modelo.eval()

    print(
        "[CONVERSA LLM] Modelo carregado."
    )


def gerar_resposta_conversacional(
    pergunta: str,
    fato: str,
    notas: dict,
):
    carregar_motor_conversa()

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

    contexto = (
        "Você é o assistente ambiental do "
        "EcoMonitor Brasil.\n\n"
        "Responda em português do Brasil, "
        "de forma curta e natural.\n\n"
        "REGRAS IMPORTANTES:\n"
        "- Use somente o fato fornecido.\n"
        "- Não invente dados.\n"
        "- Não altere números.\n"
        "- Não altere anos.\n"
        "- Não altere nomes de estados.\n"
        "- Não faça cálculos adicionais.\n"
        "- Não diga que é um modelo de IA.\n"
        "- Não explique o processo interno.\n\n"
        f"Estados já citados: "
        f"{', '.join(ufs_citadas) if ufs_citadas else 'nenhum'}\n"
        f"Estado atual: {uf_atual}\n"
        f"Ano atual: {ano_atual}\n"
        f"Ano anterior: {ano_anterior}\n\n"
        f"Pergunta do usuário:\n"
        f"{pergunta}\n\n"
        f"Fato calculado pelo sistema:\n"
        f"{fato}\n\n"
        "Responda ao usuário usando apenas "
        "essas informações."
    )

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você responde perguntas "
                "ambientais usando fatos "
                "calculados pelo sistema."
            ),
        },
        {
            "role": "user",
            "content": contexto,
        },
    ]

    texto_prompt = (
        _tokenizer.apply_chat_template(
            mensagens,
            tokenize=False,
            add_generation_prompt=True,
        )
    )

    entradas = _tokenizer(
        texto_prompt,
        return_tensors="pt",
    )

    saida = _modelo.generate(
        **entradas,
        max_new_tokens=100,
        do_sample=False,
    )

    novos_tokens = saida[
        0,
        entradas["input_ids"].shape[1]:
    ]

    resposta = _tokenizer.decode(
        novos_tokens,
        skip_special_tokens=True,
    )

    return resposta.strip()


if __name__ == "__main__":

    pergunta = (
        "Quanto ele mudou?"
    )

    fato = (
        "Em Acre, entre 2024 e 2025, "
        "houve redução de 125.00 km². "
        "A variação foi de -27.84%."
    )

    notas = {
        "ufs_citadas": [
            "Pará",
            "Acre",
        ],
        "uf_atual":
            "Acre",
        "ano_atual":
            2025,
        "ano_anterior":
            2024,
        "ultimo_tipo_consulta":
            "comparacao_contextual",
    }

    resposta = gerar_resposta_conversacional(
        pergunta,
        fato,
        notas,
    )

    print(
        "\nRESPOSTA DO MODELO:\n"
    )

    print(
        resposta
    )