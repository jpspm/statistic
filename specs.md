Aqui estão as especificações técnicas em formato Markdown para o desenvolvimento das análises estatísticas do histórico da Copa do Mundo, focadas no dataset disponível em [datahub.io/football/worldcup](https://datahub.io/football/worldcup).

---

# Especificações Técnicas: Análise Estatística Histórica da Copa do Mundo

## 1. Objetivo
Desenvolver um pipeline de análise estatística robusto para explorar mais de 90 anos de dados da Copa do Mundo, identificando tendências, validando hipóteses sobre o desempenho das seleções e medindo o impacto de mudanças estruturais no esporte.

## 2. Dataset de Referência
O agente deve consumir as tabelas interligadas do repositório:
*   **Link:** [https://datahub.io/football/worldcup](https://datahub.io/football/worldcup)
*   **Arquivos principais:** `matches.csv`, `goals.csv`, `team_statistics.csv`, `tournaments.csv`, `host_countries.csv`, `player_appearances.csv` e `squads.csv`.

---

## 3. Eixos de Desenvolvimento

### Eixo 1: Análise Exploratória e Tendências de Longo Prazo
**Objetivo:** Mapear a evolução técnica e de engajamento do torneio.
*   **Análise Temporal:** Gerar séries temporais para a média de gols por partida e evolução do público nos estádios ao longo das edições.
*   **Frequência de Destaques:** Criar visualizações de frequência (como nuvens de palavras) para os países e atletas mais premiados, utilizando a tabela `award_winners.csv`.
*   **Detecção de Anomalias:** Utilizar **Boxplots** para identificar edições ou partidas com estatísticas fora da curva normal (ex: número extremo de gols ou cartões).

### Eixo 2: Integração de Dados e Matriz de Correlação
**Objetivo:** Consolidar métricas de diferentes fontes para identificar fatores de sucesso.
*   **Pipeline de Join:** Integrar estatísticas técnicas (`team_statistics.csv`) com a classificação final (`tournament_standings.csv`) para traçar o perfil das equipes vencedoras.
*   **Validação de Amostras:** Antes de consolidar bases distintas, aplicar o **Teste de Kolmogorov-Smirnov (KS)** para garantir que as distribuições de dados integrados são compatíveis e não enviesadas.
*   **Matriz de Correlação:** Gerar um **Heatmap** para medir a força da relação entre variáveis como "número de gols marcados", "idade média do elenco" e "posição final no torneio".

### Eixo 3: Testes de Hipóteses e Comparação de Eras
**Objetivo:** Validar estatisticamente se houve mudanças significativas no comportamento do jogo ao longo das décadas.
*   **Definição de Grupos:** Comparar métricas (gols, faltas, cartões) entre diferentes períodos históricos ou antes/depois de mudanças de regras (ex: era pré-VAR vs. pós-VAR).
*   **Verificação de Normalidade:** Aplicar os testes de **Shapiro-Wilk** ou **KS** nas variáveis contínuas para determinar o uso de testes paramétricos ou não paramétricos.
*   **Testes de Significância:** Utilizar os testes de **Mann-Whitney** (para dois grupos) ou **Kruskal-Wallis** (para múltiplos grupos) para confirmar se as diferenças observadas entre as eras são estatisticamente relevantes ($p-valor < 0,05$).

### Eixo 4: Eficiência Técnica e Fatores Determinantes
**Objetivo:** Analisar a eficiência das seleções e o impacto do fator "casa".
*   **Normalização de Métricas:** Criar indicadores de eficiência dividindo métricas brutas pelo número de jogos ou minutos jogados (ex: gols por partida), mitigando o viés do aumento do número de jogos em edições recentes.
*   **Análise do País-Sede:** Testar a hipótese de vantagem competitiva do anfitrião utilizando o **Teste do Qui-quadrado ($\chi^2$) de Aderência**, comparando o desempenho real dos países-sede (`host_countries.csv`) contra a expectativa média histórica.
*   **Impacto de Punições:** Avaliar se a frequência de cartões (`bookings.csv`) possui associação significativa com a probabilidade de desclassificação em fases eliminatórias.

---

## 4. Requisitos de Saída
*   Implementação em Python utilizando bibliotecas estatísticas (Pandas, Scipy, Statsmodels).
*   Relatório final contendo a interpretação dos **p-valores** e a decisão de rejeição ou não das hipóteses nulas ($H_0$).
*   Gráficos que suportem as conclusões, incluindo anotações de significância estatística.