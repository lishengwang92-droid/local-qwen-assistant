"""Retrospective hourly reconstruction constrained by known monthly bills."""
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

def make_data(seed=42):
    rng=np.random.default_rng(seed)
    ix=pd.date_range('2023-01-01','2025-01-01',freq='h',inclusive='left',tz='Asia/Shanghai')
    hr=ix.hour.to_numpy(); dow=ix.dayofweek.to_numpy(); doy=ix.dayofyear.to_numpy()
    t=17+11*np.sin(2*np.pi*(doy-100)/365.25)+3*np.sin(2*np.pi*(hr-9)/24)+rng.normal(0,1.3,len(ix))
    business=(dow<5)&(hr>=8)&(hr<19)
    y=20+18*business+0.9*np.maximum(t-24,0)*business+1.4*np.maximum(13-t,0)+rng.normal(0,1.8,len(ix))
    pv=38*np.maximum(np.sin((hr-6)*np.pi/12),0)*(.79+.16*np.sin(2*np.pi*(doy-70)/365.25))
    rate=np.where(np.isin(hr,[9,10,11,17,18,19,20]),1.18,.64)
    return pd.DataFrame(dict(hour=hr,dow=dow,temp=t,load=np.maximum(y,0),pv=pv,rate=rate),index=ix)

def reconcile(profile,bill,months):
    profile=pd.Series(np.maximum(np.asarray(profile,dtype=float),0),index=months)
    s=profile.groupby(level=0).sum()
    if (s<=0).any() or bill.isna().any() or (bill<0).any():raise ValueError('Need positive profile and complete nonnegative bills')
    return profile.to_numpy() * (bill.loc[months].to_numpy() / s.loc[months].to_numpy())

def run(seed=42):
    df=make_data(seed)
    train=df.loc[df.index.year==2023]; test=df.loc[df.index.year==2024].copy()
    assert train.index.max()<test.index.min()
    columns=['hour','dow','temp']
    # Both use the same input time/weather info through the same bins/columns.
    tr=train.assign(temp_bin=pd.cut(train.temp,[-np.inf,0,10,20,24,30,np.inf],labels=False))
    te=test.assign(temp_bin=pd.cut(test.temp,[-np.inf,0,10,20,24,30,np.inf],labels=False))
    table=tr.groupby(['dow','hour','temp_bin']).load.mean()
    fallback=tr.groupby(['dow','hour']).load.mean()
    templ=np.array([table.get((d,h,t),fallback[(d,h)]) for d,h,t in te[['dow','hour','temp_bin']].itertuples(index=False,name=None)])
    learner=HistGradientBoostingRegressor(max_iter=80,max_leaf_nodes=15,random_state=seed).fit(train[columns],train.load)
    months=test.index.strftime('%Y-%m')
    bill=test.load.groupby(months).sum()  # Known retrospective monthly aggregate only.
    tab=[]
    real=np.minimum(test.load,test.pv); ro=float(real.sum()); rs=float((real*test.rate).sum()); total=float(test.pv.sum())
    for m,p in [('temperature_template',templ),('boosted_trees',learner.predict(test[columns]))]:
        fit=reconcile(p,bill,months); own=np.minimum(fit,test.pv)
        error=float(np.abs(pd.Series(fit).groupby(months).sum().to_numpy()-bill.to_numpy()).max())
        tab.append(dict(model=m,hourly_mae=float(np.abs(fit-test.load).mean()),monthly_balance_error_kwh=error,
            pv_self_use_rate_absolute_error_pp=float(abs(own.sum()-ro)/total*100),
            simulated_bill_savings_absolute_error=float(abs((own*test.rate).sum()-rs))))
    return pd.DataFrame(tab),test
