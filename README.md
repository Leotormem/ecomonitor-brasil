# EcoMonitor Brasil

Plataforma Inteligente para Monitoramento de Indicadores Ambientais e Sustentabilidade.

O EcoMonitor Brasil é uma aplicação desenvolvida em Python e Streamlit para integrar, organizar, analisar e visualizar diferentes tipos de dados ambientais.

O projeto utiliza dados climáticos, notícias ambientais, informações históricas de desmatamento, registros enviados pelo usuário, uma API própria em FastAPI e recursos de Inteligência Artificial.

Na etapa final do projeto foi adicionada uma funcionalidade de memória conversacional, permitindo realizar perguntas sequenciais sobre os dados do PRODES mantendo o contexto entre as interações.

O projeto está relacionado principalmente ao pilar **Environmental (E)** do ESG e aos Objetivos de Desenvolvimento Sustentável:

- ODS 13 — Ação Contra a Mudança Global do Clima;
- ODS 15 — Vida Terrestre.

---

## Links do Projeto

### Repositório GitHub

https://github.com/Leotormem/ecomonitor-brasil

### Aplicação Streamlit

https://ecomonitor-brasil-wqhkx2ffy8cqvappehedvjy.streamlit.app/

### API EcoMonitor

https://ecomonitor-api-7pvm.onrender.com

### Documentação da API

https://ecomonitor-api-7pvm.onrender.com/docs

---

## Funcionalidades

Atualmente, o EcoMonitor Brasil possui:

- aplicação Streamlit multipáginas;
- menu de navegação;
- Dashboard Climático;
- integração com Open-Meteo;
- WebScraping de notícias ambientais;
- análise textual;
- nuvem de palavras;
- upload de arquivos CSV;
- download de arquivos;
- cache;
- estado de sessão;
- dados históricos de desmatamento PRODES;
- coleta dinâmica com Selenium;
- API própria com FastAPI;
- endpoints GET e POST;
- integração entre Streamlit e FastAPI;
- API publicada no Render;
- Streamlit publicado no Streamlit Community Cloud;
- modelo de linguagem local;
- classificação temática de textos ambientais;
- Prompt Engineering;
- validação de entrada e saída com Pydantic;
- tratamento de erros HTTP;
- memória conversacional;
- armazenamento separado das conversas;
- painel visual do contexto da memória;
- conversa interativa com dados PRODES.

---

## Páginas da Aplicação

### Início

Apresenta uma visão geral do projeto, objetivos, ESG, ODS e acesso às principais funcionalidades.

### Dashboard Climático

Permite consultar dados meteorológicos por localidade.

Principais indicadores:

- temperatura máxima;
- temperatura mínima;
- precipitação.

Os dados são obtidos através da Open-Meteo.

### Radar Ambiental

Apresenta notícias ambientais coletadas do INPE.

Inclui:

- tabela de notícias;
- links;
- contagem de notícias;
- análise de palavras;
- nuvem de palavras.

### Desmatamento PRODES

Apresenta dados históricos de desmatamento do PRODES/INPE.

Inclui:

- filtro por UF;
- filtro por período;
- maior área desmatada;
- ano de maior desmatamento;
- média anual;
- série histórica;
- comparação entre estados.

### Conversa Ambiental

Permite realizar perguntas sobre os dados do PRODES mantendo o contexto entre diferentes interações.

Exemplos:

- `Qual estado teve maior desmatamento em 2025?`
- `E no ano anterior?`
- `Quanto ele caiu?`
- `E o Acre?`
- `E em 2024?`
- `Volte para o Pará.`

A página também apresenta o contexto atual da memória:

- UF atual;
- ano atual;
- ano anterior;
- quantidade de UFs citadas;
- estados lembrados;
- último tipo de consulta.

### API EcoMonitor

Demonstra a integração da aplicação Streamlit com a API desenvolvida em FastAPI.

Permite:

- verificar status;
- consultar dados PRODES;
- consultar notícias;
- enviar registros;
- consultar registros armazenados.

### Base de Dados

Permite:

- upload de CSV;
- visualização dos dados;
- análise dos tipos;
- identificação de valores nulos;
- estatísticas descritivas;
- download.

### Sobre

Apresenta informações gerais sobre o projeto, tecnologias, ESG e ODS.

---

## Fontes de Dados

### Open-Meteo

Utilizada para coleta de dados meteorológicos.

Principais informações:

- temperatura máxima;
- temperatura mínima;
- precipitação.

Tecnologias:

- API REST;
- Requests;
- Pandas.

---

### INPE

Utilizado como fonte de notícias ambientais.

Tecnologias:

- Requests;
- BeautifulSoup.

Arquivo:

`data/processed/noticias_inpe.csv`

---

### PRODES / TerraBrasilis / INPE

Utilizado como fonte de dados históricos de desmatamento.

Principais campos:

- UF;
- Ano;
- Area_km2.

Como a página utiliza conteúdo carregado dinamicamente por JavaScript, a coleta utiliza Selenium.

Arquivo processado:

`data/processed/desmatamento_prodes.csv`

Snapshot:

`data/raw/terrabrasilis_prodes_renderizado.html`

---

## Coleta com Selenium

A coleta PRODES utiliza Selenium porque os dados não estão disponíveis diretamente no HTML inicial.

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

Script:

`src/data/coleta_prodes_selenium.py`

A coleta é executada separadamente da aplicação Streamlit.

---

## Inteligência Artificial

No TP4 foi integrado um modelo local para classificação temática de textos ambientais.

A tarefa escolhida foi:

**classificação zero-shot de textos ambientais.**

Categorias:

- queimada;
- desmatamento;
- clima;
- biodiversidade;
- poluicao;
- monitoramento_ambiental.

---

## Modelos Avaliados

Foi criado um banco de provas com 30 textos ambientais rotulados manualmente.

Arquivo:

`data/analisador/banco_de_provas.csv`

Foram avaliados dois modelos.

### mDeBERTa

Modelo:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

Resultados:

- 24 acertos em 30;
- 80,00% de acurácia;
- 3,58 segundos por texto;
- 4,01 segundos de carregamento.

### Qwen2.5-1.5B-Instruct

Resultados:

- 12 acertos em 30;
- 40,00% de acurácia;
- 6,39 segundos por texto;
- 5,58 segundos de carregamento.

O mDeBERTa foi escolhido por apresentar melhor resultado para a tarefa do projeto.

---

## Ambiente dos Testes do Modelo

Os benchmarks foram executados localmente em:

- processador Intel Core i5-12500H;
- 32 GB de memória RAM;
- NVIDIA GeForce RTX 3060 Laptop GPU disponível;
- Intel Iris Xe Graphics;
- Windows 11.

Apesar da GPU dedicada estar disponível, os testes registrados foram executados em **CPU**.

Os scripts não configuraram explicitamente CUDA para os pipelines utilizados nos benchmarks.

---

## Download do Modelo

As dependências específicas de IA podem ser instaladas com:

```powershell
pip install -r requirements-llm.txt
```

O modelo pode ser baixado antecipadamente com:

```powershell
python -m src.baixar_modelo
```

Depois do download, a execução utiliza:

`local_files_only=True`

Dessa forma, o processamento do modelo pode ocorrer sem depender de uma API externa de IA.

---

## FastAPI

Arquivo principal:

`api/main.py`

Principais endpoints:

### GET /

Retorna o status da API.

### GET /prodes

Consulta dados históricos de desmatamento.

Filtros:

- UF;
- ano.

### GET /noticias

Retorna notícias ambientais coletadas do INPE.

### POST /registros

Permite inserir registros ambientais.

### GET /registros

Retorna registros armazenados.

### POST /processar_texto

Classifica textos ambientais utilizando o modelo local.

O endpoint possui:

- validação com Pydantic;
- Response Model;
- tratamento de entrada vazia;
- erro 503 quando o modelo não está disponível;
- erro 504 em caso de timeout;
- erro 500 para falhas inesperadas.

### POST /conversas

Cria uma nova conversa.

### GET /conversas/{conversa_id}

Consulta o histórico e as notas de uma conversa.

### POST /conversas/{conversa_id}/mensagens

Envia uma pergunta e retorna uma resposta utilizando os dados PRODES e o contexto da memória.

### DELETE /conversas/{conversa_id}

Apaga uma conversa.

---

## Memória Conversacional

No TP5 foi escolhida a opção:

**Memória Conversacional com LLMs e dados ambientais.**

A memória utiliza notas estruturadas em Python.

Exemplo de contexto:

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

O objetivo é manter apenas informações relevantes da conversa sem precisar reenviar indefinidamente todo o histórico para processamento.

---

## Princípio da Conversa

A implementação segue o princípio:

**o painel calcula; o modelo conversa.**

Os cálculos são realizados com:

- Python;
- Pandas.

A memória é responsável por manter:

- estado atual;
- anos citados;
- estados citados;
- contexto da consulta.

O modelo de IA é utilizado no projeto para processamento e interpretação textual, enquanto os valores ambientais continuam sendo obtidos diretamente dos dados.

---

## Teste de Memória Conversacional

Foi realizado um teste com 10 interações consecutivas:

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
- 10 respostas geradas;
- 20 mensagens armazenadas;
- contexto mantido ao longo das interações;
- Pará e Acre preservados na memória;
- a última pergunta conseguiu recuperar corretamente o primeiro estado citado.

Resposta final do teste:

`O primeiro estado registrado na memória desta conversa foi Pará.`

---

## Persistência das Conversas

Cada conversa recebe um identificador próprio utilizando UUID.

As conversas são armazenadas em:

`data/conversas/`

Esse diretório está incluído no `.gitignore`.

As conversas:

- não são enviadas ao GitHub;
- possuem identificadores independentes;
- podem ser consultadas;
- podem ser apagadas;
- são separadas entre diferentes sessões.

---

## Integração Streamlit e FastAPI

Fluxo da Conversa Ambiental:

```text
Usuário
   ↓
Streamlit
   ↓
FastAPI
   ↓
Memória da conversa
   ↓
Pandas / dados PRODES
   ↓
Resposta contextualizada
   ↓
Streamlit
```

O `st.session_state` mantém o ID e o histórico visível durante a interação com a interface.

---

## Como Executar o Projeto Localmente

### 1. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 2. Ativar o ambiente

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências principais

```powershell
pip install -r requirements.txt
```

### 4. Instalar dependências da API

```powershell
pip install -r requirements-api.txt
```

### 5. Instalar dependências do modelo

```powershell
pip install -r requirements-llm.txt
```

---

## Executar a FastAPI

Em um terminal:

```powershell
uvicorn api.main:app
```

API local:

`http://127.0.0.1:8000`

Swagger:

`http://127.0.0.1:8000/docs`

---

## Executar o Streamlit

Em outro terminal:

```powershell
streamlit run app/app.py
```

Aplicação local:

`http://localhost:8501`

Para utilizar a página Conversa Ambiental localmente, a FastAPI deve estar em execução.

---

## Executar o Teste de Memória pela API

Com a FastAPI rodando:

```powershell
python -m src.analysis.testar_memoria_api
```

O teste cria uma conversa, executa as 10 interações, consulta o resultado e apaga a conversa de teste.

Resultado esperado:

```text
Mensagens armazenadas: 20
UFs citadas:
['Pará', 'Acre']
```

---

## Executar a Coleta PRODES

Instalar dependências:

```powershell
pip install -r requirements-coleta.txt
```

Executar:

```powershell
python src/data/coleta_prodes_selenium.py
```

Arquivos gerados:

`data/raw/terrabrasilis_prodes_renderizado.html`

`data/processed/desmatamento_prodes.csv`

---

## Produção

A aplicação Streamlit está publicada no Streamlit Community Cloud.

A FastAPI está publicada no Render.

Por limitações de recursos da hospedagem gratuita, o modelo local de IA não é carregado no ambiente Render.

As funcionalidades de processamento com modelo local são executadas no ambiente local.

As funcionalidades compatíveis com o ambiente de produção permanecem disponíveis na versão publicada.

---

## Estrutura Principal

```text
ecomonitor-brasil/
│
├── api/
│   └── main.py
│
├── app/
│   ├── app.py
│   └── paginas/
│       ├── inicio.py
│       ├── clima.py
│       ├── radar_ambiental.py
│       ├── desmatamento.py
│       ├── conversa_ambiental.py
│       ├── api_ecomonitor.py
│       ├── dados.py
│       └── sobre.py
│
├── data/
│   ├── analisador/
│   ├── conversas/
│   ├── external/
│   ├── processed/
│   └── raw/
│
├── docs/
│   ├── project_charter.md
│   ├── data_summary_report.md
│   └── escolha_do_modelo.md
│
├── notebooks/
│   └── exploracao.ipynb
│
├── src/
│   ├── analysis/
│   │   ├── analisador_llm.py
│   │   ├── conversa_prodes.py
│   │   ├── memoria_conversacional.py
│   │   ├── testar_memoria_api.py
│   │   └── outros scripts de avaliação
│   │
│   ├── data/
│   │   ├── coleta_open_meteo.py
│   │   ├── coleta_noticias_inpe.py
│   │   ├── coleta_prodes_selenium.py
│   │   └── validar_banco_provas.py
│   │
│   └── visualization/
│
├── tests/
│
├── README.md
├── requirements.txt
├── requirements-api.txt
├── requirements-coleta.txt
└── requirements-llm.txt
```

---

## Tecnologias Utilizadas

- Python;
- Streamlit;
- Pandas;
- Requests;
- BeautifulSoup;
- Selenium;
- Matplotlib;
- WordCloud;
- FastAPI;
- Uvicorn;
- Pydantic;
- Transformers;
- Hugging Face;
- PyTorch;
- SentencePiece;
- Git;
- GitHub;
- Streamlit Community Cloud;
- Render;
- Visual Studio Code.

---

## Metodologia

O projeto utiliza princípios das metodologias:

- CRISP-DM;
- TDSP.

O ciclo aplicado inclui:

1. entendimento do problema;
2. entendimento dos dados;
3. coleta;
4. preparação;
5. análise;
6. modelagem e IA;
7. avaliação;
8. implantação;
9. apresentação.

---

## Ciclo de Ciência de Dados

O EcoMonitor Brasil demonstra o ciclo completo:

```text
Problema ambiental
        ↓
Coleta de dados
        ↓
APIs / WebScraping / Selenium
        ↓
Tratamento com Pandas
        ↓
Análise e métricas
        ↓
FastAPI
        ↓
IA e memória conversacional
        ↓
Streamlit
        ↓
Insights ambientais
```

---

## ESG e ODS

O projeto está relacionado principalmente ao pilar:

**Environmental (E).**

Os dados utilizados ajudam a acompanhar:

- clima;
- desmatamento;
- condições ambientais;
- informações institucionais.

ODS relacionados:

### ODS 13

Ação Contra a Mudança Global do Clima.

### ODS 15

Vida Terrestre.

---

## Limitações

As principais limitações são:

- dependência de fontes externas;
- alterações no HTML podem afetar WebScraping;
- alterações no TerraBrasilis podem exigir ajustes no Selenium;
- arquivos CSV não são ideais para grandes volumes;
- armazenamento do Render gratuito é efêmero;
- o modelo local possui custo computacional;
- a execução do LLM depende do ambiente local;
- conversas muito grandes podem aumentar o volume de dados;
- a estratégia de notas mantém apenas informações consideradas relevantes;
- conversas precisam ser tratadas com cuidado por conter dados fornecidos pelo usuário.

---

## Documentação

Documentos principais:

- `docs/project_charter.md`
- `docs/data_summary_report.md`
- `docs/escolha_do_modelo.md`

Esses documentos registram:

- problema de negócio;
- fontes de dados;
- coleta;
- processamento;
- IA;
- seleção de modelo;
- memória conversacional;
- limitações;
- ciclo completo de Ciência de Dados.

---

## Status Atual

O projeto possui:

- coleta de dados;
- preparação;
- análise;
- dashboards;
- WebScraping;
- Selenium;
- FastAPI;
- Streamlit;
- deploy;
- modelo local;
- Prompt Engineering;
- classificação temática;
- tratamento de erros;
- memória conversacional;
- teste de 10 interações;
- painel de contexto da memória;
- documentação TDSP atualizada.

O EcoMonitor Brasil representa uma solução completa de Ciência de Dados aplicada ao contexto ambiental, integrando aquisição, tratamento, análise, Inteligência Artificial e apresentação dos resultados.