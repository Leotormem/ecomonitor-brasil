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

- Integrar fontes públicas de dados ambientais.
- Realizar coleta por APIs.
- Utilizar Web Scraping.
- Utilizar Selenium em páginas dinâmicas.
- Preparar dados com Pandas.
- Armazenar dados estruturados.
- Criar dashboards em Streamlit.
- Integrar dados PRODES.
- Criar API própria com FastAPI.
- Implementar endpoints GET e POST.
- Integrar Streamlit e FastAPI.
- Integrar modelos locais de linguagem.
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

O foco está no acompanhamento, análise e comunicação de informações ambientais que possam apoiar o monitoramento de condições climáticas e de desmatamento.

---

## ODS

### ODS 13 — Ação Contra a Mudança Global do Clima

Relaciona-se aos dados meteorológicos utilizados pela aplicação, como:

- temperatura máxima;
- temperatura mínima;
- precipitação.

### ODS 15 — Vida Terrestre

Relaciona-se principalmente aos dados históricos de desmatamento do PRODES.

A plataforma permite acompanhar:

- evolução do desmatamento;
- comparação entre estados;
- variação entre anos;
- identificação de períodos de maior pressão sobre a cobertura vegetal.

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

## Stakeholders

Os principais stakeholders são:

- usuários da aplicação;
- gestores públicos;
- órgãos ambientais;
- organizações não governamentais;
- pesquisadores;
- instituições acadêmicas;
- empresas interessadas em indicadores ESG;
- desenvolvedor responsável pelo projeto.

---

## Escopo

O projeto contempla:

- Python;
- Streamlit;
- Pandas;
- APIs;
- Web Scraping;
- BeautifulSoup;
- Selenium;
- FastAPI;
- Pydantic;
- modelos locais de linguagem;
- Prompt Engineering;
- memória conversacional;
- dashboards;
- visualizações;
- upload e download de dados;
- deploy;
- Git e GitHub;
- documentação CRISP-DM e TDSP.

---

## Fontes de Dados

### Open-Meteo

Fornece dados climáticos.

Principais indicadores:

- temperatura máxima;
- temperatura mínima;
- precipitação.

### INPE

Fornece notícias ambientais utilizadas no Radar Ambiental.

### TerraBrasilis / PRODES

Fornece dados históricos de desmatamento.

Principais campos:

- UF;
- Ano;
- Area_km2.

---

## Ciclo de Ciência de Dados

O projeto aplica as seguintes etapas:

1. entendimento do problema;
2. identificação das fontes;
3. coleta;
4. limpeza;
5. transformação;
6. análise exploratória;
7. cálculo de indicadores;
8. visualização;
9. modelagem e Inteligência Artificial;
10. avaliação;
11. implantação;
12. apresentação dos resultados.

Esse fluxo permite demonstrar o ciclo completo de Ciência de Dados desde a aquisição dos dados até a disponibilização dos resultados para o usuário.

---

## Arquitetura

A aplicação utiliza uma arquitetura multipáginas em Streamlit.

Páginas:

- Início;
- Dashboard Climático;
- Radar Ambiental;
- Desmatamento PRODES;
- Conversa Ambiental;
- API EcoMonitor;
- Base de Dados;
- Sobre.

A FastAPI funciona como camada de serviços e disponibilização dos dados.

---

## Inteligência Artificial — TP4

Foi implementada uma funcionalidade de classificação temática de textos ambientais.

Modelo principal:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

O modelo foi escolhido após comparação com:

`Qwen/Qwen2.5-1.5B-Instruct`

### Resultado do mDeBERTa

- 24 acertos em 30;
- 80% de acurácia;
- tempo médio de 3,58 segundos por texto;
- tempo de carregamento de 4,01 segundos.

### Resultado do Qwen na mesma tarefa

- 12 acertos em 30;
- 40% de acurácia;
- tempo médio de 6,39 segundos por texto;
- tempo de carregamento de 5,58 segundos.

Para classificação ambiental, o mDeBERTa foi escolhido por apresentar melhor desempenho e menor custo de processamento no banco de provas do projeto.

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
- `Volte para o Pará.`

---

## Integração entre Dados e LLM

A estratégia final segue o princípio:

**o painel calcula; o modelo conversa.**

A aplicação não utiliza o modelo generativo para calcular valores ambientais.

Python e Pandas realizam os cálculos diretamente sobre os dados PRODES.

O resultado factual é enviado ao modelo:

`Qwen/Qwen2.5-1.5B-Instruct`

que gera uma resposta em linguagem natural.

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

Essa separação reduz o risco de geração de valores incorretos pelo modelo.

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

## Exemplo de Integração

Fato calculado pelo sistema:

`Em 2025, o estado com maior área desmatada foi Pará, com 2064.00 km².`

Resposta conversacional:

`O estado que teve maior desmatamento em 2025 foi o Pará, com 2064.00 km².`

A API também informa o motor utilizado:

`motor_conversa = Qwen2.5-1.5B-Instruct-local`

Isso permite identificar claramente a separação entre o cálculo determinístico e a geração de linguagem natural.

---

## Robustez

Caso o Qwen apresente falha, o sistema utiliza:

`python-fallback`

Nesse cenário, a resposta factual calculada pelo Python é retornada diretamente.

Assim, uma falha no modelo generativo não interrompe o acesso do usuário aos dados.

A API também implementa tratamento de erros HTTP para diferentes situações, incluindo:

- entrada inválida;
- recurso não encontrado;
- modelo indisponível;
- timeout;
- erro interno.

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
- contexto mantido até o final;
- Pará e Acre preservados na memória;
- recuperação correta da primeira UF citada.

---

## Persistência

As conversas são armazenadas em:

`data/conversas/`

O diretório está incluído no `.gitignore`.

Cada conversa:

- possui UUID;
- possui histórico próprio;
- possui notas de contexto;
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

A documentação das rotas está disponível através do Swagger.

---

## Dashboard Final

O dashboard final reúne:

- dados climáticos;
- notícias;
- desmatamento;
- métricas;
- série histórica;
- comparação entre estados;
- nuvem de palavras;
- upload e download;
- API;
- classificação ambiental;
- memória conversacional;
- modelo generativo;
- interação contextual.

---

## Metas e Métricas de Sucesso

Para permitir uma avaliação objetiva do projeto, foram definidas metas mensuráveis.

### Coleta e preparação dos dados

**Meta:** integrar pelo menos três fontes ou formas de aquisição de dados ambientais.

**Resultado alcançado:**

- Open-Meteo por API;
- INPE por Web Scraping;
- TerraBrasilis/PRODES com Selenium e BeautifulSoup.

**Status:** atingida.

---

### Base PRODES

**Meta:** coletar e estruturar dados históricos de desmatamento suficientes para análises por estado e por ano.

**Resultado alcançado:**

- aproximadamente 342 registros;
- 9 unidades federativas;
- série histórica de aproximadamente 1988 a 2025.

**Status:** atingida.

---

### Dashboard

**Meta:** disponibilizar pelo menos três formas de visualização ou exploração dos indicadores ambientais.

**Resultado alcançado:**

- série histórica de desmatamento;
- comparação entre estados;
- indicadores numéricos;
- gráficos climáticos;
- nuvem de palavras;
- tabelas e filtros.

**Status:** atingida.

---

### API

**Meta:** disponibilizar uma API funcional com rotas de consulta e envio de dados.

**Resultado alcançado:**

- endpoints GET;
- endpoints POST;
- endpoints de memória conversacional;
- documentação Swagger;
- validação com Pydantic.

**Status:** atingida.

---

### Modelo de classificação

**Meta:** obter pelo menos 70% de acurácia no banco de provas ambiental.

**Resultado alcançado:**

- mDeBERTa: 80% de acurácia;
- 24 acertos em 30 exemplos.

**Status:** atingida.

---

### Memória conversacional

**Meta:** manter corretamente o contexto durante uma sequência de pelo menos 10 perguntas relacionadas.

**Resultado alcançado:**

- 10 perguntas processadas;
- 10 respostas;
- 20 mensagens armazenadas;
- contexto preservado até a última interação.

**Status:** atingida.

---

### Confiabilidade das respostas

**Meta:** impedir que o LLM seja responsável pelo cálculo dos indicadores numéricos.

**Resultado alcançado:**

- cálculos executados com Python e Pandas;
- Qwen utilizado apenas para geração da resposta natural;
- fallback em Python disponível em caso de falha do modelo.

**Status:** atingida.

---

### Reprodutibilidade

**Meta:** disponibilizar código, dependências, documentação e instruções suficientes para execução local.

**Resultado alcançado:**

- código versionado no GitHub;
- arquivos `requirements`;
- script para download dos modelos;
- README com sequência de instalação;
- documentação dos modelos e do hardware utilizado.

**Status:** atingida.

---

### Disponibilidade

**Meta:** disponibilizar publicamente as partes do projeto compatíveis com os recursos gratuitos utilizados.

**Resultado alcançado:**

- Streamlit publicado no Streamlit Community Cloud;
- FastAPI publicada no Render;
- funcionalidades de LLM pesado documentadas para execução local.

**Status:** atingida.

---

## Critérios de Sucesso Consolidados

O projeto é considerado bem-sucedido quando:

- as fontes ambientais são coletadas corretamente;
- os dados são tratados e estruturados;
- os indicadores são apresentados por gráficos e métricas;
- a FastAPI funciona e possui documentação;
- o modelo de classificação supera a meta mínima estabelecida;
- a memória mantém contexto por pelo menos 10 interações;
- os valores utilizados pelo LLM têm origem nos dados reais;
- o projeto pode ser reproduzido localmente;
- o código e os artefatos estão versionados;
- o dashboard apresenta uma experiência de uso clara e organizada.

---

## Riscos e Limitações

- dependência das fontes externas;
- mudanças no HTML das páginas utilizadas;
- custo computacional do Selenium;
- persistência em arquivos locais;
- limitações de CSV para grandes volumes;
- armazenamento efêmero no Render gratuito;
- custo computacional dos modelos locais;
- necessidade de execução local para IA completa;
- memória especializada no domínio PRODES;
- perguntas fora dos padrões atuais podem não ser interpretadas;
- necessidade futura de banco de dados para maior escala.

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

---

## Conclusão

O EcoMonitor Brasil evoluiu de um dashboard ambiental para uma solução completa de Ciência de Dados.

O projeto reúne:

- coleta;
- preparação;
- análise;
- visualização;
- API;
- Inteligência Artificial;
- Prompt Engineering;
- memória conversacional;
- deploy.

Na solução final, Python e Pandas mantêm a responsabilidade pelos fatos e cálculos ambientais, enquanto a memória mantém o contexto e o modelo Qwen transforma os resultados em respostas naturais.

As metas definidas para coleta, visualização, API, classificação, memória, confiabilidade, reprodutibilidade e publicação foram atendidas dentro do escopo acadêmico do projeto.

Essa arquitetura permite utilizar LLMs de forma controlada, mensurável e alinhada ao problema de negócio e aos dados reais do EcoMonitor Brasil.