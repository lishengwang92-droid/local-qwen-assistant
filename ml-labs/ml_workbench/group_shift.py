"""Demonstrate row split versus leave-new-station-out and two MAE estimands."""
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupKFold, KFold

def data(seed=42):
    rng=np.random.default_rng(seed); rows=[]
    for g in range(20):
        n=int(rng.integers(20,85))
        q=rng.normal(2,.7,n);season=rng.uniform(0,6.28,n)
        terrain=rng.normal(); drift=rng.normal(0,2.2)
        y=6+.65*q+np.sin(season)+.4*terrain+drift+rng.normal(0,.55,n)
        rows.extend(zip([g]*n,q,np.sin(season),np.cos(season),[terrain]*n,y))
    return pd.DataFrame(rows,columns=['station','log_flow','season_sin','season_cos','terrain','target'])

def run(seed=42):
    df=data(seed); x=df[['log_flow','season_sin','season_cos','terrain']]; y=df.target
    out=[]
    for design, splits in [('row_random',KFold(5,shuffle=True,random_state=seed).split(x)),('station_holdout',GroupKFold(5).split(x,y,df.station))]:
        for fold,(tr,te) in enumerate(splits):
            common=len(set(df.station.iloc[tr])&set(df.station.iloc[te]))
            if design=='station_holdout': assert common==0
            for name,m in [('train_median',DummyRegressor(strategy='median')),('random_forest',RandomForestRegressor(n_estimators=48,min_samples_leaf=4,random_state=seed,n_jobs=1))]:
                m.fit(x.iloc[tr],y.iloc[tr])
                for i,e in zip(te,np.abs(m.predict(x.iloc[te])-y.iloc[te].to_numpy())):
                    out.append((design,fold,name,int(i),int(df.station.iloc[i]),float(e),common))
    pred=pd.DataFrame(out,columns=['design','fold','model','row','station','abs_error','shared_stations'])
    pooled=pred.groupby(['design','model']).abs_error.mean().rename('pooled_mae')
    station=pred.groupby(['design','model','station']).abs_error.mean().groupby(level=[0,1]).mean().rename('station_equal_mae')
    return pd.concat([pooled,station],axis=1).reset_index(),pred
