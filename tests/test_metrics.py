import numpy as np
from openfast_course.metrics import iae, rmse, total_variation, pareto_mask
from openfast_course.identification import fit_arx_one_step

def test_iae():
    assert iae([0,1,2],[1,1,1])==2.0

def test_rmse():
    assert np.isclose(rmse([3,4]),np.sqrt(12.5))

def test_tv():
    assert total_variation([1,3,0])==5

def test_pareto():
    assert pareto_mask([[1,1],[2,2],[0,3]]).tolist()==[True,False,True]

def test_arx():
    rng=np.random.default_rng(12);u=rng.normal(size=1000);y=np.zeros(1000)
    for k in range(1,len(y)):y[k]=0.7*y[k-1]+0.2*u[k-1]
    assert np.allclose(fit_arx_one_step(y,u),[0.7,0.2],atol=1e-6)
