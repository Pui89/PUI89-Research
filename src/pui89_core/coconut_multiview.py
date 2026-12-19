"""Deterministic perspective multi-view coconut scene generator.

Synthetic geometry fixtures only: not photorealistic, calibrated hardware data,
a validated orchard simulator, or physical harvesting evidence.
"""
from __future__ import annotations
import hashlib, json, math, random
from pathlib import Path

WIDTH, HEIGHT = 160, 120
FX = FY = 145.0
CX, CY = WIDTH / 2.0, HEIGHT / 2.0
SPHERE_RADIUS_M = 0.14

def _dot(a,b): return sum(x*y for x,y in zip(a,b))
def _sub(a,b): return tuple(x-y for x,y in zip(a,b))
def _add(a,b): return tuple(x+y for x,y in zip(a,b))
def _scale(a,s): return tuple(x*s for x in a)
def _norm(a): return math.sqrt(_dot(a,a))
def _unit(a):
    n=_norm(a)
    if n < 1e-12: raise ValueError("degenerate camera basis")
    return _scale(a,1.0/n)

def camera_pose(azimuth_rad: float, elevation_rad: float, distance_m: float):
    position=(distance_m*math.cos(elevation_rad)*math.sin(azimuth_rad),
              -distance_m*math.cos(elevation_rad)*math.cos(azimuth_rad),
              distance_m*math.sin(elevation_rad))
    forward=_unit(_scale(position,-1.0))
    right=_unit((math.cos(azimuth_rad), math.sin(azimuth_rad), 0.0))
    up=_unit((right[1]*forward[2]-right[2]*forward[1],
              right[2]*forward[0]-right[0]*forward[2],
              right[0]*forward[1]-right[1]*forward[0]))
    return position,right,up,forward

def world_to_camera(point, pose):
    pos,right,up,forward=pose
    rel=_sub(point,pos)
    return (_dot(rel,right),_dot(rel,up),_dot(rel,forward))

def project(point_camera):
    x,y,z=point_camera
    if z <= 0: return None
    return (FX*x/z+CX, CY-FY*y/z)

def _ray_sphere(origin, direction, center, radius):
    oc=_sub(origin,center)
    b=2.0*_dot(direction,oc)
    c=_dot(oc,oc)-radius*radius
    disc=b*b-4.0*c
    if disc < 0: return None
    root=math.sqrt(disc)
    hits=[t for t in ((-b-root)/2.0,(-b+root)/2.0) if t>0]
    return min(hits) if hits else None

def _ppm(rgb):
    return f"P6\\n{WIDTH} {HEIGHT}\\n255\\n".encode()+bytes(rgb)
def _pgm(values, maximum):
    return f"P5\\n{WIDTH} {HEIGHT}\\n{maximum}\\n".encode()+bytes(values)

def render_view(objects, pose, view_id):
    rgb=bytearray([28,36,30]*(WIDTH*HEIGHT))
    depth=[float("inf")]*(WIDTH*HEIGHT)
    mask=bytearray(WIDTH*HEIGHT)
    origin=(0.0,0.0,0.0)
    cam_objects=[]
    for obj in objects:
        cc=world_to_camera(obj["center_world_m"],pose)
        cam_objects.append({**obj,"center_camera_m":cc,"projected_center_px":project(cc)})
    for v in range(HEIGHT):
        for u in range(WIDTH):
            ray=_unit(((u-CX)/FX,(CY-v)/FY,1.0))
            idx=v*WIDTH+u
            for obj in cam_objects:
                t=_ray_sphere(origin,ray,obj["center_camera_m"],obj["radius_m"])
                if t is not None and t<depth[idx]:
                    depth[idx]=t
                    mask[idx]=obj["instance_id"]
                    shade=max(0.35,min(1.0,0.72+0.28*ray[1]))
                    base=obj["rgb"]
                    rgb[3*idx:3*idx+3]=bytes(int(ch*shade) for ch in base)
    depth_mm=[0 if not math.isfinite(z) else max(1,min(65535,int(z*1000))) for z in depth]
    depth_bytes=bytearray()
    for z in depth_mm: depth_bytes.extend(((z>>8)&255,z&255))
    valid=[z for z in depth if math.isfinite(z)]
    meta={"view_id":view_id,"camera_intrinsics":{"fx":FX,"fy":FY,"cx":CX,"cy":CY,
          "width":WIDTH,"height":HEIGHT},"camera_pose_world":{"position_m":pose[0],
          "right":pose[1],"up":pose[2],"forward":pose[3]},
          "objects":cam_objects,"valid_depth_pixels":len(valid),
          "depth_semantics":"ray_distance_mm; zero_is_invalid",
          "limitations":["synthetic_sphere_geometry","not_photorealistic",
                         "not_calibrated_sensor_output"]}
    return {"rgb.ppm":_ppm(rgb),"depth.pgm":f"P5\\n{WIDTH} {HEIGHT}\\n65535\\n".encode()+bytes(depth_bytes),
            "instance_mask.pgm":_pgm(mask,255),
            "geometry.json":(json.dumps(meta,sort_keys=True,indent=2)+"\\n").encode()}

def generate_coconut_multiview(out_dir="artifacts/c02_multiview", seed=8901,
                               views=5, occluders=2):
    if not 2<=views<=12: raise ValueError("views must be between 2 and 12")
    if not 0<=occluders<=6: raise ValueError("occluders must be between 0 and 6")
    rng=random.Random(seed)
    target=(0.0,0.0,0.0)
    objects=[{"instance_id":1,"object_name":"target_coconut",
              "center_world_m":target,"radius_m":SPHERE_RADIUS_M,"rgb":(184,125,65)}]
    for i in range(occluders):
        # Nearby synthetic fruit/leaf-like spherical occluders. IDs are instance GT.
        objects.append({"instance_id":i+2,"object_name":"occluding_orchard_object",
          "center_world_m":(rng.uniform(-.24,.24),rng.uniform(-.16,.16),rng.uniform(-.10,.10)),
          "radius_m":rng.uniform(.07,.13),"rgb":(65,125,70)})
    root=Path(out_dir)/f"seed_{seed}"; root.mkdir(parents=True,exist_ok=True)
    samples=[]
    for i in range(views):
        azimuth=2*math.pi*i/views
        elevation=math.radians(12+rng.uniform(-3,3))
        pose=camera_pose(azimuth,elevation,1.25)
        files=render_view(objects,pose,f"view_{i:02d}")
        folder=root/f"view_{i:02d}"; folder.mkdir(exist_ok=True)
        entries={}
        for name,data in files.items():
            path=folder/name; path.write_bytes(data)
            entries[name]={"path":str(path),"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}
        target_cam=world_to_camera(target,pose)
        target_px=project(target_cam)
        samples.append({"view_id":f"view_{i:02d}","camera_pose":pose[0],
          "target_center_world_m":target,"target_center_camera_m":target_cam,
          "target_center_pixel":target_px,"target_visible_pixels":sum(
             1 for b in render_view(objects,pose,f"count_{i:02d}")["instance_mask.pgm"].split(b"\\n",3)[-1]
             if b==1),"files":entries})
    manifest={"schema_version":1,"topic_code":"C02","seed":seed,"view_count":views,
      "object_count":len(objects),"camera_intrinsics":{"fx":FX,"fy":FY,"cx":CX,"cy":CY},
      "ground_truth_source":"known_synthetic_3d_geometry_and_camera_projection",
      "human_annotation":False,"pseudo_labels":False,"ai_predictions_are_ground_truth":False,
      "training_authorized":False,"evidence_status":"SYNTHETIC_GEOMETRY_NOT_PHYSICALLY_VALIDATED",
      "samples":samples}
    raw=(json.dumps(manifest,sort_keys=True,indent=2)+"\\n").encode()
    path=root/"manifest.json"; path.write_bytes(raw)
    return {"output_dir":str(root),"manifest":str(path),"view_count":views,
      "manifest_sha256":hashlib.sha256(raw).hexdigest(),"training_authorized":False,
      "evidence_status":manifest["evidence_status"]}
