"""Validação externa retrospectiva. Modelos congelados; nenhum fit é executado."""
from pathlib import Path
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']: os.environ[key]='1'
import json, hashlib
import numpy as np
import pandas as pd
import pvlib, joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE=Path(__file__).resolve().parent
MODELS=['KRR','MLP','SVR','XGBoost']
FEATURES=['GHI','AirTemperature','WindSpeed']
TZ='America/Sao_Paulo'

def metric(y,p,b):
    y,p,b=[np.asarray(x,float) for x in (y,p,b)]
    rm=np.sqrt(np.mean((p-y)**2)); rb=np.sqrt(np.mean((b-y)**2))
    return dict(n=len(y),RMSE_kWh=rm,MAE_kWh=np.mean(abs(p-y)),R2=1-np.sum((p-y)**2)/np.sum((y-y.mean())**2) if np.var(y)>0 else None,
                MBE_kWh=np.mean(p-y),Skill_pct=100*(1-rm/rb) if rb else None,real_kWh=y.sum(),prevista_kWh=p.sum(),persistencia_kWh=b.sum(),
                nRMSE_media_pct=100*rm/y.mean(),nRMSE_capacidade_pct=100*rm/10,desvio_energia_pct=100*(p.sum()/y.sum()-1))

def main():
    d=pd.read_csv(BASE/'dados/entradas_horarias.csv')
    d.index=pd.DatetimeIndex(pd.to_datetime(d.pop('timestamp'),utc=True)).tz_convert(TZ)
    assert d.index.equals(pd.date_range('2026-07-31',periods=768,freq='h',tz=TZ))
    assert np.isfinite(d[FEATURES+['SystemProduction']]).all().all()
    schema=json.loads((BASE/'schema_modelos_finais.json').read_text())
    a=d.loc['2026-08-01':'2026-08-31'].copy()
    a['persistencia']=d.SystemProduction.reindex(a.index-pd.Timedelta(hours=24)).to_numpy()
    a['baseline_timestamp']=a.index-pd.Timedelta(hours=24)
    a['emissao_teorica']=a.index.normalize()-pd.Timedelta(days=1)+pd.Timedelta(hours=21)
    a['zenite']=pvlib.solarposition.get_solarposition(a.index-pd.Timedelta(minutes=30),latitude=-31.81,longitude=-52.36,altitude=14).zenith.to_numpy()
    a['meteo_valida']=np.isfinite(a[FEATURES]).all(axis=1)&a.GHI.ge(0)&a.WindSpeed.ge(0)
    a['solar']=a.zenite.le(90)
    a['geracao_positiva']=np.isfinite(a.SystemProduction)&a.SystemProduction.gt(0)
    a['persistencia_positiva']=np.isfinite(a.persistencia)&a.persistencia.gt(0)
    a['baseline_disponivel']=a.baseline_timestamp.le(a.emissao_teorica)
    a['elegivel']=a.meteo_valida&a.solar&a.geracao_positiva&a.persistencia_positiva&a.baseline_disponivel
    a['dia']=a.index.strftime('%Y-%m-%d')
    zs=np.array([pvlib.solarposition.get_solarposition(a.index+pd.Timedelta(minutes=m),latitude=-31.81,longitude=-52.36,altitude=14).zenith.to_numpy() for m in range(-60,1,5)])
    dark=(zs>90).all(axis=0)
    a['status_solar']=np.where(a.solar,'dominio_solar',np.where(dark,'noite','intervalo_parcial_nao_validado'))
    summary=[]; daily=[]; hashes={}; limits={}
    for name in MODELS:
        f=BASE/'modelos'/f'{name}.joblib';hashes[name]=hashlib.sha256(f.read_bytes()).hexdigest()
        assert hashes[name]==schema[name]['sha256'], f'Modelo alterado: {name}'
        model=joblib.load(f);limits[name]=model.maximo_
        # Apenas meteorologia entra no modelo; geração atual e persistência são referências de avaliação.
        a[name+'_bruta']=model.predict_raw(a[FEATURES]);a[name]=model.predict(a[FEATURES])
        a[name+'_operacional']=a[name].where(~dark,0)
        v=a.loc[a.elegivel]
        summary.append({'modelo':name,**metric(v.SystemProduction,v[name],v.persistencia),'n_limitadas':int((v[name]!=v[name+'_bruta']).sum()),'RMSE_bruta_kWh':float(np.sqrt(np.mean((v[name+'_bruta']-v.SystemProduction)**2)))})
    v=a.loc[a.elegivel]
    summary.append({'modelo':'Persistencia',**metric(v.SystemProduction,v.persistencia,v.persistencia),'n_limitadas':0,'RMSE_bruta_kWh':None})
    for day,g in a.groupby('dia'):
        v=g.loc[g.elegivel]
        assert len(v)>=2
        for name in MODELS+['Persistencia']:
            daily.append({'dia':day,'modelo':name,**metric(v.SystemProduction,v.persistencia if name=='Persistencia' else v[name],v.persistencia),'real_dia_todos_horarios_kWh':float(g.SystemProduction.sum())})
        fig,axes=plt.subplots(2,2,figsize=(13,8),sharex=True,sharey=True)
        for ax,name in zip(axes.flat,MODELS):
            ax.plot(g.index.hour,g.SystemProduction.where(g.elegivel),color='#222222',label='Geração real',marker='o',ms=3)
            ax.plot(g.index.hour,g.persistencia.where(g.elegivel),color='#d58b22',ls='--',label='Persistência',marker='o',ms=3)
            ax.plot(g.index.hour,g[name].where(g.elegivel),color='#2166ac',label=name,marker='o',ms=3)
            mm=metric(v.SystemProduction,v[name],v.persistencia)
            ax.set_title(f'{name} | RMSE {mm["RMSE_kWh"]:.3f} kWh | {len(v)} horários')
            ax.set_xlim(0,23);ax.set_xticks(range(0,24,2));ax.grid(alpha=.2);ax.set_xlabel('Hora local (UTC−3)');ax.set_ylabel('Energia horária (kWh)')
        axes[0,0].legend(fontsize=9)
        fig.suptitle(f'Validação externa retrospectiva | {day} | Rendimento do inversor',fontsize=14)
        fig.text(.5,.012,'Somente horários elegíveis; lacunas não são zeros. Modelos finais sem retreinamento.',ha='center',fontsize=10)
        fig.tight_layout(rect=(0,.035,1,.95));fig.savefig(BASE/'graficos'/f'{day}.png',dpi=120);plt.close(fig)
    sm=pd.DataFrame(summary);dy=pd.DataFrame(daily)
    a.index.name='timestamp';a.to_csv(BASE/'previsoes_horarias_auditoria.csv');sm.to_csv(BASE/'metricas_gerais.csv',index=False);dy.to_csv(BASE/'metricas_diarias.csv',index=False)
    wide=dy.pivot(index='dia',columns='modelo',values='prevista_kWh')[MODELS+['Persistencia']]
    wide.insert(0,'Real_recorte',dy.query("modelo=='KRR'").set_index('dia').real_kWh)
    wide.insert(0,'n_horas',dy.query("modelo=='KRR'").set_index('dia').n)
    wide['Real_todos_horarios']=dy.query("modelo=='KRR'").set_index('dia').real_dia_todos_horarios_kWh
    wide.to_csv(BASE/'comparacao_diaria_kWh.csv')
    fig,axes=plt.subplots(2,2,figsize=(13,8),sharex=True,sharey=True)
    for ax,name in zip(axes.flat,MODELS):
        ax.plot(range(1,32),wide.Real_recorte,color='#222222',label='Geração real',lw=1.7)
        ax.plot(range(1,32),wide.Persistencia,color='#d58b22',ls='--',label='Persistência',lw=1.3)
        ax.plot(range(1,32),wide[name],color='#2166ac',label=name,lw=1.5)
        ax.set_title(name);ax.grid(alpha=.2);ax.set_xlabel('Dia de agosto de 2026');ax.set_ylabel('Soma nos horários avaliados (kWh)');ax.set_xticks([1,5,10,15,20,25,31])
    axes[0,0].legend(fontsize=9);fig.suptitle('Agosto de 2026 | comparação diária | Rendimento do inversor',fontsize=14)
    fig.text(.5,.01,'Somas pareadas apenas nos horários elegíveis; não representam a energia integral dos dias.',ha='center')
    fig.tight_layout(rect=(0,.03,1,.95));fig.savefig(BASE/'graficos/resumo_diario.png',dpi=140);plt.close(fig)
    train=pd.read_csv(BASE/'dados/treino_referencia.csv')
    ranges=[]
    for feature in FEATURES:
        lo,hi=train[feature].min(),train[feature].max();ranges.append(dict(variavel=feature,min_treino=lo,max_treino=hi,min_externo=a.loc[a.elegivel,feature].min(),max_externo=a.loc[a.elegivel,feature].max(),fora_faixa=int((a.elegivel&((a[feature]<lo)|(a[feature]>hi))).sum())))
    pd.DataFrame(ranges).to_csv(BASE/'dominio_entradas.csv',index=False)
    audit={'periodo':'2026-08-01 a 2026-08-31','baseline_apenas':'2026-07-31','alvo':'Rendimento do inversor (kWh), confirmado pelo usuário','natureza':'validacao externa retrospectiva com meteorologia historica','retreinamento':False,'horas':len(a),'horas_elegiveis':int(a.elegivel.sum()),'dias':a.dia.nunique(),'geracao_zero':int(a.SystemProduction.eq(0).sum()),'positivos_fora_solar':int((a.geracao_positiva&~a.solar).sum()),'solar_geracao_positiva':int((a.solar&a.geracao_positiva).sum()),'excluidos_persistencia_entre_solares_positivos':int((a.solar&a.geracao_positiva&~a.persistencia_positiva).sum()),'energia_total_inversor_kWh':float(a.SystemProduction.sum()),'energia_avaliada_kWh':float(a.loc[a.elegivel,'SystemProduction'].sum()),'modelos_sha256':hashes,'limites_superiores_kWh':limits,'available_at':'ausente; disponibilidade histórica assumida no encerramento do intervalo','timestamps':'preservados; fim do intervalo conforme protocolo de treinamento; relatório Huawei não explicita esta convenção'}
    (BASE/'auditoria.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
    payload={'summary':summary,'daily':daily,'wide':wide.reset_index().to_dict('records'),'hourly':a.reset_index().astype({'timestamp':str,'baseline_timestamp':str,'emissao_teorica':str}).to_dict('records'),'audit':audit}
    (BASE/'workbook_data.json').write_text(json.dumps(payload,ensure_ascii=False,default=lambda x: int(x) if isinstance(x,np.integer) else float(x)))
    print(sm.to_string(index=False));print(json.dumps(audit,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
