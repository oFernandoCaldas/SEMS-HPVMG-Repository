# Comparação V2 versus V3

## Método da comparação

A V2 foi reproduzida com os mesmos CSVs, candidatos, sementes, divisões e critérios publicados. O pacote reproduzido alterou somente o `run_id` e a localização dos CSVs para corresponder ao caminho esperado pelo código. A reprodução obteve 2.750 horários LOMO e coincide com os resultados publicados: a maior diferença absoluta entre RMSE, MAE e R² é inferior a 5×10⁻⁷.

A comparação principal é pareada por modelo e timestamp. Foram usados somente horários previstos por ambas as versões, com alvos e valores de persistência idênticos. Isso evita atribuir ao modelo diferenças causadas por horários presentes em apenas uma população. Não se usou a avaliação de agosto/2026 nesta seleção ou comparação.

## Comparação agrupada publicada e V3

As métricas agregadas completas são apresentadas para contextualização, mas usam populações diferentes: 2.750 amostras na V2 e 2.823 na V3. Portanto, esta tabela não deve ser interpretada como comparação controlada. A comparação pareada da próxima seção é a evidência principal.

| modelo | n_V2 | n_V3 | RMSE_kWh_V2 | RMSE_kWh_V3 | delta_RMSE_pct_vs_V2 | MAE_kWh_V2 | MAE_kWh_V3 | delta_MAE_pct_vs_V2 | R2_V2 | R2_V3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| KRR | 2750 | 2823 | 1.3384 | 0.9978 | -25.4438 | 1.1060 | 0.6970 | -36.9859 | 0.6352 | 0.7984 |
| MLP | 2750 | 2823 | 1.3494 | 0.9987 | -25.9911 | 1.1153 | 0.6997 | -37.2594 | 0.6291 | 0.7980 |
| SVR | 2750 | 2823 | 1.3332 | 1.0019 | -24.8523 | 1.1152 | 0.6844 | -38.6280 | 0.6380 | 0.7967 |
| XGBoost | 2750 | 2823 | 1.3620 | 1.0164 | -25.3754 | 1.1384 | 0.7235 | -36.4439 | 0.6222 | 0.7908 |

## Comparação pareada LOMO no conjunto comum

A interseção contém 2.744 horários por modelo. Na tabela, delta negativo favorece V3. A persistência foi recalculada nos mesmos horários para servir como referência idêntica às duas versões.

| modelo | n_comum | RMSE_V2_kWh | RMSE_V3_kWh | delta_RMSE_V3_menos_V2_kWh | MAE_V2_kWh | MAE_V3_kWh | delta_MAE_V3_menos_V2_kWh | R2_V2 | R2_V3 | Skill_V2_pct | Skill_V3_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| KRR | 2744 | 1.3389 | 1.0103 | -0.3286 | 1.1062 | 0.7085 | -0.3977 | 0.6340 | 0.7916 | 21.7765 | 40.9749 |
| MLP | 2744 | 1.3501 | 1.0110 | -0.3392 | 1.1156 | 0.7111 | -0.4046 | 0.6278 | 0.7913 | 21.1208 | 40.9358 |
| SVR | 2744 | 1.3335 | 1.0146 | -0.3189 | 1.1151 | 0.6959 | -0.4192 | 0.6369 | 0.7898 | 22.0946 | 40.7251 |
| XGBoost | 2744 | 1.3626 | 1.0291 | -0.3335 | 1.1386 | 0.7357 | -0.4030 | 0.6209 | 0.7838 | 20.3950 | 39.8775 |

O RMSE da V3 foi menor em todos os quatro modelos, com reduções pareadas entre 0,3189 e 0,3392 kWh. O MAE também foi menor, com reduções entre 0,3977 e 0,4192 kWh. O skill sobre persistência no conjunto comum subiu de aproximadamente 20,4–22,1% para 39,9–41,0%.

## Incerteza pareada do RMSE

Bootstrap circular pareado em blocos de sete dias, 2.000 réplicas, aplicado às previsões fixas. Todos os intervalos percentis de 95% ficaram abaixo de zero. São intervalos condicionais: não reexecutam a busca nem o ajuste a cada réplica e não incluem correção por múltiplas comparações.

| modelo | delta_RMSE_V3_menos_V2_kWh | IC95_inferior | IC95_superior | bloco_dias | replicacoes |
| --- | --- | --- | --- | --- | --- |
| KRR | -0.3286 | -0.3748 | -0.2868 | 7 | 2000 |
| MLP | -0.3392 | -0.3884 | -0.2919 | 7 | 2000 |
| SVR | -0.3189 | -0.3696 | -0.2741 | 7 | 2000 |
| XGBoost | -0.3335 | -0.3799 | -0.2916 | 7 | 2000 |

## Comparação cronológica exploratória

O teste fevereiro–março tem 668 horários comuns por modelo. Esse período já foi inspecionado e não deve ser tratado como teste intocado.

| modelo | n_comum | RMSE_V2_kWh | RMSE_V3_kWh | delta_RMSE_V3_menos_V2_kWh | MAE_V2_kWh | MAE_V3_kWh | delta_MAE_V3_menos_V2_kWh | R2_V2 | R2_V3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| KRR | 668 | 1.3328 | 0.8975 | -0.4353 | 1.1409 | 0.6553 | -0.4856 | 0.6036 | 0.8203 |
| MLP | 668 | 1.3118 | 0.9157 | -0.3961 | 1.1215 | 0.6574 | -0.4641 | 0.6160 | 0.8129 |
| SVR | 668 | 1.3277 | 0.8867 | -0.4410 | 1.1470 | 0.6130 | -0.5340 | 0.6066 | 0.8245 |
| XGBoost | 668 | 1.3484 | 0.9362 | -0.4122 | 1.1632 | 0.6987 | -0.4644 | 0.5943 | 0.8044 |

## Interpretação e limites

Os resultados pareados indicam menor erro da V3 nesta avaliação LOMO para os quatro algoritmos. A alteração inclui GHI deslocada, zênite em t+30 min e exclusão explícita dos zeros virtuais acordados; portanto, o ganho não pode ser atribuído isoladamente ao deslocamento de GHI. A comparação é retrospectiva, baseada em meteorologia histórica e condicionada às divisões, filtros e hiperparâmetros desta busca. Ela não comprova desempenho day-ahead com previsões meteorológicas realmente disponíveis no momento de emissão.

A cobertura mudou: a V2 teve 2.750 horários e a V3 2.823; 2.744 são comuns, seis aparecem apenas na V2 e 79 apenas na V3. As métricas agregadas devem ser lidas com essa diferença em mente.
