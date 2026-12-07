"""Demostraciones mínimas de identificación ARX."""
import numpy as np

def fit_arx_one_step(y,u):
    """Ajusta y[k]=a*y[k-1]+b*u[k-1], sin sesgo."""
    y=np.asarray(y,dtype=float);u=np.asarray(u,dtype=float)
    if len(y)!=len(u) or len(y)<3: raise ValueError("Señales compatibles >= 3")
    X=np.column_stack((y[:-1],u[:-1]))
    return np.linalg.lstsq(X,y[1:],rcond=None)[0]

def rollout_arx(y0,u,a,b):
    u=np.asarray(u,dtype=float);y=np.empty(len(u)+1);y[0]=y0
    for k in range(len(u)): y[k+1]=a*y[k]+b*u[k]
    return y
