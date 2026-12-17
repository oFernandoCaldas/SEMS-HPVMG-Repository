# SEMS HPVMG: An IoT- and AI-Based Smart Energy Management System for Decision Support in Hybrid Photovoltaic Microgrids

**IEEE Latin America Transactions | Manuscript ID 10868**

**Authors:** Fernando da Cruz Caldas, Marcel Souza Mattos, Lizandro de Souza Oliveira, Gabriel de Borba Luche

**Affiliation of all four authors:** Instituto Federal de Educação, Ciência e Tecnologia Sul-rio-grandense (IFSul), Campus Pelotas, Pelotas, Rio Grande do Sul, Brazil

**Corresponding author:** Fernando da Cruz Caldas (fernandocaldas.pl466@academico.ifsul.edu.br)

## Reproducing the reported results

This directory is the retrospective external evaluation module of the single `SEMS-HPVMG` repository. Run commands from the indicated internal directory and start with a copy of the archived results. A new evaluation can replace artifacts or change their hashes.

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

## Retrospective external evaluation

Use Python 3.12 in a working copy. Run `python -m pip install -r requirements_v3.txt` followed by `python validar_agosto2026_v3.py`. The script reads local modelos_v3 and referencia_v2 files and writes resultados_v3. July 31 provides the lag for August 1. Compare 311 eligible hours and KRR RMSE 0.7507 kWh against Table III. The operational P01–P06 files describe the design in pseudocode. They cannot replay the historical dashboard, email or conversational tests.

Use trusted serialized models only. Preserve the archived results before rerunning scripts. This inventory covers the files distributed here. Paths are relative to the repository root.

### Data conventions and historical files

The analysis starts with normalized hourly data in referencia_v2/entradas_horarias.csv. SystemProduction is in kWh, WindSpeed in m/s and GHI in W/m². The local timezone is America/Sao_Paulo. V3 pairs generation at t with GHI at t+1 hour. It uses measured history for retrospective assessment. The normalized input is sufficient for the V3 run. The individual daily plant spreadsheets and a raw-to-normalized conversion script are outside this distribution.

Run the V3 entry point at repository root. The files under referencia_v2 preserve the earlier analysis. The nested V2 manifest describes an older layout including plots outside this archive. Use the root manifest to check the distributed files. To replay the older V2 workflow separately, make a disposable copy of referencia_v2. Create dados, modelos and graficos inside it. Copy entradas_horarias.csv and treino_referencia.csv to dados and the four V2 joblib files to modelos. Run validar_agosto2026.py there using the legacy requirements. This step is optional for the V3 comparison.

## File inventory

| File | Purpose |
|---|---|
| `MANIFEST_SHA256_V3.json` | Original V3 file hashes and byte counts. |
| `README.md` | Repository scope, reproduction instructions and file inventory. |
| `modelos_v3/KRR.joblib` | Serialized estimator for KRR. |
| `modelos_v3/MLP.joblib` | Serialized estimator for MLP. |
| `modelos_v3/SVR.joblib` | Serialized estimator for SVR. |
| `modelos_v3/XGBoost.joblib` | Serialized estimator for XGBoost. |
| `modelos_v3/schema_modelos_finais_v3.json` | V3 input schema, export metadata and model integrity checks. |
| `referencia_v2/KRR.joblib` | Serialized estimator for KRR. |
| `referencia_v2/LEIA_ME.md` | Portuguese instructions for the archived workflow. |
| `referencia_v2/MANIFEST_SHA256.json` | V2 file integrity checks. |
| `referencia_v2/MLP.joblib` | Serialized estimator for MLP. |
| `referencia_v2/P01) Recepção e armazenamento de dados operacionais.txt` | Operational pseudocode: data ingestion and storage. |
| `referencia_v2/P02) Obtenção das previsões meteorológicas.txt` | Operational pseudocode: weather retrieval. |
| `referencia_v2/P03) Inferência e armazenamento da geração prevista.txt` | Operational pseudocode: PV inference and storage. |
| `referencia_v2/P04) Verificação e emissão de alarmes meteorológicos.txt` | Operational pseudocode: weather alerts. |
| `referencia_v2/P05) Consulta conversacional ao banco de dados.txt` | Operational pseudocode: natural-language database queries. |
| `referencia_v2/P06) Apresentação supervisória e consulta ao histórico.txt` | Operational pseudocode: supervision and historical data access. |
| `referencia_v2/RELATORIO.md` | V2 validation report. |
| `referencia_v2/SVR.joblib` | Serialized estimator for SVR. |
| `referencia_v2/Validacao_externa_agosto2026.xlsx` | August external evaluation workbook. |
| `referencia_v2/XGBoost.joblib` | Serialized estimator for XGBoost. |
| `referencia_v2/auditoria.json` | V2 validation diagnostics. |
| `referencia_v2/comparacao_avaliacoes.csv` | V2 evaluation comparisons. |
| `referencia_v2/comparacao_diaria_kWh.csv` | Daily measured and estimated energy totals. |
| `referencia_v2/dominio_entradas.csv` | Feature ranges for the domain comparison. |
| `referencia_v2/entradas_horarias.csv` | 768 normalized hourly records including the July 31 lag day. |
| `referencia_v2/fontes_sha256.json` | Source file checksums. |
| `referencia_v2/metricas_diarias.csv` | Daily error metrics. |
| `referencia_v2/metricas_gerais.csv` | Aggregate V2 reference metrics. |
| `referencia_v2/open-meteo-31.81S52.36W14m - 31-07-26 - 31-08-26(1).xlsx` | Weather workbook for July 31 to August 31, 2026. |
| `referencia_v2/previsoes_horarias_auditoria.csv` | V2 predictions and flags for matched comparisons. |
| `referencia_v2/requirements.txt` | Pinned Python dependencies for this workflow. |
| `referencia_v2/schema_modelos_finais.json` | V2 feature order and export metadata. |
| `referencia_v2/sgie_estimators.py` | Estimator definitions required to load archived models. |
| `referencia_v2/treino_referencia.csv` | Reference training records for comparison. |
| `referencia_v2/validar_agosto2026.py` | Earlier August evaluation script. |
| `referencia_v2/workbook_data.json` | Structured workbook data. |
| `requirements_v3.txt` | V3 Python dependencies. |
| `resultados_v3/RELATORIO_VALIDACAO_V3.md` | External evaluation report. |
| `resultados_v3/auditoria_v3.json` | V3 external checks and counts. |
| `resultados_v3/comparacao_agregada_descritiva.csv` | Aggregate comparison across evaluation versions. |
| `resultados_v3/comparacao_diaria_pareada_kWh.csv` | Daily energy totals for paired hours. |
| `resultados_v3/comparacao_pareada_v2_v3.csv` | V2 and V3 scores on matched hours. |
| `resultados_v3/graficos/energia_diaria_pareada_v3.png` | Daily paired energy plot. |
| `resultados_v3/graficos/mae_pareado_v2_v3.png` | Paired August MAE plot. |
| `resultados_v3/graficos/rmse_pareado_v2_v3.png` | Paired August RMSE plot. |
| `resultados_v3/metricas_diarias_v3.csv` | Daily August scores. |
| `resultados_v3/metricas_gerais_v3.csv` | August aggregate scores for Table III. |
| `resultados_v3/previsoes_horarias_v3.csv` | Hourly predictions, persistence, timestamps and selection flags. |
| `sgie_estimators.py` | Estimator definitions required to load archived models. |
| `validar_agosto2026_v3.py` | Runs August inference and compares against V2. |

