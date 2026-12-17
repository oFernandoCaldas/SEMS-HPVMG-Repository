"""Check archived predictive results using only the Python standard library."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from statistics import fmean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def verify_release(folder):
    manifest = folder / 'MANIFEST_SHA256_V3.json'
    entries = json.loads(manifest.read_text(encoding='utf-8'))
    for record in entries:
        path = folder / record['arquivo']
        if not path.is_file():
            raise FileNotFoundError(f'Missing release file: {path}')
        if hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
            raise ValueError(f'File differs from release: {path}')
    print(f'{folder.name}: {len(entries)} verified files')


if len(sys.argv) == 1:
    P, E = ROOT / 'training_pipeline', ROOT / 'external_evaluation'
elif len(sys.argv) == 3:
    P, E = map(Path, sys.argv[1:])
else:
    raise SystemExit('Usage: python check_tables.py [PIPELINE_PATH EXTERNAL_PATH]')
for folder in (P, E, HERE):
    verify_release(folder)

R = P / 'resultados' / json.loads((P / 'config.json').read_text(encoding='utf-8'))['run_id']
A = E / 'resultados_v3'
MODELS = ['KRR', 'MLP', 'SVR', 'XGBoost']


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def check(label, actual, expected):
    if not math.isclose(actual, float(expected), rel_tol=1e-7, abs_tol=1e-7):
        raise ValueError(f'{label}: calculated {actual}, archived {expected}')


def verify(label, rows, column, reference, target='y'):
    if len({r['timestamp'] for r in rows}) != len(rows):
        raise ValueError(f'Duplicate timestamp in {label}')
    y = [float(r[target]) for r in rows]
    errors = [float(r[column]) - float(r[target]) for r in rows]
    mse = fmean(e*e for e in errors)
    rmse = math.sqrt(mse)
    mean = fmean(y)
    baseline = math.sqrt(fmean((float(r['persistencia']) - float(r[target]))**2 for r in rows))
    values = dict(n=len(y), RMSE_kWh=rmse, MAE_kWh=fmean(map(abs, errors)),
                  R2=1-mse/fmean((v-mean)**2 for v in y), Skill_pct=100*(1-rmse/baseline))
    for key, value in values.items():
        check(label+' '+key, value, reference[key])
    if label in normalized:
        check(label+' nRMSE', 100*rmse/mean, normalized[label])
    print(f'{label:28} {len(y):4} {rmse:.6f} {values["MAE_kWh"]:.6f}')
    return baseline


normalized = {r['protocol']+' '+r['model']: r['nRMSE_pct'] for r in read(HERE/'resultados/nrmse.csv')}
schema = json.loads((R/'schema_modelos_finais_v3.json').read_text(encoding='utf-8'))
for name in MODELS:
    record = schema['models'][name]
    for file in (P/record['file'], E/'modelos_v3'/(name+'.joblib')):
        if hashlib.sha256(file.read_bytes()).hexdigest() != record['sha256']:
            raise ValueError(f'Model hash mismatch: {file}')
lomo = read(R/'predicoes_lomo.csv')
print('Protocol and estimator          n RMSE_kWh MAE_kWh')
for protocol, file in [('LOMO','metricas_lomo_agrupadas.csv'), ('chronological','metricas_cronologicas.csv')]:
    for ref in read(R/file):
        name = ref['modelo']
        model = name if name in MODELS else 'KRR'
        rows = ([r for r in lomo if r['modelo']==model] if protocol=='LOMO'
                else read(R/'CRONO'/model/'predicoes_teste.csv'))
        verify(protocol+' '+name, rows, 'prevista' if name in MODELS else 'persistencia', ref)
external = [r for r in read(A/'previsoes_horarias_v3.csv') if r['elegivel_V3']=='True']
for ref in read(A/'metricas_gerais_v3.csv'):
    if ref['protocolo']=='V3_mask':
        name = ref['modelo']
        verify('external '+name, external, name+'_V3' if name in MODELS else 'persistencia',ref,'SystemProduction')
for ref in read(R/'metricas_lomo_mensais.csv'):
    name, month = ref['modelo'], ref['mes']
    rows = [r for r in lomo if r['modelo']==name and r['mes']==month]
    baseline = verify(month+' '+name, rows, 'prevista', ref)
    check(month+' persistence',baseline,ref['RMSE_persistencia_kWh'])
print('Archived scores and model hashes agree.')
