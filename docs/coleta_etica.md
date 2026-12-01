# Coleta Ética de Dados — EcoMonitor Brasil

## Objetivo

O EcoMonitor Brasil utiliza dados ambientais disponibilizados publicamente por fontes institucionais.

As técnicas de Web Scraping e automação foram utilizadas somente para fins acadêmicos e de análise de informações públicas.

---

## Fontes Utilizadas

As principais fontes acessadas são:

- INPE;
- TerraBrasilis / PRODES;
- Open-Meteo.

O projeto não realiza acesso a:

- áreas privadas;
- contas autenticadas;
- dados pessoais;
- informações protegidas por login;
- mecanismos destinados a contornar controles de acesso.

---

## Web Scraping do INPE

A coleta de notícias utiliza:

- Requests;
- BeautifulSoup.

São extraídas informações públicas, principalmente:

- título;
- URL.

A coleta não realiza alterações no site original.

---

## Coleta Dinâmica do TerraBrasilis

Os dados do TerraBrasilis são carregados dinamicamente através de JavaScript.

Por esse motivo, o projeto utiliza Selenium para reproduzir o carregamento normal da página em um navegador.

Após a renderização, o HTML é processado com BeautifulSoup.

Fluxo:

```text
Página pública
      ↓
Selenium
      ↓
Espera pelo carregamento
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

## Boas Práticas Adotadas

A implementação procura reduzir impacto desnecessário sobre as fontes.

Entre as práticas utilizadas estão:

- coleta executada separadamente da aplicação principal;
- dados coletados são armazenados localmente;
- a aplicação Streamlit consulta os arquivos processados em vez de executar Selenium a cada interação;
- uso de espera explícita para aguardar o conteúdo necessário;
- ausência de requisições repetitivas em ciclos de alta frequência;
- utilização apenas dos dados necessários ao projeto;
- preservação da identificação da fonte dos dados.

---

## Cache e Reutilização

Após a coleta e preparação, os dados são reutilizados localmente.

Na aplicação Streamlit também é utilizado:

`@st.cache_data(ttl=600)`

em páginas que realizam leitura de dados.

Isso reduz processamento e acessos repetidos.

---

## Rastreabilidade

O HTML renderizado do TerraBrasilis é armazenado em:

`data/raw/terrabrasilis_prodes_renderizado.html`

Esse snapshot permite:

- auditoria;
- conferência;
- depuração;
- reprodução da etapa de preparação sem repetir desnecessariamente a coleta.

---

## Limitações

A estrutura das páginas externas pode mudar.

Por isso:

- seletores podem precisar de atualização;
- o scraper deve ser revisado caso a fonte altere sua estrutura;
- a frequência de coleta deve permanecer compatível com o uso acadêmico e responsável da fonte.

---

## Conclusão

O EcoMonitor Brasil utiliza Web Scraping e Selenium apenas sobre informações públicas e de maneira compatível com o escopo acadêmico do projeto.

A estratégia de coletar, armazenar e reutilizar os dados reduz acessos desnecessários às fontes e contribui para uma utilização mais responsável das páginas externas.