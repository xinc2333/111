"""Distances from the optical centre to conservative oriented instance bounds."""
from scipy.spatial import cKDTree
from ..forge import geometry,spline
from .compute import Engine
import numpy as np

def survey(model):
    times=np.arange(15030.,16290.,.0625)
    points=spline(times)[:,:3]
    index=cKDTree(points)
    results={}
    for k,group in model.parts.items():
        verts=geometry(k)[0][:,:3]
        lo,hi=verts.min(axis=0),verts.max(axis=0)
        if k=='rotor':
            radius=np.linalg.norm(verts[:,:2],axis=1).max()
            lo[:2]=-radius
            hi[:2]=radius
        bounds=np.linalg.norm(np.maximum(abs(lo),abs(hi))*group[:,4:7],axis=1)
        if k in ('convoy','shuttle'):
            # Bound both directions of travel independently of the bridge angle.
            throw=10. if k=='convoy' else 9.
            assert np.min(index.query(group[:,:3])[0]-bounds)>throw+.65
            results[k]=None
            continue
        ids=np.flatnonzero(index.query(group[:,:3])[0]<=bounds+.65)
        best=None
        for j in ids:
            transform=group[j]
            at=np.array(index.query_ball_point(transform[:3],bounds[j]+.65),dtype=int)
            if not len(at):continue
            a,b=transform[[3,7]]
            x,y,z=(points[at]-transform[:3]).T
            u=x*np.cos(a)+y*np.sin(a)
            v=-x*np.sin(a)+y*np.cos(a)
            loc=np.array([u*np.cos(b)+z*np.sin(b),v,-u*np.sin(b)+z*np.cos(b)]).T
            sz=transform[4:7]
            edge=loc-np.clip(loc,lo*sz,hi*sz)
            d=np.linalg.norm(edge,axis=1)
            item=(float(d.min()),float(times[at[d.argmin()]]),int(j))
            if best is None or item<best:best=item
        results[k]=best
    return results

if __name__=='__main__':
    import json
    print(json.dumps(survey(Engine().build()),indent=1))
