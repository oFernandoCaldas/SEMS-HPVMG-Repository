# SEMS HPVMG

## Manuscript identification

**Title:** SEMS HPVMG: An IoT- and AI-Based Smart Energy Management System for Decision Support in Hybrid Photovoltaic Microgrids

**IEEE Latin America Transactions | Manuscript ID 10868**

**Authors:** Fernando da Cruz Caldas, Marcel Souza Mattos, Lizandro de Souza Oliveira, and Gabriel de Borba Luche

**Affiliation of all authors:** Instituto Federal de Educação, Ciência e Tecnologia Sul-rio-grandense (IFSul), Campus Pelotas, Pelotas, Rio Grande do Sul, Brazil

**Corresponding author:** Fernando da Cruz Caldas (fernandocaldas.pl466@academico.ifsul.edu.br)

## Scope

This single repository contains the scripts, input datasets, exported models,
archived predictions, metrics, supplementary analyses, and documentation used
to support the predictive results reported in manuscript 10868. The material is
organized into three internal modules so that the main training workflow, the
retrospective external evaluation, and the supplementary revision analyses can
be examined independently from one public GitHub address.

The archived artifacts should be preserved before any refit. Serialized model
files must be loaded only from this trusted repository.

## Repository structure

| Directory or file | Purpose |
|---|---|
| `training_pipeline/` | Historical generation and meteorological inputs, preprocessing, hyperparameter selection, Leave-One-Month-Out evaluation, chronological test, exported models, archived predictions, and final plots. |
| `external_evaluation/` | August 2026 inputs, 24-hour persistence references, exported models, eligibility masks, hourly predictions, metrics, and workflow pseudocode. |
| `revision_analyses/` | Irradiance-filter sensitivity, residual-generation records, search-boundary checks, normalized errors, and independent verification scripts. |
| `verify_repository.py` | Standard-library entry point that verifies file integrity and recalculates the archived predictive metrics. It does not retrain models. |
| `MANIFEST_SHA256.json` | Repository-wide file paths, byte sizes, and SHA-256 digests. |

Every internal module has its own README with a complete file inventory and a
description of each distributed file. The module manifests record the byte size
and SHA-256 digest of every archived file in that module.

## Correspondence with the paper

| Paper item | Reproduction entry point | Archived evidence |
|---|---|---|
| Table II | `training_pipeline/executar.py` | `training_pipeline/resultados/.../FINAL/` and `schema_modelos_finais_v3.json` |
| Table III, pooled LOMO and chronological protocols | `training_pipeline/executar.py` | `metricas_lomo_agrupadas.csv`, `metricas_cronologicas.csv`, and archived hourly predictions |
| Table III, August 2026 | `external_evaluation/validar_agosto2026_v3.py` | `external_evaluation/resultados_v3/metricas_gerais_v3.csv` and `previsoes_horarias_v3.csv` |
| Table IV | `training_pipeline/executar.py` | `metricas_lomo_mensais.csv` and `predicoes_lomo.csv` |
| nRMSE and eligibility sensitivity | `revision_analyses/auditar.py` | `revision_analyses/resultados/nrmse.csv`, `eligibility.csv`, and sensitivity tables |
| Exported model integrity | `verify_repository.py` | Module manifests and hashes in `schema_modelos_finais_v3.json` |
| Operational workflows | Documentation only | `external_evaluation/referencia_v2/P01` through `P06` |

## Quick verification of archived results

Use Python 3.12 or later. No third-party packages are required for this check.
From the repository root, run:

```bash
python verify_repository.py
```

The command verifies the repository-wide manifest and the three module
manifests, recalculates the metrics in Tables III and IV from the archived
hourly predictions, and compares the four exported model hashes. A successful
run ends with:

```text
Archived scores and model hashes agree.
```

This quick verification does not retrain the models.

## Numerical environment and full training workflow

The archived primary workflow used Python 3.12.14. Create an isolated
environment and install the pinned dependencies:

```bash
python -m venv .venv
```

Windows Command Prompt:

```text
.venv\Scripts\activate.bat
python -m pip install -r training_pipeline/requirements.txt
```

Linux or macOS:

```bash
source .venv/bin/activate
python -m pip install -r training_pipeline/requirements.txt
```

For a fresh training run, first copy the repository and move the archived
`training_pipeline/resultados` directory outside the working copy. Then run:

```bash
cd training_pipeline
python executar.py --workers 1
```

Completed tasks may otherwise be reused by the workflow. A fresh fit can
replace artifacts or change their hashes. See `training_pipeline/README.md`,
`training_pipeline/PROTOCOLO.md`, and `training_pipeline/LEIA_ME.md` for the
complete protocol, variables, filters, time alignment, candidate grids, and
output inventory.

## Retrospective external evaluation

After installing the training dependencies, run from the external module:

```bash
cd external_evaluation
python validar_agosto2026_v3.py
```

The primary retrospective external results use 311 eligible hourly intervals
from August 2026. The July 31 generation records are included only to provide
the 24-hour persistence references required for August 1. See
`external_evaluation/README.md` for the inputs, eligibility rules, exported
models, outputs, and limitations.

## Supplementary revision analyses

The archived supplementary outputs can be reproduced with:

```bash
cd revision_analyses
python auditar.py ../training_pipeline ../external_evaluation ./recomputed
```

This analysis evaluates the irradiance eligibility rule, residual positive
generation, XGBoost estimator-count boundary, fixed-hyperparameter refits, and
mean-normalized RMSE. It does not repeat the complete LOMO or chronological
model-selection procedure. See `revision_analyses/README.md` for the complete
file inventory and interpretation limits.

## Data and model provenance

The training module contains the historical generation and meteorological
input files used in the primary experiment. The external module contains the
August 2026 generation, weather, persistence, and prediction records used in
the retrospective external evaluation. The four exported deployment models
are distributed in both the training and external modules; their SHA-256
digests are checked against the final model schema.

The analysis retains `SystemProduction` as the target. Files identify the
eligibility masks, paired timestamps, model predictions, persistence values,
and sample counts needed to audit the reported metrics.

## Scope of operational materials

The operational workflow pseudocode and supporting records document the
implemented supervisory, alert, and conversational processes at the level
reported in the manuscript. Historical operating events cannot be fully
replayed from these files. Proprietary supervisory source code is not publicly
distributed. These limits do not affect reproduction of the predictive metrics
from the archived datasets and predictions.

## Detailed file descriptions

- [`training_pipeline/README.md`](training_pipeline/README.md): complete inventory of the training, validation, model, prediction, and plot files.
- [`external_evaluation/README.md`](external_evaluation/README.md): complete inventory of the retrospective external evaluation and operational documentation.
- [`revision_analyses/README.md`](revision_analyses/README.md): complete inventory of the supplementary analyses and verification outputs.

## Citation

When using these materials, cite manuscript 10868 and identify the exact
repository version or commit used. The final bibliographic metadata should be
updated after publication.
