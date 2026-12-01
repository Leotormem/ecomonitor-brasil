# Project Charter — EcoMonitor Brasil

## Nome do Projeto

**EcoMonitor Brasil — Plataforma Inteligente para Monitoramento de Indicadores Ambientais e Sustentabilidade**

---

## Problema de Negócio

Dados ambientais relevantes, como informações climáticas, notícias e dados históricos de desmatamento, estão distribuídos em diferentes fontes públicas.

Essa fragmentação dificulta:

- acesso;
- comparação;
- análise integrada;
- identificação de tendências;
- comunicação dos resultados.

O EcoMonitor Brasil busca centralizar essas informações em uma aplicação interativa capaz de coletar, processar, analisar e apresentar indicadores ambientais.

A solução também utiliza Inteligência Artificial para facilitar a interpretação e a interação com os dados.

---

## Objetivo Geral

Desenvolver uma aplicação de Ciência de Dados capaz de integrar, organizar, analisar e apresentar dados ambientais provenientes de diferentes fontes públicas, utilizando também modelos de linguagem e memória conversacional para facilitar a exploração dos resultados.

---

## Objetivos Específicos

- Integrar fontes públicas.
- Realizar coleta por APIs.
- Utilizar WebScraping.
- Utilizar Selenium.
- Preparar dados com Pandas.
- Armazenar dados estruturados.
- Criar dashboards em Streamlit.
- Integrar dados PRODES.
- Criar API própria com FastAPI.
- Implementar endpoints GET e POST.
- Integrar Streamlit e FastAPI.
- Integrar modelo local de linguagem.
- Utilizar Prompt Engineering.
- Implementar classificação ambiental.
- Implementar memória conversacional.
- Gerar respostas naturais baseadas em fatos calculados.
- Permitir consultas contextuais.
- Demonstrar o ciclo completo de Ciência de Dados.

---

## Pilar ESG

O projeto está relacionado principalmente ao pilar:

**Environmental (E).**

---

## ODS

### ODS 13

Ação Contra a Mudança Global do Clima.

Relaciona-se aos dados meteorológicos utilizados pela aplicação.

### ODS 15

Vida Terrestre.

Relaciona-se principalmente aos dados históricos de desmatamento PRODES.

---

## Público-Alvo

- gestores públicos;
- organizações ambientais;
- empresas interessadas em ESG;
- pesquisadores;
- instituições acadêmicas;
- estudantes;
- profissionais de dados;
- cidadãos interessados em sustentabilidade.

---

## Escopo

O projeto contempla:

- Python;
- Streamlit;
- Pandas;
- APIs;
- WebScraping;
- Selenium;
- FastAPI;
- Pydantic;
- modelos locais;
- Prompt Engineering;
- memória conversacional;
- dashboards;
- deploy;
- Git e GitHub;
- documentação TDSP.

---

## Fontes de Dados

### Open-Meteo

Fornece dados climáticos.

### INPE

Fornece notícias ambientais.

### TerraBrasilis / PRODES

Fornece dados históricos de desmatamento.

Principais campos:

- UF;
- Ano;
- Area_km2.

---

## Ciclo de Ciência de Dados

O projeto aplica:

1. entendimento do problema;
2. identificação das fontes;
3. coleta;
4. limpeza;
5. transformação;
6. análise;
7. modelagem;
8. IA;
9. avaliação;
10. implantação;
11. apresentação.

---

## Arquitetura

A aplicação é multipáginas.

Páginas:

- Início;
- Dashboard Climático;
- Radar Ambiental;
- Desmatamento PRODES;
- Conversa Ambiental;
- API EcoMonitor;
- Base de Dados;
- Sobre.

---

## Inteligência Artificial — TP4

Foi implementada classificação temática de textos ambientais.

Modelo principal:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

O modelo foi escolhido após comparação com Qwen2.5-1.5B-Instruct.

O mDeBERTa obteve:

- 24/30;
- 80% de acurácia.

---

## Memória Conversacional — TP5

No TP5 foi escolhida a opção de memória conversacional.

A memória mantém:

- histórico;
- UFs citadas;
- UF atual;
- ano atual;
- ano anterior;
- último tipo de consulta.

As conversas são identificadas por UUID.

---

## Estratégia de Memória

Foi utilizada memória baseada em notas estruturadas.

Essa estratégia mantém informações importantes sem depender exclusivamente do envio de todo o histórico a cada pergunta.

A memória permite compreender referências como:

- `E no ano anterior?`
- `Quanto ele caiu?`
- `E o Acre?`
- `Compare com 2025.`

---

## Integração entre Dados e LLM

A estratégia final segue o princípio:

**o painel calcula; o modelo conversa.**

A aplicação não utiliza o modelo para calcular os valores ambientais.

Python e Pandas realizam os cálculos diretamente sobre os dados PRODES.

O resultado factual é enviado ao modelo:

`Qwen/Qwen2.5-1.5B-Instruct`

que gera uma resposta natural.

Fluxo:

```text
Dados PRODES
     ↓
Python / Pandas
     ↓
Fato calculado
     ↓
Memória contextual
     ↓
Qwen2.5-1.5B-Instruct
     ↓
Resposta ao usuário
```

---

## Prompt Engineering

O prompt utilizado na conversa orienta o modelo a:

- utilizar somente os fatos fornecidos;
- não inventar valores;
- não alterar números;
- não alterar anos;
- não alterar estados;
- responder em português;
- ser objetivo;
- não explicar detalhes internos do sistema.

---

## Exemplo

Fato calculado:

`Em 2025, o estado com maior área desmatada foi Pará, com 2064.00 km².`

O modelo recebe esse fato e pode responder:

`O estado que teve maior desmatamento em 2025 foi o Pará, com 2064.00 km².`

A API informa também:

`motor_conversa = Qwen2.5-1.5B-Instruct-local`

---

## Robustez

Caso o Qwen apresente falha, o sistema utiliza:

`python-fallback`

Nesse cenário, a resposta factual calculada pelo Python é retornada diretamente.

Assim, uma falha no modelo generativo não interrompe a consulta aos dados.

---

## Teste de 10 Interações

A memória foi testada através de uma sequência de 10 perguntas.

O teste verificou:

- troca de ano;
- troca de estado;
- comparação temporal;
- recuperação de entidades anteriores;
- referência contextual;
- retorno ao primeiro estado citado.

Resultado:

- 10 perguntas;
- 10 respostas;
- 20 mensagens;
- contexto mantido até o final.

---

## Persistência

Conversas:

`data/conversas/`

O diretório está no `.gitignore`.

Cada conversa:

- possui UUID;
- possui histórico próprio;
- pode ser consultada;
- pode ser apagada.

---

## FastAPI

Principais endpoints:

- `GET /`
- `GET /prodes`
- `GET /noticias`
- `GET /registros`
- `POST /registros`
- `POST /processar_texto`
- `POST /conversas`
- `GET /conversas/{conversa_id}`
- `POST /conversas/{conversa_id}/mensagens`
- `DELETE /conversas/{conversa_id}`

---

## Dashboard Final

O dashboard final reúne:

- dados climáticos;
- notícias;
- desmatamento;
- métricas;
- visualizações;
- API;
- classificação ambiental;
- memória conversacional;
- modelo generativo;
- interação contextual.

---

## Critérios de Sucesso

O projeto é considerado bem-sucedido quando:

- os dados são coletados;
- os dados são tratados;
- os indicadores são apresentados corretamente;
- a API funciona;
- os dashboards funcionam;
- o modelo local é utilizado;
- a memória mantém contexto;
- o modelo conversa com base nos fatos calculados;
- os resultados não dependem de números inventados pelo LLM;
- o teste de 10 interações funciona;
- a documentação está atualizada.

---

## Riscos e Limitações

- dependência das fontes externas;
- mudanças no HTML;
- custo do Selenium;
- persistência em arquivos locais;
- limitações de CSV;
- armazenamento efêmero no Render gratuito;
- custo computacional dos modelos;
- necessidade de execução local para IA completa;
- memória especializada no domínio atual;
- necessidade futura de banco de dados em maior escala.

---

## ESG e Impacto

O EcoMonitor Brasil está relacionado principalmente ao pilar Environmental (E) do ESG e aos ODS 13 e 15 da Agenda 2030.

Além de apresentar os dados, a aplicação busca transformar indicadores ambientais em informações que possam apoiar decisões práticas.

Um exemplo é a variação percentual da área desmatada entre dois anos, calculada a partir dos dados do PRODES.

Caso o sistema identifique aumento relevante do desmatamento em determinado estado, essa informação pode ser utilizada por gestores públicos, órgãos ambientais ou organizações não governamentais para:

- priorizar áreas para fiscalização;
- direcionar equipes para regiões críticas;
- ampliar o monitoramento por sensoriamento remoto;
- avaliar a necessidade de ações de conservação;
- comparar os resultados com anos anteriores.

Da mesma forma, uma redução contínua do indicador pode ser utilizada para acompanhar a efetividade de políticas ambientais ou ações de preservação já implementadas.

Assim, o EcoMonitor Brasil não apenas apresenta dados históricos, mas facilita sua interpretação e sua transformação em informações que podem apoiar decisões relacionadas à sustentabilidade e ao monitoramento ambiental.

O projeto está alinhado principalmente:

- ao ODS 13, por meio do acompanhamento de indicadores climáticos;
- ao ODS 15, por meio da análise histórica e comparativa dos dados de desmatamento do PRODES.

## Conclusão

O EcoMonitor Brasil evoluiu de um dashboard ambiental para uma solução completa de Ciência de Dados.

O projeto reúne coleta, tratamento, análise, API, visualização e Inteligência Artificial.

Na solução final, Python e Pandas mantêm a responsabilidade pelos fatos e cálculos ambientais, enquanto a memória mantém o contexto e o modelo Qwen transforma os resultados em respostas naturais.

Essa arquitetura permite utilizar LLMs de forma controlada, alinhada ao problema de negócio e aos dados reais do projeto.