"""Synthetic imbalanced classification: thresholds are selected on validation only."""
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def run(seed=42):
    x,y=make_classification(n_samples=1200,n_features=8,n_informative=5,
        weights=[.87,.13],flip_y=.02,random_state=seed)
    x=x.copy(); x[np.random.default_rng(seed).random(x.shape)<.03]=np.nan
    ix=np.arange(len(y))
    train,other=train_test_split(ix,test_size=.4,stratify=y,random_state=seed)
    val,test=train_test_split(other,test_size=.5,stratify=y[other],random_state=seed)
    model=make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),LogisticRegression(random_state=seed))
    model.fit(x[train],y[train])
    vp=model.predict_proba(x[val])[:,1]
    grid=np.linspace(.05,.95,91)
    scores=[f1_score(y[val],vp>=v,zero_division=0) for v in grid]
    threshold=float(grid[int(np.argmax(scores))])
    testp=model.predict_proba(x[test])[:,1]
    base=DummyClassifier(strategy='prior').fit(x[train],y[train]).predict_proba(x[test])[:,1]
    pred=testp>=threshold
    report=dict(test_n=len(test), positive_rate=float(y[test].mean()), selected_threshold=threshold,
      prior_average_precision=float(average_precision_score(y[test],base)),
      model_average_precision=float(average_precision_score(y[test],testp)),
      test_f1=float(f1_score(y[test],pred,zero_division=0)),
      test_precision=float(precision_score(y[test],pred,zero_division=0)),
      test_recall=float(recall_score(y[test],pred,zero_division=0)))
    split=pd.DataFrame({'row':np.concatenate([train,val,test]),'split':np.repeat(['train','validation','test'],[len(train),len(val),len(test)])})
    return report,split
