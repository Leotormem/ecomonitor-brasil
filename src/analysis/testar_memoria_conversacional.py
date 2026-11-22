from src.analysis.memoria_conversacional import (
    apagar_conversa,
    atualizar_notas,
    carregar_conversa,
    criar_conversa,
)


print("Criando conversa...")

conversa = criar_conversa()

conversa_id = conversa["id"]

print(
    f"Conversa criada: "
    f"{conversa_id}"
)


print("\nAtualizando notas...")

atualizar_notas(
    conversa_id,
    uf="Pará",
    ano=2025,
    tipo_consulta="maior_desmatamento",
)


print("\nCarregando conversa...")

conversa_atualizada = carregar_conversa(
    conversa_id
)

print(
    conversa_atualizada
)


print("\nApagando conversa...")

apagar_conversa(
    conversa_id
)

print(
    "Conversa apagada com sucesso."
)