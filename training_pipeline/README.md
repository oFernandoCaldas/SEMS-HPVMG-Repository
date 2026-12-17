# SEMS HPVMG: An IoT- and AI-Based Smart Energy Management System for Decision Support in Hybrid Photovoltaic Microgrids

**IEEE Latin America Transactions | Manuscript ID 10868**

**Authors:** Fernando da Cruz Caldas, Marcel Souza Mattos, Lizandro de Souza Oliveira, Gabriel de Borba Luche

**Affiliation of all four authors:** Instituto Federal de Educação, Ciência e Tecnologia Sul-rio-grandense (IFSul), Campus Pelotas, Pelotas, Rio Grande do Sul, Brazil

**Corresponding author:** Fernando da Cruz Caldas (fernandocaldas.pl466@academico.ifsul.edu.br)

## Reproducing the reported results

This directory is the training module of the single `SEMS-HPVMG` repository. Run commands from the indicated internal directory and start with a copy of the archived results. A new fit can replace artifacts or change their hashes.

| Paper result | Repository and entry point | Evidence |
|---|---|---|
| `.gitattributes` | Preserves the archived file bytes across Git checkouts, including line endings. |
| Table II | Pipeline, executar.py | FINAL subfolders and exported model schema |
| Table III, pooled monthly and chronological tests | Pipeline, executar.py | metricas_lomo_agrupadas.csv and metricas_cronologicas.csv |
| Table III, August 2026 | External, validar_agosto2026_v3.py | metricas_gerais_v3.csv, V3_mask, 311 paired hours |
| Table IV | Pipeline, executar.py | metricas_lomo_mensais.csv, eight monthly tests |
| Normalization, eligibility and search boundaries | Revision, auditar.py | nrmse.csv, eligibility.csv and xgb_boundary_summary.csv |
| Operational workflows | External, referencia_v2/P01 through P06 | Pseudocode only. Historical operating events cannot be replayed from these files. |

### Quick check with Python 3.12

Before running any experiment, run `python verify_repository.py` from the unified repository root. This standard-library check verifies all manifests, reads saved predictions, compares scores with archived tables, and checks the four exported model hashes. It does not retrain models.

### Numerical environment

Create an isolated environment with `python -m venv .venv`. On Windows run `.venv\Scripts\activate.bat` in Command Prompt. On Linux or macOS run `source .venv/bin/activate`. Follow the installation and execution steps below. Use the archived `training_pipeline` and `external_evaluation` directories for the supplementary audit. Refitting a model requires a separate working copy to preserve the archived reference.

## Companion modules in this repository

- [`training_pipeline`](../training_pipeline/)
- [`external_evaluation`](../external_evaluation/)
- [`revision_analyses`](../revision_analyses/)

## Training and temporal evaluation

Use Python 3.12.14. In a working copy, install dependencies with `python -m pip install -r requirements.txt`. For a fresh fit, move the archived resultados directory outside the working copy first. Run `python executar.py --workers 1` from the root. Otherwise completed tasks may be reused. Compare pooled and chronological scores with Table III and monthly scores with Table IV. The original run used 2881 fitting hours and 2823 paired monthly evaluation hours. Monthly folders identify the held-out month. FINAL contains the deployment models.

Use trusted serialized models only. Preserve the archived results before rerunning scripts. This inventory covers the files distributed here. Paths are relative to the repository root.

## File inventory

| File | Purpose |
|---|---|
| `LEIA_ME.md` | Portuguese instructions for the archived workflow. |
| `MANIFEST_SHA256_V3.json` | Original V3 file hashes and byte counts. |
| `PROTOCOLO.md` | Time alignment, data filters and evaluation design. |
| `Pipeline_SGIE_ROBUSTO_V3.ipynb` | Notebook interface to the V3 training workflow. |
| `README.md` | Repository scope, reproduction instructions and file inventory. |
| `comparacao_v2_v3/COMPARACAO_V2_V3.md` | Comparison of versions on shared timestamps. |
| `comparacao_v2_v3/ic_pareado_rmse_lomo.csv` | Paired confidence intervals for monthly validation RMSE. |
| `comparacao_v2_v3/metricas_cronologicas_pareadas.csv` | Chronological test scores on common timestamps. |
| `comparacao_v2_v3/metricas_lomo_pareadas.csv` | Monthly validation scores on common timestamps. |
| `comparacao_v2_v3/predicoes_cronologicas_comuns_por_horario.csv` | Time-matched chronological predictions. |
| `comparacao_v2_v3/predicoes_lomo_comuns_por_horario.csv` | Time-matched monthly predictions. |
| `comparacao_v2_v3/reproducao_v2_vs_resultado_publicado.csv` | Recomputed V2 scores against reference scores. |
| `comparacao_v2_v3/treinamento_v2_repro.log` | V2 reference run log. |
| `config.json` | Run identifier, candidate grids and model settings. |
| `dados/dados_geracao.csv` | Primary historical generation input. |
| `dados/open_meteo_convertido.csv` | Converted hourly weather input. |
| `executar.py` | Launches training, validation and export tasks. |
| `graficos/comparacao_mae_pareada.png` | Paired MAE comparison plot. |
| `graficos/comparacao_rmse_pareada.png` | Paired RMSE comparison plot. |
| `graficos/rmse_lomo_v3.png` | Pooled monthly validation RMSE plot. |
| `graficos/rmse_mensal_lomo_v3.png` | Monthly RMSE plot. |
| `plotar_resultados_v3.py` | Generates training result charts. |
| `prever_21h.py` | Runs inference with weather inputs available by 21:00. |
| `requirements.txt` | Pinned Python dependencies for this workflow. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-08/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-09/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-10/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-11/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2024-12/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-01/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-02/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/2025-03/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/KRR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/MLP/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/SVR/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/predicoes_seed_17.csv` | Predictions from the seed 17 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/predicoes_seed_73.csv` | Predictions from the seed 73 refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/CRONO/XGBoost/predicoes_teste.csv` | Test predictions for this split and estimator. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/KRR/modelo.joblib` | Serialized estimator for KRR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/modelo.joblib` | Serialized estimator for MLP. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/modelo_seed_17.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/MLP/modelo_seed_73.joblib` | Serialized estimator for MLP. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/SVR/modelo.joblib` | Serialized estimator for SVR. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/busca.csv` | Candidate hyperparameters and selection results. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/concluido.json` | Task completion record with artifact hashes. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/diagnostico_seed_17.json` | Alternative fit diagnostics for seed 17. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/diagnostico_seed_73.json` | Alternative fit diagnostics for seed 73. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/diagnosticos.jsonl` | Fit diagnostics by candidate. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/diagnosticos_reajuste.json` | Diagnostics for the selected model refit. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/divisoes_dias.csv` | Date assignment by internal validation fold. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/divisoes_resumo.csv` | Internal split sizes and date ranges. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/estabilidade_metricas.csv` | Performance across random seeds. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/metricas_externas.csv` | Held-out scores for the enclosing split and model. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/metricas_internas.csv` | Inner validation scores. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/modelo.joblib` | Serialized estimator for XGBoost. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/modelo_seed_17.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/FINAL/XGBoost/modelo_seed_73.joblib` | Serialized estimator for XGBoost. Alternative random seed. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/RESULTADOS_V3.md` | Training and evaluation report. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/ambiente.json` | Execution environment metadata. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/assinatura.json` | Input and configuration signature for resuming runs. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/auditoria_horaria.csv` | Hourly eligibility flags, targets and meteorological features. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/auditoria_horaria_pre_treinamento.csv` | Hourly data check before model fitting. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/cobertura_mensal.csv` | Monthly availability and eligible counts. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/configuracoes_lomo.csv` | Model settings selected by held-out month. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/estabilidade_lomo.csv` | Seed stability for monthly validation. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/historico_execucoes.jsonl` | Run history. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/metricas_cronologicas.csv` | Chronological test results for Table III. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/metricas_diarias.csv` | Daily error metrics. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/metricas_faixas_GHI.csv` | Prediction metrics by irradiance range. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/metricas_lomo_agrupadas.csv` | Pooled monthly validation scores for Table III. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/metricas_lomo_mensais.csv` | Monthly validation results for Table IV. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/predicoes_lomo.csv` | Hourly held-out predictions for monthly validation. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/schema_modelos_finais_v3.json` | V3 input schema, export metadata and model integrity checks. |
| `resultados/robusto_v3_ghi_tmais1h_zenite_tmais30min/status.json` | Training progress and completion state. |
| `sgie_estimators.py` | Estimator definitions required to load archived models. |
| `sgie_pipeline.py` | Data preparation, time splits, estimator fitting and metrics. |
| `treinamento_v3.log` | Training execution log. |

