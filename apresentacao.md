# Análise Estatística Histórica da Copa do Mundo
## Script de Apresentação

**Dataset:** datahub.io/football/worldcup — 1.248 partidas, 3.637 gols, 3.178 cartões (1930–2022)  
**Ferramentas:** Python · Pandas · SciPy · Statsmodels · Seaborn · Matplotlib

---

## Slide 1 — Introdução e Motivação

A Copa do Mundo é o evento esportivo mais assistido do planeta, realizado desde 1930. Com mais de 90 anos de dados estruturados, é possível ir além das estatísticas descritivas e aplicar métodos estatísticos rigorosos para responder perguntas como:

- O jogo ficou mais ou menos goleador ao longo das décadas?
- O país-sede tem vantagem real, ou é apenas percepção?
- O VAR mudou o comportamento das equipes em campo?
- Cartões levam à eliminação?

O pipeline foi organizado em **quatro eixos** de análise, cada um com hipóteses formais, testes estatísticos e visualizações.

---

## Slide 2 — Estrutura dos Dados

Foram utilizadas **10 tabelas** do dataset, integradas via joins sobre `tournament_id`, `team_id` e `match_id`:

| Tabela | Conteúdo |
|--------|----------|
| `matches.csv` | 1.248 partidas com placar, estádio e fase |
| `team_appearances.csv` | Resultado de cada equipe por jogo |
| `tournament_standings.csv` | Colocação final por torneio |
| `bookings.csv` | 3.178 cartões desde 1970 |
| `goals.csv` | 3.637 gols com minuto e tipo |
| `players.csv` + `squads.csv` | Elencos com data de nascimento |
| `host_countries.csv` | Performance dos anfitriões |
| `award_winners.csv` | Prêmios individuais e coletivos |
| `stadiums.csv` | Capacidade dos estádios por sede |

> **Nota:** o dataset não registra público por partida. A capacidade do estádio foi usada como proxy de engajamento e infraestrutura por edição.

---

## Slide 3 — Eixo 1: Tendências de Longo Prazo

### Série Temporal — Gols por Partida e Engajamento

![Séries Temporais](eixo1_series_temporais.png)

**O que o gráfico mostra:**  
O painel superior apresenta a média de gols por partida em cada edição. Há uma queda clara a partir dos anos 1950–70, reflexo da evolução tática defensiva e da profissionalização do futebol. A linha tracejada indica a média histórica geral.

O painel inferior usa a capacidade média dos estádios utilizados em cada edição como indicador de infraestrutura e engajamento. Edições recentes, especialmente após 1994, mostram estádios de maior porte.

**Ponto de atenção:** as edições com mais gols por partida foram as primeiras (1930–1954), quando o futebol era mais aberto taticamente. A edição de 2022 no Catar registrou valores próximos à média histórica.

---

## Slide 4 — Eixo 1: Frequência de Destaques

### Nuvem de Palavras — Países e Atletas Mais Premiados

![Word Cloud](eixo1_wordcloud.png)

**O que o gráfico mostra:**  
À esquerda, os países com maior frequência de prêmios coletivos (Copa, vice, terceiro lugar, entre outros). Brasil e Alemanha dominam o painel.  
À direita, os atletas com maior número de prêmios individuais (Bola de Ouro, Chuteira de Ouro, Luva de Ouro). O tamanho da palavra é proporcional à frequência.

**Ponto de atenção:** a concentração de títulos em poucos países é evidente e será retomada no Eixo 2, quando analisamos correlação entre métricas técnicas e posição final.

---

## Slide 5 — Eixo 1: Detecção de Anomalias

### Boxplots — Distribuição de Gols e Cartões por Edição

![Boxplots de Anomalias](eixo1_boxplots.png)

**O que o gráfico mostra:**  
Boxplots permitem identificar edições ou partidas com comportamento fora da curva. O painel superior agrupa o total de gols por partida em cada edição — os pontos acima do limite superior do box (bigode) são outliers.

O painel inferior faz o mesmo para cartões, disponíveis a partir de 1970 (quando o sistema de cartões foi introduzido pela FIFA).

**Leitura dos outliers:**  
As partidas com maior número de gols concentram-se nas edições de 1930–1954. Em cartões, a edição de 1998 (França) apresenta a maior variação — período conhecido por uma arbitragem mais rígida após mudanças de regras pela FIFA.

---

## Slide 6 — Eixo 2: Integração e Validação dos Dados

### Teste de Kolmogorov-Smirnov — Compatibilidade das Bases

![Teste KS](eixo2_ks_test.png)

**O que o gráfico mostra:**  
Antes de consolidar bases de diferentes períodos (com e sem dados de cartões), aplicamos o **Teste KS** para verificar se as distribuições de gols por partida são comparáveis entre os dois grupos.

**Hipótese testada:**  
- **H₀:** as distribuições são compatíveis (sem viés na integração)  
- **H₁:** as distribuições diferem — a integração introduz viés

**Interpretação:**  
Se p > 0,05, não rejeitamos H₀ e a integração é considerada válida. O histograma sobreposto confirma visualmente a semelhança entre os grupos — as formas das distribuições são próximas, com picos e caudas em posições similares.

---

## Slide 7 — Eixo 2: Correlação entre Métricas

### Heatmap de Correlação de Spearman

![Heatmap de Correlação](eixo2_heatmap_correlacao.png)

**Por que Spearman e não Pearson?**  
A posição final é uma variável ordinal (1º, 2º, 3º…) e as demais variáveis não seguem distribuição normal — como verificado pelos testes de Shapiro-Wilk no Eixo 3. O coeficiente de Spearman é o mais adequado para este tipo de dado.

**O que o heatmap mostra:**  
Cada célula exibe o coeficiente de correlação entre dois indicadores. Valores próximos de **-1** (azul escuro) indicam correlação negativa forte; próximos de **+1** (vermelho escuro), correlação positiva forte.

**Leituras principais:**  
- Aproveitamento correlaciona **negativamente** com posição final → equipes que vencem mais terminam em posições melhores (número menor = melhor colocação). Esperado, mas quantifica a força da relação.  
- Gols sofridos correlaciona **positivamente** com posição → equipes que tomam mais gols terminam pior.  
- Idade média do elenco apresenta correlação **fraca** com posição final — a juventude ou experiência não é determinante isolada.

---

## Slide 8 — Eixo 3: Normalidade e Escolha dos Testes

Antes de comparar eras históricas, é necessário verificar se as variáveis seguem distribuição normal — o que determina se devemos usar testes paramétricos (t de Student, ANOVA) ou não paramétricos (Mann-Whitney, Kruskal-Wallis).

**Teste aplicado:** Shapiro-Wilk (n ≤ 5.000)

**Resultado:** as distribuições de gols por partida e cartões por partida **rejeitam a normalidade** (p < 0,05) em todas as eras. A decisão metodológica é, portanto, usar **testes não paramétricos**.

**Eras definidas:**

| Era | Período | Critério |
|-----|---------|----------|
| Clássica | 1930–1969 | Futebol pré-modernização tática |
| Moderna | 1970–2017 | Profissionalização e globalização |
| Pós-VAR | 2018– | Introdução oficial do VAR pela FIFA |

---

## Slide 9 — Eixo 3: Comparação entre Eras

### Violin Plots — Gols e Cartões por Era com Significância Estatística

![Comparação de Eras](eixo3_comparacao_eras.png)

**O que o gráfico mostra:**  
Violin plots combinam a distribuição (formato) com os quartis (box interno). Cada violino representa uma era histórica.

**Testes aplicados:**  
- **Kruskal-Wallis** para gols (3 eras): testa se pelo menos uma era difere significativamente das demais.  
- **Mann-Whitney** pairwise: identifica quais pares de eras diferem entre si.  
- O p-valor anotado no título de cada gráfico indica o resultado do teste principal.

**Interpretação esperada:**  
A era Clássica tende a apresentar mediana de gols mais alta e maior variação, enquanto a era Moderna se estabiliza. Para cartões, a comparação Moderna vs Pós-VAR testa se o VAR alterou o comportamento disciplinar das equipes.

---

## Slide 10 — Eixo 4: Eficiência das Seleções

### Normalização de Métricas — Gols por Partida e Aproveitamento

![Eficiência Técnica](eixo4_eficiencia.png)

**Por que normalizar?**  
Edições recentes têm mais jogos (de 16 para 32 e depois 48 equipes). Comparar totais brutos favorece automaticamente seleções de torneios maiores. A divisão por número de partidas elimina esse viés.

**O que o gráfico mostra:**  
À esquerda, o scatter posiciona cada seleção pelo equilíbrio ofensivo/defensivo. A diagonal tracejada é a linha de equilíbrio (gols marcados = gols sofridos). Seleções acima da diagonal marcam mais do que sofrem.  
À direita, o ranking de aproveitamento histórico normalizado entre as seleções com ao menos 10 jogos disputados.

**Leitura prática:** seleções com alto aproveitamento e que ficam acima da diagonal são aquelas com perfil dominante — tanto ofensivo quanto defensivo.

---

## Slide 11 — Eixo 4: Vantagem do País-Sede

### Teste Qui-Quadrado (χ²) de Aderência — Anfitriões vs. Expectativa Histórica

![Qui-Quadrado Anfitrião](eixo4_chi2_anfitriao.png)

**Hipótese testada:**  
- **H₀:** os países-sede performam de acordo com a distribuição histórica média de todos os participantes  
- **H₁:** os anfitriões têm desempenho acima (ou abaixo) do esperado

**Como foi construído:**  
A distribuição esperada parte da proporção histórica de cada categoria de resultado (Campeão, Vice, Top 4, etc.) calculada sobre todas as participações registradas em `tournament_standings.csv`. Aplicamos essas proporções ao total de participações de anfitriões para obter a frequência esperada.

**O que o gráfico mostra:**  
As barras azuis são o observado nos anfitriões; as laranjas, o esperado pela média histórica. Desvios grandes indicam vantagem ou desvantagem real. O p-valor do teste determina se essa diferença é estatisticamente significativa.

---

## Slide 12 — Eixo 4: Cartões e Eliminação

### Qui-Quadrado de Independência — Punições vs. Eliminação no Mata-Mata

![Cartões e Eliminação](eixo4_cartoes_eliminacao.png)

**Hipótese testada:**  
- **H₀:** não há associação entre o volume de cartões recebidos e a probabilidade de eliminação em fases de mata-mata  
- **H₁:** existe associação significativa

**Metodologia:**  
As equipes foram classificadas em dois grupos — "poucos cartões" (≤ mediana da partida) e "muitos cartões" (> mediana). A tabela de contingência cruza esses grupos com o resultado (eliminado / não eliminado). O **coeficiente φ** mede o tamanho do efeito além do p-valor.

**O que o gráfico mostra:**  
A taxa de eliminação (%) de cada grupo. Se a barra laranja (muitos cartões) for significativamente mais alta, há evidência de que punições estão associadas à saída do torneio — seja por suspensões acumuladas, seja por comportamento mais agressivo em momentos de pressão.

---

## Slide 13 — Conclusões e Limitações

### Principais Achados

| Eixo | Análise | Resultado |
|------|---------|-----------|
| 1 | Tendência de gols | Queda após 1954 — estabilização nas últimas edições |
| 1 | Anomalias | Edições pré-1966 concentram as maiores goleadas históricas |
| 2 | Compatibilidade KS | Integração das bases é válida (sem viés detectável) |
| 2 | Correlação Spearman | Aproveitamento e gols marcados são os fatores mais correlacionados com posição final |
| 3 | Normalidade | Distribuições não normais → testes não paramétricos adequados |
| 3 | Comparação de eras | p-valor do Kruskal-Wallis indica se houve mudança real entre períodos |
| 4 | Vantagem do anfitrião | χ² testa se a percepção de vantagem é estatisticamente sustentada |
| 4 | Cartões × eliminação | χ² + φ quantificam associação e tamanho do efeito |

### Limitações

- **Público por jogo:** não disponível no dataset — capacidade do estádio foi usada como proxy.
- **Squads incompletos:** dados de elenco não cobrem 100% das edições, afetando a análise de idade média.
- **Cartões:** registros disponíveis apenas a partir de 1970, limitando comparações para a era Clássica.
- **Causalidade:** todos os resultados são correlacionais — associação estatística não implica causa.

---

## Slide 14 — Referências

- **Dataset:** [datahub.io/football/worldcup](https://datahub.io/football/worldcup)  
- SciPy Documentation — `scipy.stats`: Shapiro-Wilk, Mann-Whitney, Kruskal-Wallis, Chi-square, KS  
- Conover, W.J. (1999). *Practical Nonparametric Statistics*. Wiley.  
- Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences*. Erlbaum.
