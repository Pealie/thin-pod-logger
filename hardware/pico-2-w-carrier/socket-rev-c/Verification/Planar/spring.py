from pathlib import Path
from os import getenv
import gzip,io
import trimesh as tr, numpy as np, shapely as sh
from shapely.geometry import box, Polygon, LineString
from shapely.ops import unary_union

def shape(rev):
 d=Path(__file__).resolve().parents[1]/"Elastic3D"
 with gzip.open(d/f"input_{rev}.stl.gz","rb") as f:
  m=tr.load(io.BytesIO(f.read()),file_type="stl")
 # The flat print face contains the complete outline including the C1 roof.
 if rev=="C":m.apply_scale([-1,1,1])
 if getenv("SIDE","right")=="left":m.apply_scale([-1,1,1])
 return unary_union([Polygon(f[:,:2]) for f in m.triangles if (f[:,2]==0).all()]).intersection(box(0,-30,25,30)).simplify(1e-5,preserve_topology=True)
