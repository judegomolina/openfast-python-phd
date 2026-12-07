"""Métricas simplificadas para resultados de control."""
import numpy as np

def iae(time, error):
    t=np.asarray(time,dtype=float);e=np.asarray(error,dtype=float)
    if t.ndim!=1 or e.shape!=t.shape or len(t)<2 or np.any(np.diff(t)<=0):
        raise ValueError("time/error deben tener igual longitud (>=2) y tiempo creciente")
    return float(np.trapezoid(np.abs(e),t))

def rmse(error):
    e=np.asarray(error,dtype=float)
    if e.size==0: raise ValueError("Señal vacía")
    return float(np.sqrt(np.mean(e**2)))

def total_variation(signal):
    return float(np.abs(np.diff(np.asarray(signal,dtype=float))).sum())

def pareto_mask(objectives):
    """True para filas no dominadas, con todos los objetivos a minimizar."""
    values=np.asarray(objectives,dtype=float)
    if values.ndim!=2 or not np.all(np.isfinite(values)):
        raise ValueError("La matriz de objetivos debe ser 2D y finita")
    return np.array([not np.any(np.all(values<=row,axis=1)&np.any(values<row,axis=1)) for row in values])
