# Data Summary Report — EcoMonitor Brasil

## Visão Geral

O EcoMonitor Brasil utiliza diferentes tipos de dados ambientais para construir uma solução integrada de Ciência de Dados.

O projeto reúne:

- dados climáticos;
- notícias ambientais;
- dados históricos de desmatamento;
- registros enviados pelo usuário;
- banco de avaliação de modelos;
- histórico e notas de memória conversacional.

As tecnologias utilizadas incluem:

- APIs;
- Requests;
- BeautifulSoup;
- Selenium;
- Pandas;
- FastAPI;
- Streamlit;
- Transformers;
- modelos de linguagem locais.

---

## 1. Fontes de Dados

| Fonte | Tipo | Método | Uso |
|---|---|---|---|
| Open-Meteo | API | Requests | Dados climáticos |
| INPE | Web | BeautifulSoup | Notícias |
| PRODES | Página dinâmica | Selenium | Desmatamento |
| Usuário | API | FastAPI | Registros |
| Usuário | CSV | Streamlit | Dados complementares |
| Conversa | JSON | FastAPI | Memória |

---

## 2. Open-Meteo

Dados:

- temperatura máxima;
- temperatura mínima;
- precipitação.

Fluxo:

```text
Open-Meteo
   ↓
Requests
   ↓
JSON
   ↓
Pandas
   ↓
Streamlit
```

---

## 3. INPE

Dados principais:

- título;
- URL.

Arquivo:

`data/processed/noticias_inpe.csv`

Uso:

- Radar Ambiental;
- contagem;
- análise textual;
- nuvem de palavras.

---

## 4. PRODES / TerraBrasilis

O PRODES é a principal fonte utilizada na etapa conversacional.

Campos:

| Campo | Descrição |
|---|---|
| UF | Unidade federativa |
| Ano | Ano de referência |
| Area_km2 | Área desmatada |

Arquivo:

`data/processed/desmatamento_prodes.csv`

---

## 5. Selenium

O TerraBrasilis possui conteúdo carregado via JavaScript.

O processo utilizado é:

```text
TerraBrasilis
      ↓
Selenium
      ↓
HTML renderizado
      ↓
BeautifulSoup
      ↓
Pandas
      ↓
CSV
```

---

## 6. Snapshot

Arquivo:

`data/raw/terrabrasilis_prodes_renderizado.html`

Uso:

- rastreabilidade;
- depuração;
- conferência.

---

## 7. Tratamento PRODES

São realizadas operações de:

- identificação de UF;
- limpeza;
- conversão de ano;
- remoção de unidade;
- conversão de número brasileiro;
- criação de `Area_km2`.

---

## 8. Validação PRODES

São verificadas:

- presença de registros;
- UFs esperadas;
- linhas anuais;
- conversão numérica;
- quantidade de dados.

A coleta utilizada possui aproximadamente:

- 342 registros;
- 9 UFs.

---

## 9. Uso dos Dados PRODES

Os dados são utilizados em:

- página Desmatamento PRODES;
- `GET /prodes`;
- memória conversacional;
- cálculos da Conversa Ambiental.

Consultas possíveis:

- maior área desmatada;
- valor de uma UF em determinado ano;
- comparação de anos;
- diferença absoluta;
- variação percentual.

---

## 10. Registros Ambientais

Arquivo:

`data/processed/registros_ambientais.csv`

Campos:

- localidade;
- indicador;
- valor;
- unidade;
- fonte.

Entrada:

`POST /registros`

Consulta:

`GET /registros`

---

## 11. Validação

Pydantic valida:

- estrutura;
- campos;
- tipos;
- tamanhos.

---

## 12. Banco de Provas de IA

Arquivo:

`data/analisador/banco_de_provas.csv`

Contém:

- 30 exemplos;
- 6 categorias;
- 5 exemplos por categoria.

Categorias:

- queimada;
- desmatamento;
- clima;
- biodiversidade;
- poluicao;
- monitoramento_ambiental.

---

## 13. Resultados mDeBERTa

Arquivo:

`data/analisador/resultado_mdeberta.csv`

Resultado:

- 24/30;
- 80% de acurácia;
- 3,58 segundos por texto;
- 4,01 segundos de carregamento.

---

## 14. Resultados Qwen na Classificação

Arquivo:

`data/analisador/resultado_qwen.csv`

Resultado:

- 12/30;
- 40% de acurácia;
- 6,39 segundos por texto;
- 5,58 segundos de carregamento.

O Qwen não foi escolhido para a tarefa de classificação.

---

## 15. Uso do Qwen no TP5

Apesar do desempenho inferior na classificação zero-shot, o Qwen2.5-1.5B-Instruct foi utilizado no TP5 em uma tarefa diferente:

**geração de resposta conversacional baseada em fatos já calculados.**

Nesse cenário, o modelo não precisa identificar sozinho a categoria ou calcular valores.

Ele recebe um fato estruturado e apenas produz uma resposta natural.

---

## 16. Separação entre Cálculo e Linguagem

A aplicação separa:

### Python/Pandas

Responsável por:

- ler o PRODES;
- filtrar;
- calcular;
- comparar;
- produzir o fato.

### Memória

Responsável por:

- UF atual;
- ano atual;
- ano anterior;
- estados citados;
- histórico.

### Qwen

Responsável por:

- converter o fato calculado em linguagem natural.

---

## 17. Exemplo de Dado Enviado ao LLM

Pergunta:

`Qual estado teve maior desmatamento em 2025?`

Fato calculado:

`Em 2025, o estado com maior área desmatada foi Pará, com 2064.00 km².`

Motor:

`Qwen2.5-1.5B-Instruct-local`

Resposta:

`O estado que teve maior desmatamento em 2025 foi o Pará, com 2064.00 km².`

---

## 18. Prompt Engineering

O prompt informa ao modelo:

- use somente o fato;
- não invente dados;
- não altere números;
- não altere anos;
- não altere estados;
- responda em português;
- seja objetivo.

Essa abordagem busca reduzir alucinações.

---

## 19. Dados da Memória

Cada conversa contém:

```json
{
  "id": "uuid",
  "mensagens": [],
  "notas": {
    "ufs_citadas": [],
    "uf_atual": null,
    "ano_atual": null,
    "ano_anterior": null,
    "ultimo_tipo_consulta": null
  }
}
```

---

## 20. Armazenamento das Conversas

Diretório:

`data/conversas/`

Características:

- um arquivo por conversa;
- UUID;
- histórico;
- notas;
- exclusão disponível;
- diretório fora do Git.

---

## 21. Teste de 10 Interações

Perguntas:

1. Qual estado teve maior desmatamento em 2025?
2. E no ano anterior?
3. Quanto ele caiu?
4. E o Acre?
5. E em 2024?
6. Quanto ele mudou?
7. Volte para o Pará.
8. E em 2023?
9. Compare com 2025.
10. Qual foi o primeiro estado que eu perguntei?

Resultado:

- 10 perguntas;
- 10 respostas;
- 20 mensagens;
- memória preservada;
- recuperação da primeira UF.

---

## 22. Integração com FastAPI

Endpoints:

- `POST /conversas`
- `GET /conversas/{conversa_id}`
- `POST /conversas/{conversa_id}/mensagens`
- `DELETE /conversas/{conversa_id}`

A rota de mensagens retorna:

- resposta;
- fato calculado;
- motor utilizado;
- histórico;
- notas.

---

## 23. Fallback

Caso o Qwen falhe:

```text
motor_conversa = python-fallback
```

A resposta factual do Python é retornada.

Isso impede que a indisponibilidade do LLM interrompa o acesso aos dados.

---

## 24. Session State

O Streamlit utiliza `st.session_state` para manter:

- ID da conversa;
- histórico visível;
- notas atuais.

---

## 25. Painel da Memória

A página Conversa Ambiental apresenta:

- UF atual;
- ano atual;
- ano anterior;
- UFs citadas;
- estados lembrados;
- último tipo de consulta.

Isso torna visível para o usuário o contexto mantido pelo sistema.

---

## 26. Organização dos Dados

### `data/raw/`

Dados brutos.

### `data/processed/`

Dados processados.

### `data/analisador/`

Banco de provas e resultados dos modelos.

### `data/conversas/`

Memória das conversas.

---

## 27. Qualidade dos Dados

### Open-Meteo

- resposta válida;
- indicadores presentes.

### INPE

- títulos válidos;
- URLs;
- remoção de duplicidades.

### PRODES

- registros válidos;
- UFs;
- anos;
- conversão numérica.

### IA

- banco rotulado previamente;
- resultados registrados.

### Conversas

- UUID;
- separação por conversa;
- notas;
- histórico;
- exclusão.

---

## 28. Produção

O Streamlit está publicado no Streamlit Community Cloud.

A FastAPI está publicada no Render.

Os modelos locais não são executados no Render gratuito por limitação de recursos.

A execução completa da IA é realizada localmente.

---

## 29. Limitações

- dependência de fontes externas;
- HTML sujeito a mudanças;
- Selenium mais pesado;
- CSV limitado para escala;
- armazenamento efêmero no Render;
- modelos locais exigem memória e CPU;
- memória especializada no PRODES;
- perguntas fora dos padrões podem não ser reconhecidas;
- persistência local não é indicada para grande volume.

---

## 30. Ciclo de Ciência de Dados

```text
Problema
   ↓
Coleta
   ↓
API / Scraping / Selenium
   ↓
Preparação
   ↓
Pandas
   ↓
Análise
   ↓
FastAPI
   ↓
Memória
   ↓
LLM
   ↓
Streamlit
   ↓
Insight
```

---

## 31. ESG e ODS

Os dados climáticos se relacionam principalmente ao ODS 13.

Os dados PRODES se relacionam ao ODS 15.

A solução facilita:

- análise histórica;
- comparação;
- consulta;
- interpretação;
- comunicação de resultados.

---

## Conclusão

O EcoMonitor Brasil utiliza diferentes fontes e técnicas de aquisição para construir uma solução ambiental integrada.

Os dados são coletados, tratados e analisados antes de serem apresentados.

No TP5, os dados PRODES passaram também a alimentar uma memória conversacional.

A solução final utiliza Python e Pandas para produzir fatos confiáveis e utiliza Qwen2.5-1.5B-Instruct para transformar esses fatos em respostas naturais.

Dessa forma, o LLM complementa o ciclo de Ciência de Dados sem substituir os cálculos determinísticos realizados sobre os dados reais.