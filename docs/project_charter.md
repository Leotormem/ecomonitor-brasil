# Project Charter — EcoMonitor Brasil

## Nome do Projeto

**EcoMonitor Brasil — Plataforma Inteligente para Monitoramento de Indicadores Ambientais e Sustentabilidade**

---

## Problema de Negócio

Dados ambientais importantes, como informações climáticas, notícias ambientais e dados históricos de desmatamento, estão distribuídos em diferentes fontes públicas.

Essa fragmentação dificulta a consulta, a análise integrada dos dados e a identificação de tendências ambientais.

O EcoMonitor Brasil busca centralizar essas informações em uma aplicação interativa, permitindo visualizar, analisar e consultar diferentes indicadores em um único ambiente.

Ao longo do projeto foram incorporados:

- coleta de dados por API;
- WebScraping;
- Selenium;
- tratamento e análise com Pandas;
- dashboards em Streamlit;
- API própria em FastAPI;
- modelo de linguagem local;
- classificação temática de textos ambientais;
- Prompt Engineering;
- memória conversacional;
- consultas contextuais sobre os dados PRODES.

A solução busca transformar dados ambientais brutos em informações mais fáceis de interpretar e utilizar.

---

## Objetivo Geral

Desenvolver uma aplicação de Ciência de Dados capaz de integrar, organizar, analisar e apresentar dados ambientais provenientes de diferentes fontes públicas, utilizando também recursos de Inteligência Artificial para facilitar a interpretação das informações e a interação com os dados.

---

## Objetivos Específicos

- Integrar fontes públicas de dados ambientais.
- Realizar coleta de dados por APIs.
- Utilizar WebScraping com BeautifulSoup.
- Utilizar Selenium em páginas com conteúdo dinâmico.
- Armazenar dados coletados em arquivos estruturados.
- Realizar limpeza e preparação dos dados com Pandas.
- Criar uma aplicação multipáginas em Streamlit.
- Disponibilizar métricas, gráficos e tabelas interativas.
- Integrar dados históricos do PRODES/INPE.
- Criar uma API própria com FastAPI.
- Implementar endpoints GET e POST.
- Integrar Streamlit e FastAPI.
- Publicar o Streamlit e a FastAPI.
- Integrar um modelo de linguagem local.
- Utilizar Prompt Engineering em tarefas ambientais.
- Implementar memória conversacional.
- Permitir consultas contextuais sobre os dados PRODES.
- Apresentar o ciclo completo de Ciência de Dados no dashboard.

---

## Pilar ESG

O projeto está relacionado principalmente ao pilar:

**Environmental (E) — Ambiental.**

A aplicação utiliza dados climáticos, ambientais e de desmatamento para facilitar o acompanhamento de indicadores relacionados à sustentabilidade.

---

## Objetivos de Desenvolvimento Sustentável

### ODS 13 — Ação Contra a Mudança Global do Clima

O projeto utiliza dados meteorológicos como:

- temperatura máxima;
- temperatura mínima;
- precipitação.

Esses dados ajudam no acompanhamento de condições climáticas e ambientais.

### ODS 15 — Vida Terrestre

O projeto utiliza dados de desmatamento do PRODES/INPE.

Esses dados permitem analisar:

- evolução histórica do desmatamento;
- comparação entre estados;
- anos de maior desmatamento;
- variações ao longo do tempo;
- tendências relacionadas à cobertura vegetal.

---

## Público-Alvo

O público-alvo inclui:

- gestores públicos;
- empresas interessadas em ESG;
- organizações ambientais;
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
- organizações ambientais;
- empresas interessadas em ESG;
- pesquisadores;
- instituições acadêmicas;
- desenvolvedor responsável pelo projeto;
- instituições responsáveis pelas fontes de dados.

---

## Escopo do Projeto

O projeto contempla:

- desenvolvimento em Python;
- aplicação Streamlit;
- arquitetura multipáginas;
- coleta por API;
- WebScraping com BeautifulSoup;
- coleta dinâmica com Selenium;
- armazenamento em CSV;
- preparação de dados;
- análise exploratória;
- métricas e visualizações;
- FastAPI;
- endpoints GET e POST;
- integração Streamlit/FastAPI;
- modelo local de linguagem;
- classificação de textos ambientais;
- Prompt Engineering;
- memória conversacional;
- consultas contextuais com dados PRODES;
- deploy;
- Git e GitHub;
- documentação TDSP.

---

## Arquitetura da Aplicação

O EcoMonitor Brasil utiliza uma arquitetura multipáginas com Streamlit.

A navegação utiliza:

- `st.navigation`;
- `st.Page`.

As páginas atuais são:

- Início;
- Dashboard Climático;
- Radar Ambiental;
- Desmatamento PRODES;
- Conversa Ambiental;
- API EcoMonitor;
- Base de Dados;
- Sobre.

A página **Conversa Ambiental** foi adicionada no TP5 para permitir interação contextual com os dados PRODES.

---

## Fontes de Dados

### Open-Meteo

Utilizada para dados meteorológicos.

Principais indicadores:

- temperatura máxima;
- temperatura mínima;
- precipitação.

Tecnologias:

- API REST;
- Requests;
- Pandas.

---

### INPE — Notícias

Utilizado como fonte de notícias ambientais.

Tecnologias:

- Requests;
- BeautifulSoup.

Arquivo:

`data/processed/noticias_inpe.csv`

Principais campos:

- título;
- URL.

---

### PRODES / TerraBrasilis

Utilizado como fonte de dados históricos de desmatamento.

Principais campos:

- UF;
- Ano;
- Area_km2.

Arquivo:

`data/processed/desmatamento_prodes.csv`

---

## Uso de Selenium

A página do TerraBrasilis carrega parte dos dados utilizando JavaScript.

Por isso, o Selenium é utilizado para acessar o conteúdo já renderizado.

Fluxo:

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

O HTML renderizado também é salvo em:

`data/raw/terrabrasilis_prodes_renderizado.html`

A coleta é executada separadamente do Streamlit.

---

## Processamento e Análise

Os dados coletados passam por etapas de:

- leitura;
- limpeza;
- padronização;
- conversão de tipos;
- validação;
- filtragem;
- agregação;
- cálculo de métricas;
- preparação para visualização.

O Pandas é utilizado como principal ferramenta para processamento dos dados.

---

## Inteligência Artificial

No TP4 foi integrada uma funcionalidade de classificação temática de textos ambientais.

Foi utilizado o modelo:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

A tarefa utiliza classificação zero-shot.

Categorias:

- queimada;
- desmatamento;
- clima;
- biodiversidade;
- poluicao;
- monitoramento_ambiental.

---

## Escolha do Modelo

Foi criado um banco de provas com 30 exemplos rotulados manualmente.

Foram comparados:

- mDeBERTa;
- Qwen2.5-1.5B-Instruct.

Resultados principais:

### mDeBERTa

- 24 acertos em 30;
- 80,00% de acurácia;
- 3,58 segundos por texto;
- 4,01 segundos de carregamento.

### Qwen2.5-1.5B-Instruct

- 12 acertos em 30;
- 40,00% de acurácia;
- 6,39 segundos por texto;
- 5,58 segundos de carregamento.

O mDeBERTa foi escolhido por apresentar melhor desempenho no banco de provas do projeto.

---

## Ambiente dos Testes

Os benchmarks foram executados em:

- Intel Core i5-12500H;
- 32 GB de memória RAM;
- NVIDIA GeForce RTX 3060 Laptop GPU disponível;
- Intel Iris Xe Graphics;
- Windows 11.

Os benchmarks registrados foram executados em **CPU**.

---

## Memória Conversacional

No TP5 foi escolhida a opção de **Memória Conversacional**.

A aplicação mantém o contexto entre diferentes perguntas sobre os dados PRODES.

As conversas possuem:

- identificador próprio;
- histórico de mensagens;
- notas estruturadas;
- UF atual;
- ano atual;
- ano anterior;
- estados já citados;
- último tipo de consulta.

Exemplo:

```json
{
  "ufs_citadas": [
    "Pará",
    "Acre"
  ],
  "uf_atual": "Pará",
  "ano_atual": 2025,
  "ano_anterior": 2023,
  "ultimo_tipo_consulta": "primeira_uf_citada"
}
```

---

## Uso dos Dados na Conversa

Os valores utilizados nas respostas são calculados diretamente a partir do arquivo PRODES.

Os cálculos são realizados com Python e Pandas.

A memória é utilizada para recuperar o contexto necessário para perguntas como:

- `E no ano anterior?`
- `Quanto ele caiu?`
- `E o Acre?`
- `E em 2024?`
- `Compare com 2025.`
- `Qual foi o primeiro estado que eu perguntei?`

Isso evita que o usuário precise repetir todas as informações em cada pergunta.

---

## Princípio de Funcionamento

A estratégia utilizada é:

**o painel calcula; o modelo conversa.**

Os cálculos ambientais continuam sendo realizados por Python e Pandas.

A IA e a lógica conversacional são utilizadas para apoiar a interpretação e a interação com esses resultados.

---

## Persistência da Memória

As conversas são armazenadas em:

`data/conversas/`

Cada conversa utiliza um identificador UUID.

O diretório está incluído no `.gitignore`.

Isso evita o envio das conversas para o repositório GitHub.

As conversas podem ser:

- criadas;
- consultadas;
- atualizadas;
- apagadas.

---

## Teste de Memória

Foi realizado um teste com 10 interações sequenciais.

Sequência utilizada:

1. `Qual estado teve maior desmatamento em 2025?`
2. `E no ano anterior?`
3. `Quanto ele caiu?`
4. `E o Acre?`
5. `E em 2024?`
6. `Quanto ele mudou?`
7. `Volte para o Pará.`
8. `E em 2023?`
9. `Compare com 2025.`
10. `Qual foi o primeiro estado que eu perguntei?`

Resultado:

- 10 perguntas processadas;
- 10 respostas;
- 20 mensagens armazenadas;
- contexto mantido corretamente;
- Pará e Acre mantidos na memória;
- recuperação correta da primeira UF citada.

Resposta final:

`O primeiro estado registrado na memória desta conversa foi Pará.`

---

## API EcoMonitor Brasil

A FastAPI funciona como camada de acesso aos dados, ao modelo e às conversas.

Principais endpoints:

### GET /

Verifica o status da API.

### GET /prodes

Consulta dados históricos de desmatamento.

### GET /noticias

Retorna notícias ambientais.

### POST /registros

Envia um novo registro ambiental.

### GET /registros

Consulta os registros enviados.

### POST /processar_texto

Classifica textos ambientais utilizando o modelo local.

Possui tratamento para:

- entrada inválida;
- texto vazio;
- modelo indisponível — 503;
- timeout — 504;
- erro interno — 500.

### POST /conversas

Cria uma nova conversa.

### GET /conversas/{conversa_id}

Consulta uma conversa.

### POST /conversas/{conversa_id}/mensagens

Envia uma mensagem e retorna uma resposta contextualizada.

### DELETE /conversas/{conversa_id}

Apaga uma conversa.

---

## Integração Streamlit e FastAPI

A interface Streamlit realiza requisições HTTP para a FastAPI.

Fluxo da conversa:

```text
Usuário
   ↓
Streamlit
   ↓
FastAPI
   ↓
Memória
   ↓
Dados PRODES
   ↓
Pandas
   ↓
Resposta
   ↓
Streamlit
```

A página Conversa Ambiental também apresenta visualmente o contexto atual da memória.

---

## Dashboard Final

O dashboard final reúne:

- dados climáticos;
- notícias ambientais;
- análise textual;
- indicadores de desmatamento;
- gráficos;
- métricas;
- FastAPI;
- classificação com modelo local;
- conversa contextual;
- memória conversacional.

Dessa forma, o projeto apresenta coleta, processamento, análise, IA e apresentação em uma única solução.

---

## Publicação

### Streamlit

https://ecomonitor-brasil-wqhkx2ffy8cqvappehedvjy.streamlit.app/

### FastAPI

https://ecomonitor-api-7pvm.onrender.com

### Swagger

https://ecomonitor-api-7pvm.onrender.com/docs

### GitHub

https://github.com/Leotormem/ecomonitor-brasil

---

## Produção e Execução Local

A API publicada no Render não carrega o modelo local devido às limitações de recursos do ambiente gratuito.

O processamento do modelo e os testes completos de memória são executados localmente.

A aplicação mantém as funcionalidades compatíveis com o ambiente de produção separadas das funcionalidades locais que exigem maior capacidade computacional.

---

## Metodologia

O projeto utiliza princípios das metodologias:

- CRISP-DM;
- TDSP.

O ciclo aplicado contempla:

1. entendimento do problema;
2. entendimento dos dados;
3. aquisição;
4. preparação;
5. análise;
6. modelagem e IA;
7. avaliação;
8. implantação;
9. apresentação dos resultados.

---

## Critérios de Sucesso

O projeto é considerado bem-sucedido quando:

- as fontes de dados são coletadas corretamente;
- os dados são tratados e estruturados;
- as visualizações são claras;
- a aplicação multipáginas funciona;
- os dados PRODES são consultados corretamente;
- a FastAPI responde corretamente;
- o modelo local classifica textos;
- a memória mantém contexto entre perguntas;
- as consultas contextuais utilizam dados reais;
- o teste de 10 interações funciona;
- o dashboard é simples de utilizar;
- a documentação está atualizada;
- o projeto demonstra o ciclo completo de Ciência de Dados.

---

## Riscos e Limitações

As principais limitações são:

- dependência de fontes externas;
- mudanças no HTML podem afetar o WebScraping;
- alterações no TerraBrasilis podem exigir ajustes no Selenium;
- Selenium possui maior custo computacional;
- arquivos CSV possuem limitações para alto volume;
- o armazenamento do Render gratuito é efêmero;
- o modelo local possui custo computacional;
- o processamento do modelo depende da máquina local;
- as conversas são armazenadas em arquivos locais;
- a memória utiliza regras e notas estruturadas específicas para o contexto atual;
- perguntas fora dos padrões implementados podem não ser identificadas;
- futuras versões podem utilizar banco de dados para maior escala.

---

## Status Atual

O EcoMonitor Brasil atualmente possui:

- aplicação Streamlit multipáginas;
- Dashboard Climático;
- Radar Ambiental;
- página PRODES;
- Base de Dados;
- página API EcoMonitor;
- página Conversa Ambiental;
- WebScraping;
- Selenium;
- dados PRODES;
- FastAPI;
- endpoints GET e POST;
- deploy;
- modelo local;
- classificação ambiental;
- Prompt Engineering;
- tratamento de erros;
- memória conversacional;
- teste de 10 interações;
- painel de contexto da memória;
- documentação TDSP atualizada.

---

## Conclusão

O EcoMonitor Brasil evoluiu de um dashboard ambiental para uma solução completa de Ciência de Dados.

O projeto reúne:

- aquisição de dados;
- processamento;
- análise;
- visualização;
- API;
- Inteligência Artificial;
- memória conversacional;
- interação com dados ambientais.

A solução demonstra como dados públicos ambientais podem ser transformados em informações acessíveis e utilizadas de forma interativa para apoiar o acompanhamento de indicadores relacionados a ESG e aos ODS 13 e 15.