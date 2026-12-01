# CRISP-DM — EcoMonitor Brasil

## Visão Geral

O EcoMonitor Brasil utiliza o processo CRISP-DM como referência para organizar o ciclo de Ciência de Dados aplicado ao monitoramento ambiental.

As seis etapas do CRISP-DM são:

1. entendimento do negócio;
2. entendimento dos dados;
3. preparação dos dados;
4. modelagem;
5. avaliação;
6. implantação.

O projeto percorreu essas etapas de forma iterativa, incorporando novas fontes, técnicas e funcionalidades ao longo do desenvolvimento.

---

## 1. Entendimento do Negócio

### Problema

Dados ambientais relevantes estão distribuídos em diferentes fontes públicas.

Isso dificulta:

- acesso às informações;
- comparação entre indicadores;
- análise histórica;
- identificação de tendências;
- comunicação dos resultados.

### Solução Proposta

Criar uma plataforma capaz de reunir e apresentar dados ambientais de diferentes fontes em uma interface única.

A solução final inclui:

- dados climáticos;
- notícias ambientais;
- desmatamento PRODES;
- visualizações;
- API própria;
- classificação de textos;
- memória conversacional;
- modelo de linguagem local.

### Contexto ESG

O projeto está relacionado principalmente ao pilar:

**Environmental (E).**

### ODS Relacionados

- ODS 13 — Ação Contra a Mudança Global do Clima;
- ODS 15 — Vida Terrestre.

### Público-Alvo

- gestores públicos;
- órgãos ambientais;
- organizações não governamentais;
- pesquisadores;
- instituições acadêmicas;
- empresas interessadas em ESG;
- estudantes;
- cidadãos interessados em sustentabilidade.

---

## 2. Entendimento dos Dados

Foram utilizadas diferentes fontes de dados.

### Open-Meteo

Método:

- API REST;
- Requests.

Indicadores:

- temperatura máxima;
- temperatura mínima;
- precipitação.

### INPE

Método:

- Web Scraping;
- Requests;
- BeautifulSoup.

Dados:

- títulos de notícias ambientais;
- links.

### TerraBrasilis / PRODES

Método:

- Selenium;
- BeautifulSoup;
- Pandas.

Dados principais:

- UF;
- Ano;
- Area_km2.

O uso de Selenium foi necessário porque a tabela do TerraBrasilis é carregada dinamicamente através de JavaScript.

### Dados Gerados pelo Projeto

Também foram utilizados:

- registros ambientais enviados pela API;
- banco de provas para avaliação de modelos;
- histórico das conversas;
- notas estruturadas de memória.

---

## 3. Preparação dos Dados

Os dados coletados passaram por diferentes processos de preparação.

### Dados Climáticos

Os dados da Open-Meteo são recebidos em JSON e transformados em estruturas adequadas para análise e visualização.

### Notícias

As notícias passam por:

- extração;
- limpeza de texto;
- remoção de registros vazios;
- remoção de duplicidades;
- organização em DataFrame.

### PRODES

Os dados passam por:

- captura do HTML renderizado;
- identificação das UFs;
- extração de anos;
- remoção de textos adicionais;
- tratamento de números no formato brasileiro;
- conversão para valores numéricos;
- criação da coluna `Area_km2`;
- validação antes da gravação.

O conjunto processado possui aproximadamente:

- 342 registros;
- 9 unidades federativas;
- série histórica até 2025.

### Arquivos Processados

Entre os arquivos utilizados estão:

`data/processed/noticias_inpe.csv`

`data/processed/desmatamento_prodes.csv`

`data/processed/registros_ambientais.csv`

---

## 4. Modelagem

A etapa de modelagem incluiu Inteligência Artificial e análise determinística.

### Classificação Ambiental

Foi criado um banco de provas com:

- 30 textos;
- 6 categorias;
- 5 exemplos por categoria.

Foram avaliados dois modelos.

### mDeBERTa

Modelo:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

Resultado:

- 24 acertos em 30;
- 80% de acurácia;
- 3,58 segundos por texto.

### Qwen2.5-1.5B-Instruct

Resultado na tarefa de classificação:

- 12 acertos em 30;
- 40% de acurácia;
- 6,39 segundos por texto.

O mDeBERTa foi escolhido para classificação devido ao melhor desempenho.

---

## Modelagem da Conversa Ambiental

No TP5 foi implementada uma memória conversacional.

A estratégia utilizada foi:

**o painel calcula; o modelo conversa.**

Python e Pandas são responsáveis pelos cálculos.

O Qwen2.5-1.5B-Instruct transforma os fatos calculados em respostas naturais.

Fluxo:

```text
Pergunta
   ↓
Memória
   ↓
PRODES
   ↓
Python / Pandas
   ↓
Fato calculado
   ↓
Qwen2.5-1.5B-Instruct
   ↓
Resposta
```

A memória mantém:

- UF atual;
- ano atual;
- ano anterior;
- UFs citadas;
- último tipo de consulta;
- histórico de mensagens.

---

## 5. Avaliação

A avaliação ocorreu em diferentes níveis.

### Avaliação dos Modelos

O mDeBERTa foi avaliado em banco rotulado previamente e atingiu:

**80% de acurácia.**

A meta definida para classificação foi de pelo menos 70%.

A meta foi atingida.

### Avaliação da Memória

Foi realizado um teste com 10 interações consecutivas.

O teste verificou:

- troca de estado;
- troca de ano;
- comparação histórica;
- referências contextuais;
- recuperação de informações anteriores.

Resultado:

- 10 perguntas;
- 10 respostas;
- 20 mensagens armazenadas;
- contexto preservado até o final.

### Avaliação Técnica

Foram verificados:

- endpoints FastAPI;
- Response Models;
- entrada inválida;
- erro 503;
- erro 504;
- erro 500;
- upload e download;
- cache;
- estado de sessão;
- integração Streamlit/FastAPI.

### Validação do Ambiente

Ambiente final:

- Python 3.13.5;
- Git 2.53.0.windows.1;
- Windows 11.

O comando:

```powershell
pip check
```

retornou:

```text
No broken requirements found.
```

---

## 6. Implantação

A aplicação foi disponibilizada em diferentes ambientes.

### Streamlit Community Cloud

Aplicação:

https://ecomonitor-brasil-wqhkx2ffy8cqvappehedvjy.streamlit.app/

### Render

API:

https://ecomonitor-api-7pvm.onrender.com

Swagger:

https://ecomonitor-api-7pvm.onrender.com/docs

### GitHub

Repositório:

https://github.com/Leotormem/ecomonitor-brasil

---

## Limitações da Implantação

O plano gratuito do Render possui recursos limitados.

Por esse motivo, os modelos locais de maior custo computacional não são carregados no ambiente público.

As funcionalidades completas de IA local são executadas localmente.

A API pública continua oferecendo as funcionalidades compatíveis com o ambiente hospedado.

---

## Iteração do Processo

O desenvolvimento não ocorreu de forma totalmente linear.

Ao longo do projeto, resultados de uma etapa levaram a ajustes em etapas anteriores.

Exemplos:

- a página dinâmica do TerraBrasilis exigiu mudança da estratégia de coleta para Selenium;
- os resultados do benchmark influenciaram a escolha do modelo;
- testes de memória levaram ao refinamento das regras contextuais;
- feedbacks do professor levaram a melhorias de documentação, tratamento de erros e experiência do usuário.

Esse comportamento iterativo é compatível com o uso prático do CRISP-DM.

---

## Resultado Final

O EcoMonitor Brasil percorreu o ciclo completo:

```text
Problema de negócio
        ↓
Entendimento dos dados
        ↓
Coleta
        ↓
Preparação
        ↓
Análise
        ↓
Modelagem
        ↓
Avaliação
        ↓
Implantação
        ↓
Interação com o usuário
```

A solução final reúne Ciência de Dados, visualização, APIs, Web Scraping, Selenium, Inteligência Artificial e memória conversacional em uma única plataforma ambiental.

---

## Conclusão

A utilização do CRISP-DM permitiu estruturar o desenvolvimento do EcoMonitor Brasil desde a definição do problema ambiental até a publicação da solução.

As etapas foram aplicadas de forma iterativa e conectadas aos artefatos TDSP do projeto.

O resultado demonstra o ciclo completo de Ciência de Dados aplicado a um problema relacionado ao pilar Environmental do ESG e aos ODS 13 e 15 da Agenda 2030.