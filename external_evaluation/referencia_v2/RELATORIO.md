# SGIE V2: validação externa de agosto de 2026

Os quatro modelos finais foram executados sem retreinamento, calibração ou seleção de parâmetros com os dados da campanha. XGBoost apresentou o menor RMSE e MAE entre os modelos e o maior R². A persistência apresentou o menor MAE geral e o menor erro no total de energia. Não se estabelece superioridade estatística entre modelos.

## Fontes e preparação

O usuário confirmou Rendimento do inversor (kWh) como a coluna correspondente a SystemProduction. Rendimento PV não foi usado como alvo. A planilha Open-Meteo e os 32 relatórios diários Huawei contêm 768 horários completos, de 31/07/2026 a 31/08/2026. A velocidade do vento foi convertida de km/h para m/s por divisão por 3,6. GHI está em W/m² e temperatura em °C.

Os timestamps foram preservados em UTC−3 e interpretados como encerramento do intervalo conforme o protocolo do treinamento. Os relatórios Huawei não explicitam essa convenção. Não se aplicou deslocamento para maximizar os resultados.

A avaliação abrange exclusivamente os 744 horários de agosto. O dia 31/07 fornece apenas a persistência de 01/08. A disponibilidade da telemetria é assumida no encerramento do intervalo; os arquivos não contêm issued_at nem available_at reais. A emissão às 21h é uma referência temporal teórica.

Esta é uma validação externa retrospectiva com meteorologia histórica. Não comprova desempenho com boletins day-ahead disponíveis na véspera.

## População e execução

Foram preservadas as regras do V2: geração > 0, persistência t−24h > 0, meteorologia válida, zênite geométrico no meio do intervalo ≤ 90° e timestamp da persistência ≤ emissão. Os quatro modelos e a persistência utilizam exatamente as mesmas 337 amostras.

Todos os 31 dias são representados: 27 têm 11 horários avaliados e quatro têm 10. Excluíram-se 83 zeros, 323 valores positivos fora do domínio solar e um horário solar positivo sem persistência positiva: 09/08 às 18h, cuja referência de 08/08 às 18h é zero.

Os modelos são os objetos FINAL com semente principal 42, com hashes iguais aos arquivos auditados anteriormente. Foram carregados com seus escalonadores já ajustados. O limite superior permaneceu em 8,26 kWh. Nenhuma previsão elegível foi limitada nesta campanha.

Todas as entradas meteorológicas elegíveis ficaram nas faixas univariadas do treinamento. Isso não exclui mudança na distribuição conjunta ou no comportamento do sistema.

## Interpretação dos resultados

XGBoost obteve RMSE 1,049330 kWh, MAE 0,870227 kWh e R² 0,519459. A redução de RMSE frente à persistência foi 9,949573%. A persistência teve MAE 0,815163 kWh, inferior ao de todos os modelos.

A energia registrada pelo inversor em todos os horários de agosto foi 561,50 kWh. A comparação pareada contém 547,67 kWh. As somas previstas no recorte foram 693,796089 kWh (KRR), 709,423618 kWh (MLP), 714,581256 kWh (SVR) e 666,615568 kWh (XGBoost). A persistência somou 556,78 kWh.

Todos os modelos superestimaram a energia acumulada. Mesmo o XGBoost apresentou desvio de +118,95 kWh (+21,72%), enquanto a persistência teve +9,11 kWh (+1,66%). Um menor RMSE horário não garante menor erro na energia total.

Entre os modelos, o menor RMSE diário foi do XGBoost em 12 dias, MLP em nove, KRR em cinco e SVR em cinco. Para XGBoost, o menor RMSE diário ocorreu em 29/08 (0,544627 kWh) e o maior em 17/08 (1,904763 kWh). Esses resultados não foram usados para modificar os modelos.

No LOMO anterior, o menor RMSE foi do SVR; no teste cronológico, da MLP; nesta campanha, do XGBoost. As populações e a variabilidade da geração são diferentes. Um RMSE absoluto menor em agosto/2026 não demonstra isoladamente melhoria de generalização. No XGBoost, por exemplo, o R² passou de 0,6222 no LOMO para 0,5195, e o skill de 20,34% para 9,95%.

As métricas diárias são calculadas a partir dos erros horários do respectivo dia. As métricas mensais são calculadas agrupando os 337 erros horários, e não pela média dos RMSEs diários. As somas diárias usam apenas os horários comuns da avaliação e não representam a energia integral do dia.

## Reproduzir

Use Python 3.12.14 e as versões de requirements.txt. Na pasta do pacote, execute:

```bash
python validar_agosto2026.py
```

O script recebe dados/entradas_horarias.csv e os arquivos de modelos/. Não acessa APIs e não executa fit. Os dados normalizados preservam a velocidade original em km/h, Rendimento PV e o nome do relatório de origem. Os arquivos originais estão em fontes_originais/.

## Entregas

- Validacao_externa_agosto2026.xlsx: resumo, métricas diárias, dados e cálculos horários e protocolo.
- previsoes_horarias_auditoria.csv: todos os 744 horários, previsões brutas, limitadas, saída com regra noturna e máscara de avaliação.
- metricas_gerais.csv e metricas_diarias.csv: métricas completas.
- comparacao_diaria_kWh.csv: energia prevista e medida por dia no recorte pareado.
- comparacao_avaliacoes.csv: comparação descritiva com LOMO e CRONO.
- graficos/: 31 painéis diários com quatro modelos e um painel mensal de somas diárias.
- auditoria.json, fontes_sha256.json e MANIFEST_SHA256.json: rastreabilidade.

As fórmulas da planilha recalculam os erros se os dados ou previsões forem editados, mas não executam nova inferência. Para novas previsões, use Python. As saídas fora da máscara não receberam validação implícita; a saída com regra noturna é informativa. As métricas publicadas usam a previsão limitada original nos horários elegíveis.
