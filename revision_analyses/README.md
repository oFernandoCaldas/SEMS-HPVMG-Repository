# SEMS HPVMG: An IoT- and AI-Based Smart Energy Management System for Decision Support in Hybrid Photovoltaic Microgrids

**IEEE Latin America Transactions | Manuscript ID 10868**

**Authors:** Fernando da Cruz Caldas, Marcel Souza Mattos, Lizandro de Souza Oliveira, Gabriel de Borba Luche

**Affiliation of all four authors:** Instituto Federal de Educação, Ciência e Tecnologia Sul-rio-grandense (IFSul), Campus Pelotas, Pelotas, Rio Grande do Sul, Brazil

**Corresponding author:** Fernando da Cruz Caldas (fernandocaldas.pl466@academico.ifsul.edu.br)

## Reproducing the reported results

This directory is the supplementary analysis module of the single `SEMS-HPVMG` repository. Run commands from the indicated internal directory and start with a copy of the archived results. A new fit can replace artifacts or change their hashes.

| Paper result | Repository and entry point | Evidence |
|---|---|---|
| `.gitattributes` | Preserves the archived file bytes across Git checkouts, including line endings. |
| `MANIFEST_SHA256_V3.json` | Paths, file sizes and SHA-256 digests for this release, excluding this manifest. |
| Table II | Pipeline, executar.py | FINAL subfolders and exported model schema |
| Table III, pooled monthly and chronological tests | Pipeline, executar.py | metricas_lomo_agrupadas.csv and metricas_cronologicas.csv |
| Table III, August 2026 | External, validar_agosto2026_v3.py | metricas_gerais_v3.csv, V3_mask, 311 paired hours |
| Table IV | Pipeline, executar.py | metricas_lomo_mensais.csv, eight monthly tests |
| Normalization, eligibility and search boundaries | Revision, auditar.py | nrmse.csv, eligibility.csv and xgb_boundary_summary.csv |
| Operational workflows | External, referencia_v2/P01 through P06 | Pseudocode only. Historical operating events cannot be replayed from these files. |

### Quick check with Python 3.12

Before running any experiment, run `python verify_repository.py` from the unified repository root. This standard-library check verifies all manifests, reads saved predictions, compares scores with archived tables, and checks the four exported model hashes. It does not retrain models. `check_tables.py` can also be run directly from this directory.

### Numerical environment

Create an isolated environment with `python -m venv .venv`. On Windows run `.venv\Scripts\activate.bat` in Command Prompt. On Linux or macOS run `source .venv/bin/activate`. Follow the installation and execution steps below. Use the archived `training_pipeline` and `external_evaluation` directories for the supplementary audit. Refitting a model requires a separate working copy to preserve the archived reference.

## Companion modules in this repository

- [`training_pipeline`](../training_pipeline/)
- [`external_evaluation`](../external_evaluation/)
- [`revision_analyses`](../revision_analyses/)

## Supplementary analyses

From this directory install the training environment with `python -m pip install -r ../training_pipeline/requirements.txt`. Run `python auditar.py ../training_pipeline ../external_evaluation ./recomputed`. Compare recomputed outputs with `resultados`. The archived models and solar zenith values are required. The expanded August sample contains 339 intervals including 28 additional morning intervals.

Use trusted serialized models only. Preserve the archived results before rerunning scripts. This inventory covers the files distributed here. Paths are relative to the repository root.

## File inventory

| File | Purpose |
|---|---|
| `check_tables.py` | Recalculates metrics from saved hourly predictions and checks serialized model hashes. |
| `README.md` | Repository scope, reproduction instructions and file inventory. |
| `auditar.py` | Reproduces supplementary checks using Pipeline and External files. |
| `resultados/MLP_search_archive.csv` | Archived MLP search candidates. |
| `resultados/XGBoost_search_archive.csv` | Archived XGBoost candidate settings. |
| `resultados/changed_external_paired.csv` | Additional external hours under aligned irradiance eligibility. |
| `resultados/changed_main_paired.csv` | Changed paired hours in the main period. |
| `resultados/changed_training.csv` | Training records affected by filter changes. |
| `resultados/eligibility.csv` | Sample counts under each eligibility rule. |
| `resultados/environment.json` | Audit environment and input provenance. |
| `resultados/external_predictions.csv` | External predictions for sensitivity checks. |
| `resultados/external_sensitivity.csv` | Scores under alternative irradiance eligibility rules. |
| `resultados/nrmse.csv` | Mean-normalized RMSE by evaluation protocol. |
| `resultados/refit_diagnostics.csv` | Checks on sensitivity refits. |
| `resultados/reproduction.csv` | Maximum discrepancies against saved predictions by model. |
| `resultados/residual.json` | Summary of residual positive generation. |
| `resultados/residual_records.csv` | Individual residual generation observations. |
| `resultados/xgb_boundary_folds.csv` | Fold-level scores by tree count. |
| `resultados/xgb_boundary_summary.csv` | Mean validation error by estimator count. |

## Audit environment and interpretation

The archived audit used Python 3.13.5 and XGBoost 3.1.3. Loading the earlier XGBoost model raised a version warning. The primary V3 environment uses Python 3.12.14 and XGBoost 3.0.5. See resultados/environment.json for archived versions.

## Results and interpretation
- Eligibility: replacing the original GHI zero filter by the aligned GHI zero filter, holding other eligibility conditions fixed, increases the training sample from 2,881 to 3,006 intervals (125 added, 27.60 kWh), the main-period paired mask from 2,823 to 2,929 (106 added, 25.12 kWh; the reference GHI condition is also aligned), and the external paired sample from 311 to 339 (28 added, 6.27 kWh). No originally eligible rows are removed. The 125 additional training intervals occur at 05:00–07:00; all 28 external additions occur at 07:00. The main-period paired count is a mask audit, not recomputed LOMO metrics.
- External mask sensitivity: unchanged V3 models remain best for KRR by RMSE and MAE on the expanded external population; all four outperform persistence in aggregate. On the 28 additional intervals alone, MLP and XGBoost have larger RMSE and MAE than persistence. This is evidence of limited edge-hour performance, not proof of sample representativeness.
- Training-mask sensitivity: supplementary refits with the original final selected hyperparameters, seed and fitting procedure were conducted for both masks (no new hyperparameter selection). Both sets are evaluated on the same external populations, including the 339 expanded intervals. KRR remains best by aggregate RMSE and MAE, and all models still outperform persistence in aggregate. On the additional 28 intervals, MLP and XGBoost still have higher RMSE and MAE than persistence. LOMO and chronological models were not retrained for this supplement. No external results were used for selecting new models or parameters.
- Residual generation: 292 of the 321 original positive-generation/zero-GHI records have midpoint zenith >90 degrees; SystemProduction ranges from 0.01 to 0.05 kWh and PV_kWh is zero in all 292. Of the remaining 29, all have positive aligned GHI; one is excluded from the paired evaluation due to zero persistence. The physical or export-related cause of the residual readings is unknown. PV_kWh is a separate field and was not substituted for SystemProduction.
- Search boundary: original final XGBoost search used depths 1–6 and 50,100,200,400 estimators. The MLP search includes 10 architectures, including single layers of 5–100 neurons. The targeted sensitivity varies only estimator count (1,5,10,20,30,40,50,60,100), retaining all other selected XGBoost parameters and the three original chronological internal validation splits. RMSE for 50 estimators reproduces the original 1.095839 kWh; none of the smaller tested counts improves it under the fixed configuration. 60 gives 1.094556 kWh, an improvement of about 0.12%; no claim of equivalence or global optimality is made. This one-dimensional check is not an exhaustive joint search. No external data were used in the boundary experiment. The primary V3 model is not replaced by this diagnostic.
- nRMSE = 100 × RMSE / mean observed hourly energy, calculated from full-precision archived metrics for each original protocol. The lower absolute RMSE in August does not imply lower relative error.

## Output files
`eligibility.csv`, `changed_*.csv`: mask counts and affected rows. `residual.json`, `residual_records.csv`: residual generation. `external_sensitivity.csv`, `external_predictions.csv`, `refit_diagnostics.csv`, `reproduction.csv`: frozen-model and fixed-hyperparameter refit sensitivity. `xgb_boundary_folds.csv`, `xgb_boundary_summary.csv`, `*_search_archive.csv`: internal boundary check and archived candidate lists. `nrmse.csv`: normalized errors. `environment.json`: environment and source fingerprints.

The original source archives and original results should remain unchanged. If adopting the aligned filter as the new primary protocol, the complete original nested model-selection and evaluation procedure must be rerun; the supplemental fixed-parameter refits alone do not constitute a fully revised primary pipeline.
