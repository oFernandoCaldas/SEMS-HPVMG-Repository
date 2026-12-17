# Validação externa agosto de 2026 com modelos V3

## Protocolo

A avaliação aplicou, sem retreinamento, calibração ou seleção externa, os quatro modelos finais exportados pelo pipeline V3. Os dados meteorológicos e de geração foram reutilizados do pacote de validação anterior. A saída guarda os arquivos V2 intactos em `referencia_v2/`.

Para a versão V3, `SystemProduction(t)` foi tratado como energia do intervalo `[t,t+1h)`. A GHI foi alinhada com o valor em `t+1h`, e o zênite solar foi recalculado em `t+30 min`. Temperatura e velocidade do vento permaneceram em `t`; o vento já está em m/s na série normalizada. A persistência usa a geração de `t−24h` e o corte teórico de disponibilidade às 21h, conforme o protocolo anterior.

As métricas principais de V3 usam horas com geração positiva, persistência positiva disponível, meteorologia alinhada válida e zênite ≤90°. Mantém-se a regra acordada de excluir em bloco os casos de geração positiva com GHI original igual a zero, sem auditoria individual; eles são tratados como zeros virtuais. A tabela pareada V2/V3 usa somente os timestamps elegíveis nas duas versões. A previsão modelada limitada é usada nas métricas; horários fora da máscara permanecem no CSV sem inferência V3.

## Cobertura

- Horários de agosto: 744.
- Elegíveis V2: 337.
- Elegíveis V3: 311.
- Interseção pareada: 310.
- Apenas V3: 1; apenas V2: 27, devido às mudanças na máscara solar.
- Zeros virtuais excluídos em bloco conforme a regra acordada, sem inspeção individual: 321.
- V3 sem GHI(t+1h) por falta do timestamp seguinte: 1 horário(s). O último recurso meteorológico é 31/08/2026 23h, por isso a hora final não tem GHI alinhada.
- A série termina em 31/08/2026 23h. A falta do GHI de 01/09/2026 00h impede a inferência V3 para esse último timestamp; a linha permanece registrada sem previsão.

## Métricas V3

| modelo | n | RMSE_kWh | MAE_kWh | R2 | MBE_kWh | Skill_pct | real_kWh | prevista_kWh | persistencia_kWh | desvio_energia_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Persistencia | 311 | 1.2130 | 0.8828 | 0.3456 | 0.0294 | 0.0000 | 547.2800 | 556.4100 | 556.4100 | 1.6683 |
| KRR | 311 | 0.7507 | 0.5393 | 0.7494 | 0.0513 | 38.1137 | 547.2800 | 563.2260 | 556.4100 | 2.9137 |
| MLP | 311 | 0.7666 | 0.5672 | 0.7387 | 0.0501 | 36.8053 | 547.2800 | 562.8763 | 556.4100 | 2.8498 |
| SVR | 311 | 0.7635 | 0.5454 | 0.7407 | 0.0073 | 37.0586 | 547.2800 | 549.5404 | 556.4100 | 0.4130 |
| XGBoost | 311 | 0.7536 | 0.5554 | 0.7474 | 0.0706 | 37.8746 | 547.2800 | 569.2217 | 556.4100 | 4.0092 |

## Comparação pareada com V2

| modelo | n_comum | RMSE_kWh_V2 | RMSE_kWh_V3 | delta_RMSE_kWh_V3_menos_V2 | MAE_kWh_V2 | MAE_kWh_V3 | delta_MAE_kWh_V3_menos_V2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| KRR | 310 | 1.0955 | 0.7519 | -0.3436 | 0.9076 | 0.5410 | -0.3666 |
| MLP | 310 | 1.0694 | 0.7678 | -0.3016 | 0.8966 | 0.5687 | -0.3280 |
| SVR | 310 | 1.0903 | 0.7647 | -0.3256 | 0.9211 | 0.5469 | -0.3742 |
| XGBoost | 310 | 1.0611 | 0.7548 | -0.3063 | 0.8688 | 0.5568 | -0.3120 |

## Interpretação e limites

Esta é uma avaliação retrospectiva com meteorologia histórica observada. O pacote não contém `issued_at` para boletins meteorológicos, portanto os resultados não demonstram desempenho operacional day-ahead. A alteração V3 inclui simultaneamente o alinhamento da GHI e do zênite. A diferença externa não isola o efeito de cada alteração. A amostra é de uma instalação e um mês, e os resultados não estabelecem um vencedor universal.

Os resultados pareados devem ser usados para comparação direta. As métricas agregadas de V2 e V3 podem usar números de horários diferentes. Nenhuma métrica externa foi usada para mudar os modelos.

## Arquivos

- `metricas_gerais_v3.csv`: resultados agrupados da V3 e persistência.
- `comparacao_pareada_v2_v3.csv`: métricas nos mesmos horários por modelo.
- `previsoes_horarias_v3.csv`: entradas alinhadas, máscaras e previsões por hora.
- `metricas_diarias_v3.csv` e `comparacao_diaria_pareada_kWh.csv`: recortes diários.
- `auditoria_v3.json`: cobertura, protocolo e hashes dos modelos.
- `graficos/`: figuras comparativas.
- `validar_agosto2026_v3.py`: script de inferência reprodutível; não chama `.fit()`.
