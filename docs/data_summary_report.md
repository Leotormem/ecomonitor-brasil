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
- modelos de linguagem locais;
- Prompt Engineering;
- Git e GitHub.

A solução final combina coleta, preparação, análise, visualização, API, Inteligência Artificial, memória conversacional e deploy.

---

## 1. Fontes de Dados

| Fonte | Tipo | Método | Uso |
|---|---|---|---|
| Open-Meteo | API | Requests | Dados climáticos |
| INPE | Web | Requests + BeautifulSoup | Notícias ambientais |
| TerraBrasilis / PRODES | Página dinâmica | Selenium + BeautifulSoup | Desmatamento |
| Usuário | API | FastAPI | Registros ambientais |
| Usuário | CSV | Streamlit | Dados complementares |
| Conversa | JSON | FastAPI | Memória conversacional |

---

## 2. Open-Meteo

A Open-Meteo é utilizada para obtenção de dados meteorológicos.

Indicadores principais:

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

Os dados são utilizados no Dashboard Climático.

---

## 3. INPE

O INPE é utilizado como fonte de notícias ambientais.

Dados principais:

- título;
- URL.

Arquivo:

`data/processed/noticias_inpe.csv`

Uso:

- Radar Ambiental;
- contagem de notícias;
- análise textual;
- nuvem de palavras;
- acesso às fontes originais.

O tratamento inclui:

- remoção de registros vazios;
- limpeza de texto;
- eliminação de duplicidades;
- organização em DataFrame.

---

## 4. PRODES / TerraBrasilis

O PRODES é a principal fonte de dados históricos de desmatamento utilizada pelo projeto.

Campos:

| Campo | Descrição |
|---|---|
| UF | Unidade federativa |
| Ano | Ano de referência |
| Area_km2 | Área desmatada em km² |

Arquivo:

`data/processed/desmatamento_prodes.csv`

Os dados são utilizados tanto no dashboard quanto na memória conversacional.

---

## 5. Coleta Dinâmica com Selenium

A tabela do TerraBrasilis é carregada dinamicamente por JavaScript.

Por esse motivo, foi utilizado Selenium para:

- abrir a página;
- executar o JavaScript;
- aguardar o carregamento dos dados;
- capturar o HTML renderizado.

Depois disso, o BeautifulSoup realiza a extração dos dados.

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

## 6. Snapshot da Coleta

O HTML renderizado é armazenado em:

`data/raw/terrabrasilis_prodes_renderizado.html`

O snapshot é utilizado para:

- rastreabilidade;
- conferência;
- depuração;
- validação da coleta.

---

## 7. Tratamento dos Dados PRODES

Após a coleta são executadas etapas de limpeza e transformação.

Entre elas:

- identificação da UF;
- limpeza dos textos;
- extração do ano;
- remoção da unidade de medida;
- conversão do formato numérico brasileiro;
- criação da coluna `Area_km2`.

Exemplo:

`1.234,56`

é convertido para:

`1234.56`

---

## 8. Validação PRODES

Antes de salvar os dados são verificadas condições como:

- DataFrame não vazio;
- presença das UFs esperadas;
- presença de linhas anuais;
- conversão numérica;
- quantidade mínima de registros;
- proteção contra coleta incompleta.

A coleta utilizada no projeto possui aproximadamente:

- 342 registros;
- 9 unidades federativas;
- série histórica até 2025.

---

## 9. Uso dos Dados PRODES

Os dados são utilizados em:

- página Desmatamento PRODES;
- `GET /prodes`;
- memória conversacional;
- cálculos da Conversa Ambiental.

Consultas e análises disponíveis:

- maior área desmatada;
- ano de maior desmatamento;
- média anual;
- série histórica;
- comparação entre estados;
- valor de uma UF em determinado ano;
- comparação entre anos;
- diferença absoluta;
- variação percentual.

---

## 10. Visualizações PRODES

A página Desmatamento PRODES apresenta visualizações destinadas a facilitar a interpretação dos dados.

Entre elas:

- indicadores numéricos;
- evolução histórica do desmatamento;
- comparação entre estados;
- filtros por UF;
- filtros por período;
- seleção do ano para comparação.

Essas visualizações ajudam a identificar:

- períodos de maior desmatamento;
- tendências históricas;
- diferenças entre unidades federativas;
- variações temporais.

---

## 11. Registros Ambientais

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

## 12. Validação com Pydantic

A FastAPI utiliza Pydantic para validar:

- estrutura das requisições;
- campos obrigatórios;
- tipos;
- tamanhos;
- respostas estruturadas.

A aplicação utiliza Response Models para garantir respostas consistentes.

---

## 13. Banco de Provas de IA

Arquivo:

`data/analisador/banco_de_provas.csv`

O banco possui:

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

Os rótulos foram definidos antes dos testes para reduzir viés na avaliação.

---

## 14. Resultados do mDeBERTa

Arquivo:

`data/analisador/resultado_mdeberta.csv`

Resultado:

- 24 acertos em 30;
- 80% de acurácia;
- 3,58 segundos por texto;
- 4,01 segundos de carregamento.

A meta de classificação definida no projeto foi de pelo menos 70% de acurácia.

O modelo superou essa meta.

---

## 15. Resultados do Qwen na Classificação

Arquivo:

`data/analisador/resultado_qwen.csv`

Resultado:

- 12 acertos em 30;
- 40% de acurácia;
- 6,39 segundos por texto;
- 5,58 segundos de carregamento.

O Qwen não foi escolhido para a tarefa de classificação.

O mDeBERTa apresentou melhor desempenho e menor tempo médio.

---

## 16. Escolha do Modelo de Classificação

A escolha do modelo considerou:

- desempenho;
- custo computacional;
- tempo de carregamento;
- tempo de inferência;
- acessibilidade local;
- possibilidade de execução offline.

Modelo escolhido:

`MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`

A justificativa detalhada está disponível em:

`docs/escolha_do_modelo.md`

---

## 17. Ambiente dos Testes

Os testes foram realizados em:

- Intel Core i5-12500H;
- 32 GB de memória RAM;
- NVIDIA GeForce RTX 3060 Laptop GPU disponível;
- Intel Iris Xe Graphics;
- Windows 11.

As medições registradas foram realizadas em CPU.

---

## 18. Ambiente Final Validado

A execução final foi validada com:

- Python 3.13.5;
- Git 2.53.0.windows.1;
- ambiente virtual `.venv`.

A consistência das dependências foi verificada com:

```powershell
pip check
```

Resultado:

```text
No broken requirements found.
```

Isso indica que o ambiente utilizado na validação final não apresentou dependências quebradas.

---

## 19. Download dos Modelos Locais

O projeto utiliza dois modelos do Hugging Face:

### mDeBERTa

Utilizado para classificação ambiental.

### Qwen2.5-1.5B-Instruct

Utilizado para geração de respostas conversacionais.

Os modelos podem ser baixados através de:

```powershell
python -m src.baixar_modelo
```

O script realiza o download de:

- tokenizer do mDeBERTa;
- pesos do mDeBERTa;
- tokenizer do Qwen;
- pesos do Qwen.

Após o download, o projeto utiliza:

`local_files_only=True`

permitindo execução local sem novo download.

---

## 20. Uso do Qwen no TP5

Apesar do desempenho inferior na classificação, o Qwen2.5-1.5B-Instruct foi utilizado em outra tarefa:

**geração de resposta conversacional baseada em fatos já calculados.**

Nesse cenário, o modelo não realiza os cálculos ambientais.

Ele recebe um fato estruturado e gera uma resposta natural.

---

## 21. Separação entre Cálculo e Linguagem

A solução segue o princípio:

**o painel calcula; o modelo conversa.**

### Python / Pandas

Responsável por:

- ler os dados PRODES;
- filtrar;
- comparar;
- calcular;
- produzir o fato.

### Memória

Responsável por:

- UF atual;
- ano atual;
- ano anterior;
- UFs citadas;
- histórico.

### Qwen

Responsável por:

- transformar o fato calculado em linguagem natural.

Fluxo:

```text
Pergunta
   ↓
Memória contextual
   ↓
PRODES
   ↓
Python / Pandas
   ↓
Fato calculado
   ↓
Qwen
   ↓
Resposta
```

---

## 22. Prompt Engineering

O prompt utilizado na conversa informa ao modelo:

- utilizar somente o fato fornecido;
- não inventar dados;
- não alterar números;
- não alterar anos;
- não alterar estados;
- responder em português;
- ser objetivo;
- não explicar detalhes internos do sistema.

Essa abordagem reduz o risco de alucinações.

---

## 23. Exemplo de Integração LLM

Pergunta:

`Qual estado teve maior desmatamento em 2025?`

Fato calculado:

`Em 2025, o estado com maior área desmatada foi Pará, com 2064.00 km².`

Motor:

`Qwen2.5-1.5B-Instruct-local`

Resposta:

`O estado que teve maior desmatamento em 2025 foi o Pará, com 2064.00 km².`

A API retorna separadamente:

- resposta;
- fato calculado;
- motor utilizado.

---

## 24. Dados da Memória

Cada conversa possui estrutura semelhante a:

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

## 25. Armazenamento das Conversas

Diretório:

`data/conversas/`

Características:

- um arquivo por conversa;
- identificador UUID;
- histórico;
- notas estruturadas;
- exclusão disponível;
- diretório fora do Git.

---

## 26. Teste de Memória Conversacional

Foi realizado um teste com 10 interações consecutivas:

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
- contexto preservado;
- Pará e Acre mantidos na memória;
- recuperação correta da primeira UF citada.

---

## 27. FastAPI

A FastAPI disponibiliza os dados e serviços do projeto.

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

A documentação automática é disponibilizada através do Swagger.

---

## 28. Tratamento de Erros

A API possui tratamento para diferentes cenários.

Entre os códigos utilizados estão:

- 404 — recurso não encontrado;
- 422 — entrada inválida;
- 500 — erro interno;
- 503 — modelo indisponível;
- 504 — timeout de processamento.

Essas respostas permitem feedback mais claro ao usuário e melhor robustez da aplicação.

---

## 29. Fallback

Caso o Qwen apresente falha:

```text
motor_conversa = python-fallback
```

Nesse cenário, a resposta factual calculada pelo Python é retornada diretamente.

Assim, a indisponibilidade do modelo não interrompe a consulta aos dados.

---

## 30. Session State

O Streamlit utiliza `st.session_state` para manter:

- ID da conversa;
- histórico visível;
- notas de contexto;
- dados enviados por upload.

Na página Base de Dados, por exemplo:

`st.session_state["dados_upload"]`

mantém os dados enviados disponíveis durante a sessão.

---

## 31. Cache

A aplicação utiliza `st.cache_data` para reduzir leituras repetitivas e melhorar o desempenho.

O cache está presente em:

`app/paginas/desmatamento.py`

e:

`app/paginas/radar_ambiental.py`

Configuração utilizada:

```python
@st.cache_data(ttl=600)
```

Isso mantém os resultados em cache por até 600 segundos.

Benefícios:

- redução de leituras repetidas;
- menor tempo de carregamento;
- melhor desempenho;
- melhor experiência do usuário.

---

## 32. Upload e Download

A página Base de Dados implementa:

- `st.file_uploader`;
- validação do CSV;
- métricas;
- visualização;
- análise da estrutura;
- estatísticas descritivas;
- `st.download_button`.

Também utiliza Session State para preservar os dados durante a sessão.

---

## 33. Painel da Memória

A página Conversa Ambiental apresenta:

- UF atual;
- ano atual;
- ano anterior;
- quantidade de UFs citadas;
- estados lembrados;
- último tipo de consulta.

Isso torna o contexto da memória visível para o usuário.

---

## 34. Experiência do Usuário

A aplicação possui:

- menu multipáginas;
- títulos e seções organizadas;
- métricas;
- filtros;
- gráficos;
- chat;
- mensagens de erro;
- mensagens de sucesso;
- spinners de carregamento.

Na Conversa Ambiental, a aplicação informa que a primeira resposta local pode levar alguns segundos e apresenta:

`Carregando o modelo local e processando sua pergunta...`

durante o processamento.

Essa melhoria foi adicionada para deixar o uso mais claro e fluido.

---

## 35. Organização dos Dados

### `data/raw/`

Dados brutos e snapshots.

### `data/processed/`

Dados tratados e utilizados pela aplicação.

### `data/analisador/`

Banco de provas e resultados dos modelos.

### `data/conversas/`

Arquivos temporários de memória conversacional.

---

## 36. Qualidade dos Dados

### Open-Meteo

Verificações:

- resposta válida;
- indicadores presentes;
- estrutura adequada.

### INPE

Verificações:

- títulos válidos;
- URLs;
- registros não vazios;
- remoção de duplicidades.

### PRODES

Verificações:

- presença de registros;
- UFs esperadas;
- anos válidos;
- conversão numérica;
- quantidade de dados.

### IA

Verificações:

- banco rotulado antes dos testes;
- resultados armazenados;
- comparação entre modelos.

### Conversas

Verificações:

- UUID;
- separação entre conversas;
- histórico;
- notas;
- exclusão.

---

## 37. Metas e Resultados

As principais metas mensuráveis do projeto foram:

### Fontes

Meta:

integrar pelo menos três formas ou fontes de aquisição.

Resultado:

- Open-Meteo;
- INPE;
- TerraBrasilis/PRODES.

Status:

atingida.

### Classificação

Meta:

mínimo de 70% de acurácia.

Resultado:

80%.

Status:

atingida.

### Memória

Meta:

manter contexto por pelo menos 10 perguntas.

Resultado:

10 perguntas e 20 mensagens armazenadas.

Status:

atingida.

### Reprodutibilidade

Meta:

disponibilizar código, dependências, documentação e modelos necessários.

Resultado:

- GitHub;
- requirements;
- README;
- script de download;
- documentação do ambiente.

Status:

atingida.

---

## 38. Produção

O Streamlit está publicado no Streamlit Community Cloud.

A FastAPI está publicada no Render.

Os modelos locais não são executados no Render gratuito por limitações de recursos.

A execução completa de IA é realizada localmente.

---

## 39. Artefatos CRISP-DM e TDSP

O projeto possui os seguintes documentos:

### CRISP-DM

`docs/crisp_dm.md`

Registra as seis etapas:

- entendimento do negócio;
- entendimento dos dados;
- preparação;
- modelagem;
- avaliação;
- implantação.

### TDSP

`docs/project_charter.md`

e:

`docs/data_summary_report.md`

Esses documentos registram:

- problema;
- objetivos;
- stakeholders;
- escopo;
- fontes;
- qualidade;
- riscos;
- métricas;
- decisões técnicas;
- resultados.

### Escolha do Modelo

`docs/escolha_do_modelo.md`

Documenta:

- benchmark;
- desempenho;
- custo computacional;
- acessibilidade;
- modelo escolhido.

---

## 40. Ciclo Completo de Ciência de Dados

O fluxo final pode ser representado por:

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
Visualização
        ↓
Modelagem
        ↓
Avaliação
        ↓
FastAPI
        ↓
Memória + LLM
        ↓
Streamlit
        ↓
Implantação
        ↓
Insight
```

---

## 41. ESG e ODS

O EcoMonitor Brasil está relacionado ao pilar Environmental do ESG.

### ODS 13

Relacionado principalmente aos dados climáticos.

### ODS 15

Relacionado principalmente aos dados PRODES.

A variação percentual da área desmatada entre dois anos é um exemplo de indicador que pode apoiar decisões.

Caso seja identificado aumento relevante do desmatamento em determinada região, gestores públicos, órgãos ambientais ou organizações não governamentais podem utilizar a informação para:

- priorizar fiscalização;
- ampliar monitoramento;
- direcionar equipes;
- avaliar ações de conservação;
- comparar resultados de políticas ambientais.

---

## 42. Limitações

As principais limitações atuais são:

- dependência de fontes externas;
- alterações de HTML podem afetar o Web Scraping;
- mudanças no TerraBrasilis podem exigir ajustes no Selenium;
- CSV não é ideal para grande escala;
- armazenamento do Render gratuito é efêmero;
- modelos locais exigem recursos computacionais;
- memória especializada no domínio PRODES;
- perguntas fora dos padrões podem não ser reconhecidas;
- persistência local não é indicada para alto volume;
- execução completa do LLM depende do ambiente local.

---

## Conclusão

O EcoMonitor Brasil utiliza diferentes fontes, técnicas de coleta e métodos de análise para construir uma solução ambiental integrada.

O projeto percorre o ciclo completo de Ciência de Dados:

- definição do problema;
- coleta;
- preparação;
- análise;
- visualização;
- modelagem;
- avaliação;
- implantação.

Os dados reais permanecem responsáveis pela geração dos indicadores.

Python e Pandas realizam os cálculos determinísticos.

Os modelos de linguagem são utilizados em tarefas específicas:

- mDeBERTa para classificação ambiental;
- Qwen2.5-1.5B-Instruct para geração da resposta conversacional.

A memória permite que o usuário realize perguntas contextuais sem repetir todas as informações.

Os artefatos CRISP-DM e TDSP registram o processo completo, enquanto GitHub, README e arquivos de dependência apoiam a reprodutibilidade.

Dessa forma, o projeto demonstra uma aplicação completa de Ciência de Dados, Inteligência Artificial e Prompt Engineering aplicada ao monitoramento ambiental, ao pilar Environmental do ESG e aos ODS 13 e 15.