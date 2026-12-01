# EcoMonitor Brasil

Plataforma Inteligente para Monitoramento de Indicadores Ambientais e Sustentabilidade.

O EcoMonitor Brasil é uma aplicação desenvolvida em Python e Streamlit para integrar, organizar, analisar e visualizar diferentes tipos de dados ambientais.

O projeto utiliza dados climáticos, notícias ambientais, informações históricas de desmatamento, registros enviados pelo usuário, uma API própria em FastAPI e recursos de Inteligência Artificial.

Na etapa final do projeto foi integrada uma funcionalidade de memória conversacional com modelo de linguagem local, permitindo realizar perguntas sequenciais sobre os dados do PRODES mantendo o contexto entre as interações.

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
- Dashboard Climático;
- integração com Open-Meteo;
- WebScraping de notícias ambientais;
- coleta dinâmica com Selenium;
- análise textual;
- nuvem de palavras;
- dados históricos PRODES;
- upload e download de CSV;
- FastAPI;
- endpoints GET e POST;
- integração Streamlit/FastAPI;
- classificação ambiental com modelo local;
- Prompt Engineering;
- validação com Pydantic;
- tratamento de erros HTTP;
- memória conversacional;
- modelo generativo local na conversa;
- painel visual do contexto da memória;
- consultas contextuais sobre dados PRODES;
- deploy do Streamlit e da API.

---

## Páginas da Aplicação

### Início

Apresenta uma visão geral do projeto, seus objetivos, ESG e ODS.

### Dashboard Climático

Permite consultar dados meteorológicos.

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
- contagem;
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

Permite conversar com os dados PRODES mantendo contexto entre várias interações.

Exemplos:

- `Qual estado teve maior desmatamento em 2025?`
- `E no ano anterior?`
- `Quanto ele caiu?`
- `E o Acre?`
- `E em 2024?`
- `Compare com 2025.`
- `Volte para o Pará.`

A página apresenta também o estado da memória:

- UF atual;
- ano atual;
- ano anterior;
- quantidade de UFs citadas;
- estados lembrados;
- último tipo de consulta.

Durante o processamento local do modelo, a interface apresenta uma mensagem de carregamento para melhorar a experiência do usuário.

### API EcoMonitor

Demonstra a integração da aplicação Streamlit com a API desenvolvida em FastAPI.

### Base de Dados

Permite:

- upload de CSV;
- visualização;
- análise de tipos;
- valores nulos;
- estatísticas;
- download.

### Sobre

Apresenta informações gerais sobre o projeto, tecnologias, ESG e ODS.

---

## Fontes de Dados

### Open-Meteo

Utilizada para dados meteorológicos.

Tecnologias:

- API REST;
- Requests;
- Pandas.

### INPE

Utilizado como fonte de notícias ambientais.

Tecnologias:

- Requests;
- BeautifulSoup.

Arquivo:

`data/processed/noticias_inpe.csv`

### PRODES / TerraBrasilis / INPE

Utilizado como fonte de dados históricos de desmatamento.

Principais campos:

- UF;
- Ano;
- Area_km2.

Arquivo:

`data/processed/desmatamento_prodes.csv`

Snapshot:

`data/raw/terrabrasilis_prodes_renderizado.html`

---

## Coleta com Selenium

A coleta PRODES utiliza Selenium porque a tabela é carregada dinamicamente por JavaScript.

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

---

## Inteligência Artificial — TP4

No TP4 foi integrada uma funcionalidade de classificação temática de textos ambientais.

A tarefa escolhida foi classificação zero-shot.

Categorias:

- queimada;
- desmatamento;
- clima;
- biodiversidade;
- poluicao;
- monitoramento_ambiental.

---

## Modelos Avaliados no TP4

Foi criado um banco de provas com 30 textos ambientais rotulados manualmente.

Arquivo:

`data/analisador/banco_de_provas.csv`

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

Para classificação ambiental, o mDeBERTa foi escolhido por apresentar melhor desempenho.

---

## Ambiente dos Testes de IA

Os benchmarks foram executados em:

- Intel Core i5-12500H;
- 32 GB de memória RAM;
- NVIDIA GeForce RTX 3060 Laptop GPU disponível;
- Intel Iris Xe Graphics;
- Windows 11.

As medições registradas foram executadas em CPU.

---

## Ambiente Validado

O ambiente utilizado para a execução final do projeto foi validado com:

- Python 3.13.5;
- Git 2.53.0.windows.1;
- ambiente virtual `.venv`;
- dependências Python verificadas com `pip check`.

Comando utilizado:

```powershell
pip check
```

Resultado obtido:

```text
No broken requirements found.
```

Isso indica que, no ambiente utilizado para a validação final, não foram identificadas dependências quebradas ou incompatíveis entre os pacotes instalados.

Também foi realizada a conferência do Git:

```powershell
git --version
```

Resultado:

```text
git version 2.53.0.windows.1
```

A versão do Python utilizada foi conferida com:

```powershell
python --version
```

Resultado:

```text
Python 3.13.5
```

---

## Memória Conversacional — TP5

No TP5 foi escolhida a opção:

**Memória Conversacional com LLMs.**

Cada conversa possui:

- identificador UUID;
- histórico de mensagens;
- UF atual;
- ano atual;
- ano anterior;
- UFs citadas;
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

## Estratégia da Conversa

A implementação segue o princípio:

**o painel calcula; o modelo conversa.**

Os dados e cálculos são produzidos por Python e Pandas.

O modelo generativo não é responsável por calcular os valores ambientais.

Fluxo:

```text
Pergunta do usuário
        ↓
Memória contextual
        ↓
Python / Pandas
        ↓
Dados PRODES
        ↓
Fato calculado
        ↓
Qwen2.5-1.5B-Instruct
        ↓
Resposta conversacional
```

Isso reduz o risco de o modelo inventar valores.

---

## Modelo Conversacional

O modelo utilizado para geração da resposta conversacional é:

`Qwen/Qwen2.5-1.5B-Instruct`

Ele é executado localmente através da biblioteca Transformers.

O modelo recebe:

- pergunta do usuário;
- fato calculado pelo sistema;
- UF atual;
- ano atual;
- ano anterior;
- UFs anteriormente citadas.

O prompt determina que o modelo:

- use somente o fato informado;
- não invente dados;
- não altere números;
- não altere anos;
- não altere estados;
- responda em português;
- produza uma resposta curta e natural.

---

## Exemplo de Integração LLM

A FastAPI retorna separadamente o fato calculado e o motor utilizado.

Exemplo:

```json
{
  "resposta": "O estado que teve maior desmatamento em 2025 foi o Pará, com 2064.00 km².",
  "fato_calculado": "Em 2025, o estado com maior área desmatada foi Pará, com 2064.00 km².",
  "motor_conversa": "Qwen2.5-1.5B-Instruct-local"
}
```

Dessa forma é possível demonstrar que:

- Python/Pandas calculou o resultado;
- o modelo local gerou a resposta em linguagem natural.

---

## Fallback da Conversa

Caso o modelo generativo apresente falha, a API não interrompe a funcionalidade.

O sistema retorna diretamente o fato calculado pelo Python.

Nesse caso:

```text
motor_conversa = python-fallback
```

Essa estratégia melhora a robustez da aplicação.

---

## Teste de Memória

Foi realizado um teste com 10 interações sequenciais:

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
- contexto mantido;
- Pará e Acre preservados na memória;
- recuperação correta da primeira UF citada.

Resposta final:

`O primeiro estado registrado na memória desta conversa foi Pará.`

---

## Persistência das Conversas

As conversas são armazenadas em:

`data/conversas/`

Esse diretório está incluído no `.gitignore`.

As conversas:

- possuem ID próprio;
- são separadas;
- podem ser consultadas;
- podem ser apagadas;
- não são enviadas ao GitHub.

---

## FastAPI

Arquivo:

`api/main.py`

Principais endpoints:

- `GET /`
- `GET /prodes`
- `GET /noticias`
- `POST /registros`
- `GET /registros`
- `POST /processar_texto`
- `POST /conversas`
- `GET /conversas/{conversa_id}`
- `POST /conversas/{conversa_id}/mensagens`
- `DELETE /conversas/{conversa_id}`

---

## POST /processar_texto

Utiliza mDeBERTa para classificação ambiental.

Possui tratamento para:

- entrada vazia;
- entrada inválida;
- modelo indisponível — 503;
- timeout — 504;
- erro interno — 500.

---

## POST /conversas/{conversa_id}/mensagens

Processa uma pergunta contextual.

O fluxo combina:

- memória;
- dados PRODES;
- Pandas;
- Qwen local.

A resposta inclui:

- resposta conversacional;
- fato calculado;
- motor utilizado;
- histórico;
- notas da memória.

---

## Download dos Modelos Locais

O projeto utiliza dois modelos locais do Hugging Face.

### mDeBERTa

Utilizado para classificação temática de textos ambientais.

Modelo:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

### Qwen2.5-1.5B-Instruct

Utilizado para geração das respostas da memória conversacional.

Modelo:

`Qwen/Qwen2.5-1.5B-Instruct`

Antes de executar as funcionalidades de IA local, instale as dependências:

```powershell
pip install -r requirements-llm.txt
```

Depois faça o download dos dois modelos:

```powershell
python -m src.baixar_modelo
```

O script baixa:

- tokenizer e pesos do mDeBERTa;
- tokenizer e pesos do Qwen2.5-1.5B-Instruct.

Os arquivos são armazenados no cache local do Hugging Face.

Após o download inicial, o projeto utiliza:

`local_files_only=True`

Isso permite que os modelos sejam carregados localmente sem necessidade de novo download durante a execução.

O primeiro download pode levar alguns minutos dependendo da conexão e do hardware.

Para utilizar todas as funcionalidades de IA, especialmente a Conversa Ambiental, os dois modelos devem estar disponíveis no cache local antes de iniciar a API.

---

## Como Executar Localmente

### 1. Criar ambiente virtual

```powershell
python -m venv .venv
```

### 2. Ativar o ambiente virtual

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar dependências principais

```powershell
pip install -r requirements.txt
```

### 4. Instalar dependências da API

```powershell
pip install -r requirements-api.txt
```

### 5. Instalar dependências de IA

```powershell
pip install -r requirements-llm.txt
```

### 6. Baixar os modelos locais

```powershell
python -m src.baixar_modelo
```

Esse comando deve ser executado pelo menos uma vez antes de utilizar localmente as funcionalidades que dependem dos modelos.

### 7. Validar as dependências

```powershell
pip check
```

O resultado esperado é:

```text
No broken requirements found.
```

### 8. Executar a FastAPI

```powershell
uvicorn api.main:app
```

A API local ficará disponível em:

`http://127.0.0.1:8000`

A documentação Swagger ficará disponível em:

`http://127.0.0.1:8000/docs`

### 9. Executar o Streamlit

Abra outro terminal, ative o mesmo ambiente virtual e execute:

```powershell
streamlit run app/app.py
```

A aplicação normalmente ficará disponível em:

`http://localhost:8501`

A FastAPI deve permanecer em execução enquanto a aplicação Streamlit utiliza as funcionalidades locais de API e memória conversacional.

---

## Teste Automático da Memória

Com a API rodando:

```powershell
python -m src.analysis.testar_memoria_api
```

Resultado esperado:

```text
Mensagens armazenadas: 20
UFs citadas:
['Pará', 'Acre']
```

---

## Produção

A aplicação Streamlit está publicada no Streamlit Community Cloud.

A FastAPI está publicada no Render.

Por limitações do plano gratuito, os modelos locais não são carregados no ambiente Render.

Os testes completos de IA local e memória com Qwen são executados no ambiente local.

---

## Metodologia

O projeto utiliza princípios de:

- CRISP-DM;
- TDSP.

O ciclo contempla:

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

## ESG e ODS

Pilar principal:

**Environmental (E)**

ODS:

- ODS 13 — Ação Contra a Mudança Global do Clima;
- ODS 15 — Vida Terrestre.

---

## Limitações

- dependência de fontes externas;
- mudanças no HTML podem afetar o WebScraping;
- alterações no TerraBrasilis podem exigir ajustes no Selenium;
- CSV não é ideal para grande escala;
- armazenamento do Render gratuito é efêmero;
- os modelos locais possuem custo computacional;
- as conversas utilizam persistência local;
- a memória atual é especializada no domínio PRODES;
- perguntas fora dos padrões implementados podem não ser interpretadas;
- a execução completa do LLM depende do ambiente local.

---

## Status Atual

O projeto possui:

- coleta por APIs;
- WebScraping;
- Selenium;
- preparação de dados;
- análise;
- dashboards;
- FastAPI;
- deploy;
- modelo local de classificação;
- modelo generativo local;
- Prompt Engineering;
- memória conversacional;
- tratamento de erros;
- fallback;
- teste de 10 interações;
- painel visual da memória;
- documentação TDSP atualizada;
- script único para download dos modelos locais;
- ambiente Python validado com `pip check`.

---

## Conclusão

O EcoMonitor Brasil demonstra o ciclo completo de Ciência de Dados aplicado ao contexto ambiental.

A solução combina aquisição, preparação, análise, APIs, dashboards e Inteligência Artificial.

Na etapa final, a memória conversacional permite explorar os dados PRODES de forma sequencial e contextualizada, enquanto o Python e o Pandas mantêm a responsabilidade pelos cálculos e o Qwen2.5-1.5B-Instruct transforma os fatos obtidos em respostas naturais.

O ambiente final também foi validado quanto à consistência das dependências, reforçando a reprodutibilidade da solução.

Essa separação melhora a confiabilidade da aplicação e demonstra uma integração prática entre Ciência de Dados, Prompt Engineering e modelos de linguagem.