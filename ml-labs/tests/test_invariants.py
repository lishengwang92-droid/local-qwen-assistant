import unittest
import numpy as np
from ml_workbench import classification,group_shift,pv_load
class Checks(unittest.TestCase):
    def test_classification_partition(self):
        score,ix=classification.run()
        self.assertEqual(len(ix),1200)
        self.assertEqual(ix.row.nunique(),1200)
        self.assertEqual(set(ix.split),{'train','validation','test'})
        self.assertGreater(score['model_average_precision'],score['prior_average_precision'])
    def test_no_station_leakage(self):
        result,pr=group_shift.run()
        self.assertEqual(len(result),4)
        self.assertTrue(pr.loc[pr.design.eq('station_holdout'),'shared_stations'].eq(0).all())
        self.assertTrue(pr.loc[pr.design.eq('row_random'),'shared_stations'].gt(0).all())
        self.assertTrue(pr.groupby(['design','model']).row.nunique().eq(len(group_shift.data())).all())
    def test_monthly_bill_and_physical_caps(self):
        r,dat=pv_load.run()
        self.assertTrue(r.monthly_balance_error_kwh.lt(1e-8).all())
        self.assertEqual(len(dat),8784)
        self.assertTrue((dat.pv>=0).all())
        self.assertTrue((np.minimum(dat.pv,dat.load)<=dat.load).all())
    def test_zero_profile_fails(self):
        import pandas as pd
        with self.assertRaises(ValueError):pv_load.reconcile([0,0],pd.Series({'a':1}),['a','a'])
if __name__=='__main__':unittest.main()
