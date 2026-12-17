from pathlib import Path
import json, hashlib, shutil, zipfile, os, sys, subprocess
import numpy as np
import pandas as pd
import pvlib, joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
V2=ROOT/'referencia_v2'
V3=ROOT/'modelos_v3'
OUT=ROOT
RES=OUT/'resultados_v3'; RES.mkdir(exist_ok=True)
(RES/'graficos').mkdir(exist_ok=True)
models=['KRR','MLP','SVR','XGBoost']
TZ='America/Sao_Paulo'
lat,lon,alt=-31.81,-52.36,14.0
# Reuse the exact timestamped, normalized input CSV from the V2 package.
d=pd.read_csv(V2/'entradas_horarias.csv')
d.index=pd.DatetimeIndex(pd.to_datetime(d.pop('timestamp'),utc=True)).tz_convert(TZ)
assert d.index.equals(pd.date_range('2026-07-31',periods=768,freq='h',tz=TZ))
assert np.isfinite(d[['AirTemperature','WindSpeed','GHI','SystemProduction']]).all().all()
# V3 interval convention: target at t covers [t,t+1h); align GHI from t+1h.
allidx=d.index
a=d.loc['2026-08-01':'2026-08-31'].copy()
a['GHI_source_timestamp']=a.index+pd.Timedelta(hours=1)
a['GHI_V3']=d['GHI'].reindex(a['GHI_source_timestamp']).to_numpy()
a['persistencia']=d.SystemProduction.reindex(a.index-pd.Timedelta(hours=24)).to_numpy()
a['baseline_timestamp']=a.index-pd.Timedelta(hours=24)
a['emissao_teorica']=a.index.normalize()-pd.Timedelta(days=1)+pd.Timedelta(hours=21)
a['zenite_timestamp']=a.index+pd.Timedelta(minutes=30)
a['zenite_V3']=pvlib.solarposition.get_solarposition(a['zenite_timestamp'],latitude=lat,longitude=lon,altitude=alt).zenith.to_numpy()
a['meteo_valida_V3']=np.isfinite(a[['GHI_V3','AirTemperature','WindSpeed']]).all(axis=1)&a.GHI_V3.ge(0)&a.WindSpeed.ge(0)
a['solar_V3']=a.zenite_V3.le(90)
a['geracao_positiva']=a.SystemProduction.gt(0)
a['ghi_zero_virtual']=a.GHI.eq(0)&a.geracao_positiva
a['persistencia_positiva']=a.persistencia.gt(0)
a['baseline_disponivel']=a.baseline_timestamp.le(a.emissao_teorica)
a['elegivel_V3']=a.meteo_valida_V3&a.solar_V3&a.geracao_positiva&a.persistencia_positiva&a.baseline_disponivel&~a.ghi_zero_virtual
a['dia']=a.index.strftime('%Y-%m-%d')
# Compare mask with V2, whose immutable hourly output is retained under referencia_v2.
v2=pd.read_csv(V2/'previsoes_horarias_auditoria.csv')
v2.index=pd.DatetimeIndex(pd.to_datetime(v2.pop('timestamp'),utc=True)).tz_convert(TZ)
a['elegivel_V2']=v2['elegivel'].reindex(a.index).fillna(False).astype(bool)
a['zenite_V2']=v2['zenite'].reindex(a.index).to_numpy()
for m in models: a[m+'_V2']=v2[m].reindex(a.index).to_numpy()
a['elegivel_comum']=a.elegivel_V3&a.elegivel_V2
schema_path=V3/'schema_modelos_finais_v3.json'
schema=json.loads(schema_path.read_text())
model_hashes={}; limits={}
# Use the exported FINAL models verbatim. No fit, selection or external calibration.
sys.path.insert(0,str(ROOT))
for name in models:
    p=V3/f'{name}.joblib'
    model_hashes[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    assert model_hashes[name]==schema['models'][name]['sha256'],name
    model=joblib.load(p); limits[name]=float(model.maximo_)
    valid=a['elegivel_V3']
    X=a.loc[valid,['GHI_V3','AirTemperature','WindSpeed']].copy()
    X.columns=['GHI','AirTemperature','WindSpeed']
    a[name+'_V3_bruta']=np.nan; a[name+'_V3']=np.nan
    a.loc[valid,name+'_V3_bruta']=model.predict_raw(X)
    a.loc[valid,name+'_V3']=model.predict(X)

for name in models:
    assert a.loc[a.ghi_zero_virtual,name+'_V3'].isna().all(), f'Zero virtual usado em inferência: {name}'

# Metrics are computed on the designated population. Skill denominator is paired persistence.
def markdown_table(frame):
    cols=list(frame.columns)
    rows=['| '+' | '.join(map(str,cols))+' |','| '+' | '.join(['---']*len(cols))+' |']
    for _,r in frame.iterrows():
        vals=[]
        for x in r.tolist():
            vals.append(f'{x:.4f}' if isinstance(x,(float,np.floating)) else str(x))
        rows.append('| '+' | '.join(vals)+' |')
    return '\n'.join(rows)

def metric(y,p,b):
    y,p,b=[np.asarray(x,dtype=float) for x in (y,p,b)]
    rm=float(np.sqrt(np.mean((p-y)**2)))
    return {'n':int(len(y)),'RMSE_kWh':rm,'MAE_kWh':float(np.mean(np.abs(p-y))),
      'R2':float(1-np.sum((p-y)**2)/np.sum((y-y.mean())**2)) if np.var(y)>0 else None,
      'MBE_kWh':float(np.mean(p-y)), 'Skill_pct':float(100*(1-rm/np.sqrt(np.mean((b-y)**2)))) if len(y)>0 and np.sqrt(np.mean((b-y)**2))>0 else None,
      'real_kWh':float(y.sum()),'prevista_kWh':float(p.sum()),'persistencia_kWh':float(b.sum()),
      'desvio_energia_pct':float(100*(p.sum()/y.sum()-1)) if y.sum()!=0 else None}

summary=[]; paired=[]; daily=[]
v=a[a.elegivel_V3]
summary.append({'protocolo':'V3_mask','modelo':'Persistencia',**metric(v.SystemProduction,v.persistencia,v.persistencia),'n_limitadas':0})
for name in models:
    v=a[a.elegivel_V3]
    summary.append({'protocolo':'V3_mask','modelo':name,**metric(v.SystemProduction,v[name+'_V3'],v.persistencia), 'n_limitadas':int((v[name+'_V3']!=v[name+'_V3_bruta']).sum())})
    c=a[a.elegivel_comum]
    paired.append({'modelo':name,'n_comum':int(len(c)),**{f'{k}_V2':val for k,val in metric(c.SystemProduction,c[name+'_V2'],c.persistencia).items() if k in ['RMSE_kWh','MAE_kWh','R2','MBE_kWh','Skill_pct','prevista_kWh','desvio_energia_pct']},**{f'{k}_V3':val for k,val in metric(c.SystemProduction,c[name+'_V3'],c.persistencia).items() if k in ['RMSE_kWh','MAE_kWh','R2','MBE_kWh','Skill_pct','prevista_kWh','desvio_energia_pct']}})
    for k in ['RMSE_kWh','MAE_kWh','R2','MBE_kWh','Skill_pct','prevista_kWh','desvio_energia_pct']:
        paired[-1]['delta_'+k+'_V3_menos_V2']=paired[-1].get(k+'_V3')-paired[-1].get(k+'_V2')
for day,g in a.groupby('dia'):
    v=g[g.elegivel_V3]
    for name in models+['Persistencia']:
        p=v.persistencia if name=='Persistencia' else v[name+'_V3']
        daily.append({'dia':day,'modelo':name,**metric(v.SystemProduction,p,v.persistencia)})

sm=pd.DataFrame(summary); pair=pd.DataFrame(paired); dy=pd.DataFrame(daily)
sm.to_csv(RES/'metricas_gerais_v3.csv',index=False)
pair.to_csv(RES/'comparacao_pareada_v2_v3.csv',index=False)
dy.to_csv(RES/'metricas_diarias_v3.csv',index=False)
a.index.name='timestamp'; a.to_csv(RES/'previsoes_horarias_v3.csv')
# Daywise paired energy totals on common samples.
wc=a[a.elegivel_comum].copy(); rows=[]
for day,g in wc.groupby('dia'):
    row={'dia':day,'n_horarios':len(g),'real_kWh':g.SystemProduction.sum(),'persistencia_kWh':g.persistencia.sum()}
    for name in models: row[name+'_V2_kWh']=g[name+'_V2'].sum(); row[name+'_V3_kWh']=g[name+'_V3'].sum()
    rows.append(row)
pd.DataFrame(rows).to_csv(RES/'comparacao_diaria_pareada_kWh.csv',index=False)
# A descriptive comparison against the source report; not a model selection step.
orig=pd.read_csv(V2/'metricas_gerais.csv')
comp=[]
for name in models:
    old=orig[orig.modelo==name].iloc[0]; new=sm[sm.modelo==name].iloc[0]
    comp.append({'modelo':name,'n_V2_publicado':int(old.n),'n_V3':int(new.n),'RMSE_V2_kWh':old.RMSE_kWh,'RMSE_V3_kWh':new.RMSE_kWh,'MAE_V2_kWh':old.MAE_kWh,'MAE_V3_kWh':new.MAE_kWh,'delta_RMSE_kWh':new.RMSE_kWh-old.RMSE_kWh,'delta_MAE_kWh':new.MAE_kWh-old.MAE_kWh,'nota':'populações diferentes; usar comparação pareada para inferência descritiva'})
pd.DataFrame(comp).to_csv(RES/'comparacao_agregada_descritiva.csv',index=False)
# Audit summary.
audit={'natureza':'validacao externa retrospectiva; sem treinamento, ajuste ou selecao por campanha','periodo':'2026-08-01 a 2026-08-31','baseline_persistencia':'2026-07-31 ate a disponibilidade teorica 21h; previsao t-24h','alvo':'SystemProduction (kWh)','regra_intervalo':'SystemProduction(t) representa [t,t+1h)','GHI':'GHI(t+1h), recurso de Open-Meteo no timestamp seguinte','zenite':'recalculado em t+30min; limite 90 graus','temperatura_vento':'mantidos em t; vento km/h convertido para m/s na entrada normalizada original','horarios_agosto':len(a),'elegiveis_V2':int(a.elegivel_V2.sum()),'elegiveis_V3':int(a.elegivel_V3.sum()),'intersecao_elegivel_V2_V3':int(a.elegivel_comum.sum()),'V3_apenas':int((a.elegivel_V3&~a.elegivel_V2).sum()),'V2_apenas':int((a.elegivel_V2&~a.elegivel_V3).sum()),'zeros_geracao_agosto':int(a.SystemProduction.eq(0).sum()),'zeros_virtuais_excluidos_conforme_regra':int(a.ghi_zero_virtual.sum()),'intervalos_sem_GHI_tmais1':int(a.GHI_V3.isna().sum()),'ultima_fonte_GHI_disponivel':'2026-08-31 23:00 local','faltante_para_ultima_hora':'01/09/2026 00:00, portanto previsao V3 nao produzida nesse intervalo','modelos_sha256':model_hashes,'limites_superiores_modelo_kWh':limits,'disponibilidade_real_da_meteorologia':'nao fornecida; a campanha usa historico observado e nao boletins arquivados com issued_at','observacao':'As métricas V3 usam previsões limitadas dos modelos exportados. O script só executa inferência nas linhas elegíveis; as demais permanecem sem previsão V3 no arquivo horário.'}
(RES/'auditoria_v3.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
# Charts: direct same-timestamp comparison and V3 absolute metrics.
for metric,title,fn in [('RMSE_kWh','RMSE pareado V2 × V3','rmse_pareado_v2_v3.png'),('MAE_kWh','MAE pareado V2 × V3','mae_pareado_v2_v3.png')]:
    fig,ax=plt.subplots(figsize=(8.6,4.8)); x=np.arange(len(models)); w=.36
    ax.bar(x-w/2,[pair.loc[pair.modelo==m,metric+'_V2'].iloc[0] for m in models],w,label='V2',color='#8293a5')
    ax.bar(x+w/2,[pair.loc[pair.modelo==m,metric+'_V3'].iloc[0] for m in models],w,label='V3',color='#168c83')
    ax.set_xticks(x,models); ax.set_ylabel(metric.replace('_kWh',' (kWh)')); ax.set_title(title+f' ({int(a.elegivel_comum.sum())} horários comuns)'); ax.grid(axis='y',alpha=.25); ax.legend(frameon=False); fig.tight_layout(); fig.savefig(RES/'graficos'/fn,dpi=170); plt.close(fig)
# model outputs by month/day are tabulated in the CSVs; temporal graph on daily energy sums.
wide=pd.DataFrame(rows)
fig,ax=plt.subplots(figsize=(11,5.2)); xx=np.arange(len(wide)); ax.plot(xx,wide.real_kWh,marker='o',label='Real')
for m in models: ax.plot(xx,wide[m+'_V3_kWh'],marker='.',label=m)
ax.set_xticks(xx,wide.dia.str[-2:],rotation=0); ax.set_xlabel('Dia de agosto de 2026'); ax.set_ylabel('Energia acumulada nos horários comuns (kWh)'); ax.set_title('Somas diárias pareadas: geração observada e previsões V3'); ax.grid(alpha=.25); ax.legend(frameon=False,ncol=3); fig.tight_layout(); fig.savefig(RES/'graficos/energia_diaria_pareada_v3.png',dpi=170); plt.close(fig)
# Human-readable results report.
lines=['# Validação externa agosto de 2026 com modelos V3','','## Protocolo','',
'A avaliação aplicou, sem retreinamento, calibração ou seleção externa, os quatro modelos finais exportados pelo pipeline V3. Os dados meteorológicos e de geração foram reutilizados do pacote de validação anterior. A saída guarda os arquivos V2 intactos em `referencia_v2/`.','',
'Para a versão V3, `SystemProduction(t)` foi tratado como energia do intervalo `[t,t+1h)`. A GHI foi alinhada com o valor em `t+1h`, e o zênite solar foi recalculado em `t+30 min`. Temperatura e velocidade do vento permaneceram em `t`; o vento já está em m/s na série normalizada. A persistência usa a geração de `t−24h` e o corte teórico de disponibilidade às 21h, conforme o protocolo anterior.','',
'As métricas principais de V3 usam horas com geração positiva, persistência positiva disponível, meteorologia alinhada válida e zênite ≤90°. Mantém-se a regra acordada de excluir em bloco os casos de geração positiva com GHI original igual a zero, sem auditoria individual; eles são tratados como zeros virtuais. A tabela pareada V2/V3 usa somente os timestamps elegíveis nas duas versões. A previsão modelada limitada é usada nas métricas; horários fora da máscara permanecem no CSV sem inferência V3.','',
'## Cobertura','',f"- Horários de agosto: {len(a)}.",f"- Elegíveis V2: {int(a.elegivel_V2.sum())}.",f"- Elegíveis V3: {int(a.elegivel_V3.sum())}.",f"- Interseção pareada: {int(a.elegivel_comum.sum())}.",f"- Apenas V3: {int((a.elegivel_V3&~a.elegivel_V2).sum())}; apenas V2: {int((a.elegivel_V2&~a.elegivel_V3).sum())}, devido às mudanças na máscara solar.",f"- Zeros virtuais excluídos em bloco conforme a regra acordada, sem inspeção individual: {int(a.ghi_zero_virtual.sum())}.",f"- V3 sem GHI(t+1h) por falta do timestamp seguinte: {int(a.GHI_V3.isna().sum())} horário(s). O último recurso meteorológico é 31/08/2026 23h, por isso a hora final não tem GHI alinhada.",
'- A série termina em 31/08/2026 23h. A falta do GHI de 01/09/2026 00h impede a inferência V3 para esse último timestamp; a linha permanece registrada sem previsão.','',
'## Métricas V3','',markdown_table(sm[['modelo','n','RMSE_kWh','MAE_kWh','R2','MBE_kWh','Skill_pct','real_kWh','prevista_kWh','persistencia_kWh','desvio_energia_pct']]),'','## Comparação pareada com V2','',markdown_table(pair[['modelo','n_comum','RMSE_kWh_V2','RMSE_kWh_V3','delta_RMSE_kWh_V3_menos_V2','MAE_kWh_V2','MAE_kWh_V3','delta_MAE_kWh_V3_menos_V2']]),'','## Interpretação e limites','',
'Esta é uma avaliação retrospectiva com meteorologia histórica observada. O pacote não contém `issued_at` para boletins meteorológicos, portanto os resultados não demonstram desempenho operacional day-ahead. A alteração V3 inclui simultaneamente o alinhamento da GHI e do zênite. A diferença externa não isola o efeito de cada alteração. A amostra é de uma instalação e um mês, e os resultados não estabelecem um vencedor universal.','',
'Os resultados pareados devem ser usados para comparação direta. As métricas agregadas de V2 e V3 podem usar números de horários diferentes. Nenhuma métrica externa foi usada para mudar os modelos.','',
'## Arquivos','',
'- `metricas_gerais_v3.csv`: resultados agrupados da V3 e persistência.',
'- `comparacao_pareada_v2_v3.csv`: métricas nos mesmos horários por modelo.',
'- `previsoes_horarias_v3.csv`: entradas alinhadas, máscaras e previsões por hora.',
'- `metricas_diarias_v3.csv` e `comparacao_diaria_pareada_kWh.csv`: recortes diários.',
'- `auditoria_v3.json`: cobertura, protocolo e hashes dos modelos.',
'- `graficos/`: figuras comparativas.',
'- `validar_agosto2026_v3.py`: script de inferência reprodutível; não chama `.fit()`.']
(RES/'RELATORIO_VALIDACAO_V3.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
# Copy the executable script into the deliverable.
script=OUT/'validar_agosto2026_v3.py'
# script itself will be copied from this current file by caller via __file__ source.
# README.
(OUT/'README.md').write_text('''# Pacote de validação externa com modelos V3\n\nOs dados normalizados, relatório e resultados da execução V2 foram preservados sem alteração em `referencia_v2/`. `resultados_v3/` contém as novas inferências com os modelos finais treinados no V3, comparação pareada e auditoria.\n\nPara reproduzir, configure Python 3.12 com as dependências declaradas em `referencia_v2/requirements.txt`, disponibilize o pacote de treinamento V3 e execute `python validar_agosto2026_v3.py`. O script resolve os modelos V3 a partir do caminho do pacote V3 configurado no início. Ele executa somente inferência.\n\nConsulte `resultados_v3/RELATORIO_VALIDACAO_V3.md`.\n''',encoding='utf-8')
print(sm.to_string(index=False)); print('\nPAIRED\n',pair[['modelo','n_comum','RMSE_kWh_V2','RMSE_kWh_V3','delta_RMSE_kWh_V3_menos_V2','MAE_kWh_V2','MAE_kWh_V3','delta_MAE_kWh_V3_menos_V2']].to_string(index=False));print('\nAUDIT\n',json.dumps(audit,ensure_ascii=False,indent=2))
