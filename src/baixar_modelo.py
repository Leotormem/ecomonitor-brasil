from transformers import (
    AutoModelForCausalLM,
    AutoModelForSequenceClassification,
    AutoTokenizer,
)


MODELO_MDEBERTA = (
    "MoritzLaurer/"
    "mDeBERTa-v3-base-xnli-multilingual-nli-2mil7"
)

MODELO_QWEN = (
    "Qwen/Qwen2.5-1.5B-Instruct"
)


def baixar_mdeberta():

    print()
    print(
        "========================================"
    )
    print(
        "Baixando mDeBERTa"
    )
    print(
        "========================================"
    )

    print(
        "Baixando tokenizer..."
    )

    AutoTokenizer.from_pretrained(
        MODELO_MDEBERTA
    )

    print(
        "Baixando modelo..."
    )

    AutoModelForSequenceClassification.from_pretrained(
        MODELO_MDEBERTA
    )

    print(
        "mDeBERTa baixado com sucesso."
    )


def baixar_qwen():

    print()
    print(
        "========================================"
    )
    print(
        "Baixando Qwen2.5-1.5B-Instruct"
    )
    print(
        "========================================"
    )

    print(
        "Baixando tokenizer..."
    )

    AutoTokenizer.from_pretrained(
        MODELO_QWEN
    )

    print(
        "Baixando modelo..."
    )

    AutoModelForCausalLM.from_pretrained(
        MODELO_QWEN
    )

    print(
        "Qwen2.5-1.5B-Instruct "
        "baixado com sucesso."
    )


def baixar_modelos():

    baixar_mdeberta()

    baixar_qwen()

    print()
    print(
        "========================================"
    )
    print(
        "DOWNLOAD CONCLUÍDO"
    )
    print(
        "========================================"
    )

    print(
        "Os dois modelos foram armazenados "
        "no cache local do Hugging Face."
    )

    print(
        "Depois do download, o projeto pode "
        "utilizar local_files_only=True."
    )


if __name__ == "__main__":
    baixar_modelos()