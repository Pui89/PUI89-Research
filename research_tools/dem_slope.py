"""Dependency-free ESRI ASCII Grid DEM slope screening (Horn 3x3).

The caller must independently confirm a projected CRS with metre units.
"""
from pathlib import Path
import math

class GridError(ValueError):
    pass

def read_ascii_grid(path):
    lines=Path(path).read_text(encoding="utf-8").splitlines()
    header={}; i=0
    keys={"ncols","nrows","cellsize","xllcorner","yllcorner","xllcenter","yllcenter","nodata_value"}
    while i<len(lines) and not {"ncols","nrows","cellsize"} <= header.keys():
        p=lines[i].split(); i+=1
        if len(p)>=2 and p[0].lower() in keys:
            header[p[0].lower()]=float(p[1])
    if not {"ncols","nrows","cellsize"} <= header.keys():
        raise GridError("Missing ncols, nrows or cellsize.")
    if not ({"xllcorner","xllcenter"} & header.keys()) or not ({"yllcorner","yllcenter"} & header.keys()):
        raise GridError("Missing lower-left grid origin.")
    nc,nr,cell=int(header["ncols"]),int(header["nrows"]),header["cellsize"]
    if nc<3 or nr<3 or cell<=0: raise GridError("Grid must be at least 3x3 with positive cellsize.")
    x=header.get("xllcorner",header.get("xllcenter")-cell/2)
    y=header.get("yllcorner",header.get("yllcenter")-cell/2)
    nd=header.get("nodata_value",-9999.0)
    vals=[float(v) for line in lines[i:] if line.strip() for v in line.split()]
    if len(vals)!=nc*nr: raise GridError(f"Expected {nc*nr} elevation values; got {len(vals)}.")
    return nc,nr,x,y,cell,nd,[vals[r*nc:(r+1)*nc] for r in range(nr)]

def horn_slope_degrees(z, cellsize_m, nodata=-9999.0):
    if cellsize_m<=0: raise GridError("cellsize_m must be positive.")
    nr=len(z); nc=len(z[0]) if nr else 0
    if nr<3 or nc<3 or any(len(row)!=nc for row in z): raise GridError("Elevation grid must be rectangular and >=3x3.")
    out=[[None]*nc for _ in range(nr)]
    for r in range(1,nr-1):
        for c in range(1,nc-1):
            a,b,cc=z[r-1][c-1:c+2]; d,e,f=z[r][c-1:c+2]; g,h,i=z[r+1][c-1:c+2]
            vals=(a,b,cc,d,e,f,g,h,i)
            if any(v is None or (nodata is not None and v==nodata) for v in vals): continue
            dzdx=((cc+2*f+i)-(a+2*d+g))/(8*cellsize_m)
            dzdy=((g+2*h+i)-(a+2*b+cc))/(8*cellsize_m)
            out[r][c]=math.degrees(math.atan(math.hypot(dzdx,dzdy)))
    return out

def slope_class(deg):
    if deg is None: return "UNKNOWN"
    if deg<5: return "LOW"
    if deg<15: return "MODERATE"
    if deg<30: return "STEEP"
    return "VERY_STEEP"

def analyze_dem(path, *, projected_metric_crs_confirmed=False):
    if not projected_metric_crs_confirmed:
        raise GridError("Confirm projected CRS with metre units before calculating slope.")
    nc,nr,x,y,cell,nd,z=read_ascii_grid(path)
    slopes=horn_slope_degrees(z,cell,nd)
    valid=[v for row in slopes for v in row if v is not None]
    return {"grid":{"ncols":nc,"nrows":nr,"xllcorner":x,"yllcorner":y,"cellsize_m":cell},
            "method":"Horn 3x3","slope_degrees":slopes,
            "slope_classes":[[slope_class(v) for v in row] for row in slopes],
            "valid_cells":len(valid),"mean_slope_degrees":sum(valid)/len(valid) if valid else None,
            "min_slope_degrees":min(valid) if valid else None,"max_slope_degrees":max(valid) if valid else None,
            "limitations":["Border/NoData neighborhoods are UNKNOWN.","Slope bands are descriptive screening only, not passability or safety decisions.",
            "No road routing, hydrology, surface/soil, obstacles, vehicle limits or field validation."]}
