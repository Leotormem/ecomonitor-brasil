# Data Summary Report — EcoMonitor Brasil

## Visão Geral

O EcoMonitor Brasil utiliza diferentes fontes de dados ambientais para reunir informações climáticas, notícias ambientais, dados históricos de desmatamento, registros enviados pelo usuário e dados gerados durante as interações conversacionais.

O projeto combina:

- API pública;
- WebScraping com BeautifulSoup;
- coleta dinâmica com Selenium;
- arquivos CSV;
- FastAPI;
- Streamlit;
- modelo local de linguagem;
- memória conversacional;
- análise com Python e Pandas.

Este relatório apresenta as principais fontes, estruturas, tratamentos, validações, usos e limitações dos dados utilizados ao longo do projeto.

---

## 1. Fontes de Dados

| Fonte | Tipo | Método | Uso principal |
|---|---|---|---|
| Open-Meteo | API | Requests | Dados climáticos |
| INPE | Página web | Requests + BeautifulSoup | Notícias ambientais |
| TerraBrasilis / PRODES | Página dinâmica | Selenium + BeautifulSoup | Desmatamento por UF e ano |
| Usuário | Formulário/API | FastAPI POST | Registros ambientais |
| Usuário | Arquivo | Upload CSV | Dados complementares |
| Conversa | Interação | FastAPI + JSON | Memória conversacional |

---

## 2. Open-Meteo

A Open-Meteo é utilizada para obtenção de dados meteorológicos.

Principais indicadores:

- temperatura máxima;
- temperatura mínima;
- precipitação.

A coleta é realizada por meio de requisições HTTP.

Os dados retornados em JSON são organizados em DataFrames com Pandas.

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

Os dados são utilizados principalmente na página Dashboard Climático.

### Limitações

A consulta depende da disponibilidade da API.

Os valores devem ser interpretados de acordo com o período e os campos retornados pela fonte.

---

## 3. Notícias Ambientais — INPE

O INPE é utilizado como fonte de notícias ambientais.

A coleta utiliza:

- Requests;
- BeautifulSoup;
- Pandas.

Principais campos:

| Campo | Descrição |
|---|---|
| titulo | Título da notícia |
| url | Link da notícia |

Arquivo:

`data/processed/noticias_inpe.csv`

Os dados são utilizados na página Radar Ambiental para:

- exibição das notícias;
- contagem de registros;
- análise das palavras mais frequentes;
- geração de nuvem de palavras;
- acesso aos links originais.

### Tratamento

São aplicadas operações como:

- remoção de espaços extras;
- eliminação de registros vazios;
- remoção de duplicidades;
- organização em DataFrame.

### Limitações

Mudanças na estrutura HTML do site podem exigir ajustes no script.

A base utiliza principalmente títulos e URLs, e não o conteúdo completo das notícias.

---

## 4. PRODES / TerraBrasilis

O PRODES/INPE é utilizado como fonte de dados históricos de desmatamento.

Principais campos:

| Campo | Descrição |
|---|---|
| UF | Unidade federativa |
| Ano | Ano de referência |
| Area_km2 | Área desmatada em km² |

Arquivo:

`data/processed/desmatamento_prodes.csv`

Os dados PRODES são uma das fontes principais do projeto porque são utilizados tanto no dashboard quanto na memória conversacional.

---

## 5. Uso de Selenium

A tabela do TerraBrasilis é carregada dinamicamente por JavaScript.

Por esse motivo, Requests e BeautifulSoup sozinhos não conseguem acessar diretamente todo o conteúdo necessário.

O Selenium é utilizado para:

- abrir a página;
- executar o JavaScript;
- aguardar o carregamento da tabela;
- capturar o HTML renderizado.

Depois disso, o BeautifulSoup é utilizado para extrair os dados.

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

## 6. Snapshot do TerraBrasilis

O HTML renderizado é salvo em:

`data/raw/terrabrasilis_prodes_renderizado.html`

Esse arquivo é utilizado para:

- conferência;
- depuração;
- rastreabilidade;
- validação da coleta.

---

## 7. Tratamento dos Dados PRODES

Após a coleta são realizadas etapas de limpeza e transformação.

Entre elas:

- identificação da UF;
- remoção de textos adicionais no nome da UF;
- tratamento do ano;
- remoção da unidade de medida;
- conversão de valores brasileiros;
- criação da coluna `Area_km2`.

Exemplo:

`1.234,56`

é convertido para:

`1234.56`

---

## 8. Validação dos Dados PRODES

Antes de salvar os dados são realizadas verificações.

Entre elas:

- DataFrame não vazio;
- presença das UFs esperadas;
- presença de registros anuais;
- quantidade adequada de registros;
- conversão numérica;
- proteção contra coleta incompleta.

A coleta utilizada no projeto gerou aproximadamente:

- 342 registros;
- 9 unidades federativas.

Esse total pode mudar quando a fonte for atualizada.

---

## 9. Uso dos Dados PRODES

Os dados PRODES são utilizados na página Desmatamento PRODES.

As análises incluem:

- filtro por UF;
- filtro por período;
- maior área desmatada;
- ano de maior desmatamento;
- média anual;
- série histórica;
- comparação entre estados.

Também podem ser consultados através de:

`GET /prodes`

No TP5, os mesmos dados passaram a ser utilizados na funcionalidade de memória conversacional.

---

## 10. Registros Ambientais

A FastAPI permite a entrada de novos registros ambientais.

Campos:

| Campo | Descrição |
|---|---|
| localidade | Local do registro |
| indicador | Indicador ambiental |
| valor | Valor numérico |
| unidade | Unidade de medida |
| fonte | Origem da informação |

Endpoint:

`POST /registros`

Arquivo:

`data/processed/registros_ambientais.csv`

---

## 11. Validação dos Registros

Os dados recebidos são validados com Pydantic.

São verificadas informações como:

- campos obrigatórios;
- tamanho dos textos;
- tipo numérico;
- estrutura da requisição.

Os registros podem ser consultados por:

`GET /registros`

---

## 12. Upload de CSV

A aplicação permite o envio de arquivos CSV pelo usuário.

A página Base de Dados permite:

- carregar arquivos;
- visualizar registros;
- contar linhas e colunas;
- verificar tipos;
- verificar valores nulos;
- gerar estatísticas descritivas;
- realizar download.

---

## 13. Dados Utilizados pelo Modelo Local

No TP4 foi criado um banco específico para avaliação dos modelos de linguagem.

Arquivo:

`data/analisador/banco_de_provas.csv`

O banco contém:

- 30 textos;
- 6 categorias;
- 5 exemplos por categoria.

Categorias:

- queimada;
- desmatamento;
- clima;
- biodiversidade;
- poluicao;
- monitoramento_ambiental.

Os rótulos foram definidos antes da execução dos modelos.

Esse banco foi utilizado para comparar mDeBERTa e Qwen2.5-1.5B-Instruct.

---

## 14. Resultados da Avaliação dos Modelos

### mDeBERTa

- 24 acertos em 30;
- 80,00% de acurácia;
- 3,58 segundos por texto;
- 4,01 segundos de carregamento.

Arquivo:

`data/analisador/resultado_mdeberta.csv`

### Qwen2.5-1.5B-Instruct

- 12 acertos em 30;
- 40,00% de acurácia;
- 6,39 segundos por texto;
- 5,58 segundos de carregamento.

Arquivo:

`data/analisador/resultado_qwen.csv`

O mDeBERTa foi escolhido por apresentar melhor desempenho para a tarefa definida.

---

## 15. Ambiente dos Testes

Os testes foram executados em:

- Intel Core i5-12500H;
- 32 GB de memória RAM;
- NVIDIA GeForce RTX 3060 Laptop GPU disponível;
- Intel Iris Xe Graphics;
- Windows 11.

As medições utilizadas no projeto foram realizadas em CPU.

---

## 16. Classificação de Textos

A rota:

`POST /processar_texto`

recebe um texto ambiental e retorna uma classificação estruturada.

A resposta possui:

- tipo de análise;
- texto;
- categoria sugerida;
- confiança;
- pistas;
- motor utilizado.

A API também possui tratamento para:

- entrada vazia;
- modelo indisponível;
- timeout;
- erro interno.

---

## 17. Dados de Conversa

No TP5 foi adicionada uma nova fonte de dados gerada pelo próprio uso da aplicação: as conversas.

Cada conversa possui:

- ID;
- histórico de mensagens;
- notas de contexto.

Estrutura aproximada:

```json
{
  "id": "identificador",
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

Esses dados são utilizados para manter contexto entre perguntas.

---

## 18. Organização das Conversas

As conversas são armazenadas em:

`data/conversas/`

Cada conversa utiliza um identificador UUID.

O diretório está no `.gitignore`.

As conversas:

- não são enviadas ao GitHub;
- ficam separadas por ID;
- podem ser consultadas;
- podem ser apagadas.

---

## 19. Uso da Memória Conversacional

A memória utiliza notas estruturadas para manter apenas informações relevantes.

Principais informações mantidas:

- estados citados;
- estado atual;
- ano atual;
- ano anterior;
- último tipo de consulta.

Isso permite responder perguntas contextuais sem exigir que o usuário repita todas as informações.

Exemplos:

- `E no ano anterior?`
- `Quanto ele caiu?`
- `E o Acre?`
- `E em 2024?`
- `Compare com 2025.`
- `Qual foi o primeiro estado que eu perguntei?`

---

## 20. Dados e Cálculos da Conversa

A memória não inventa os valores ambientais.

Os valores são obtidos diretamente de:

`data/processed/desmatamento_prodes.csv`

Os cálculos são realizados com Python e Pandas.

Exemplos de cálculos:

- maior desmatamento por ano;
- valor de uma UF em determinado ano;
- diferença entre dois anos;
- variação percentual.

A memória é utilizada para decidir qual UF e quais anos devem ser utilizados na consulta.

---

## 21. Teste de 10 Interações

Foi realizado um teste completo de memória com 10 perguntas sequenciais.

Sequência:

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
- 20 mensagens armazenadas;
- 2 estados mantidos na memória;
- contexto preservado ao longo da sequência;
- recuperação correta da primeira UF citada.

Resposta final:

`O primeiro estado registrado na memória desta conversa foi Pará.`

---

## 22. Uso de Session State

O `st.session_state` é utilizado na interface Streamlit para preservar:

- ID da conversa;
- mensagens visíveis;
- notas de contexto.

Isso permite manter a experiência de conversa durante a sessão do usuário.

---

## 23. Cache

A aplicação utiliza `st.cache_data` em pontos apropriados para evitar leituras e processamentos repetitivos.

O cache melhora:

- desempenho;
- tempo de carregamento;
- experiência do usuário.

---

## 24. FastAPI

A FastAPI funciona como camada de acesso aos dados e serviços.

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

## 25. Integração Streamlit e FastAPI

O Streamlit utiliza a FastAPI para consultar dados e enviar mensagens.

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
PRODES
   ↓
Pandas
   ↓
Resposta
   ↓
Streamlit
```

A página Conversa Ambiental mostra:

- histórico;
- UF atual;
- ano atual;
- ano anterior;
- UFs citadas;
- último tipo de consulta.

---

## 26. Organização dos Arquivos

### `data/raw/`

Dados brutos e snapshots.

### `data/processed/`

Dados tratados.

Principais arquivos:

- `noticias_inpe.csv`;
- `desmatamento_prodes.csv`;
- `registros_ambientais.csv`.

### `data/analisador/`

Dados utilizados na avaliação dos modelos.

Principais arquivos:

- `banco_de_provas.csv`;
- `resultado_mdeberta.csv`;
- `resultado_qwen.csv`.

### `data/conversas/`

Arquivos temporários de memória conversacional.

Esse diretório não é versionado no Git.

---

## 27. Qualidade dos Dados

### Open-Meteo

- resposta válida;
- presença dos indicadores;
- estrutura temporal.

### Notícias INPE

- título não vazio;
- URL válida;
- remoção de duplicidades.

### PRODES

- DataFrame não vazio;
- UFs esperadas;
- linhas anuais;
- valores numéricos;
- proteção contra coleta incompleta.

### Registros Ambientais

- validação Pydantic;
- campos obrigatórios;
- tipos corretos.

### Banco de Provas

- 30 exemplos;
- 6 categorias;
- 5 registros por categoria;
- rótulos definidos antes dos testes.

### Conversas

- ID validado;
- histórico separado por conversa;
- notas estruturadas;
- exclusão disponível;
- diretório fora do Git.

---

## 28. Persistência

Os registros ambientais são armazenados em CSV.

As conversas são armazenadas em arquivos locais JSON.

Essa abordagem é suficiente para o escopo acadêmico atual.

Para cenários maiores, uma evolução futura pode utilizar banco de dados.

Possibilidades:

- PostgreSQL;
- SQLite;
- outro sistema relacional.

---

## 29. Produção

A aplicação Streamlit está publicada no Streamlit Community Cloud.

A FastAPI está publicada no Render.

A integração pública é utilizada para as funcionalidades compatíveis com o ambiente hospedado.

O modelo local não é carregado no Render devido às limitações de recursos do plano gratuito.

As funcionalidades de IA local e os testes completos de memória são executados no ambiente local.

---

## 30. Limitações

As principais limitações atuais são:

- dependência de fontes externas;
- mudanças no HTML podem afetar o WebScraping;
- alterações no TerraBrasilis podem exigir ajustes no Selenium;
- a coleta PRODES precisa ser executada novamente para atualização;
- arquivos CSV não são ideais para alto volume;
- armazenamento do Render gratuito é efêmero;
- a base de notícias contém principalmente títulos e links;
- o modelo local possui custo computacional;
- o modelo local depende da máquina utilizada;
- conversas são armazenadas em arquivos locais;
- a memória atual utiliza regras específicas para o domínio PRODES;
- perguntas fora dos padrões implementados podem não ser reconhecidas.

---

## 31. Ciclo de Ciência de Dados

O fluxo geral do projeto pode ser representado por:

```text
Problema ambiental
        ↓
Coleta
        ↓
API / WebScraping / Selenium
        ↓
Dados brutos
        ↓
Limpeza e preparação
        ↓
Pandas
        ↓
Análise e métricas
        ↓
FastAPI
        ↓
IA e memória
        ↓
Streamlit
        ↓
Visualização e interação
        ↓
Insights
```

---

## 32. Uso dos Dados no Contexto ESG e ODS

Os dados climáticos ajudam a acompanhar indicadores relacionados ao ODS 13.

Os dados de desmatamento ajudam a acompanhar aspectos relacionados ao ODS 15.

A integração desses dados em uma única aplicação facilita:

- consulta;
- comparação;
- análise histórica;
- interpretação;
- comunicação dos resultados.

A memória conversacional permite que o usuário explore os dados de forma mais simples, fazendo perguntas sequenciais sem precisar repetir todo o contexto.

---

## Conclusão

O EcoMonitor Brasil utiliza diferentes formas de aquisição e tratamento de dados para construir uma visão integrada de informações ambientais.

A Open-Meteo fornece dados por API.

O INPE fornece notícias coletadas por WebScraping.

O TerraBrasilis fornece dados dinâmicos coletados com Selenium e BeautifulSoup.

A FastAPI disponibiliza os dados e serviços.

O modelo local permite classificação temática de textos.

A memória conversacional permite realizar consultas contextuais sobre os dados PRODES.

O Streamlit concentra visualização e interação.

A estrutura final do projeto separa:

- aquisição;
- armazenamento;
- processamento;
- análise;
- API;
- IA;
- memória;
- visualização.

Dessa forma, o projeto demonstra o ciclo completo de Ciência de Dados aplicado a um problema ambiental relacionado a ESG e aos ODS 13 e 15.