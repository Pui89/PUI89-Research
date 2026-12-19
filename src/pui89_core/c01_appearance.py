"""Procedural C01 coconut external-appearance image generator.

Four operational appearance groups are defined by declared synthetic appearance
parameters. These labels do not represent biological maturity or harvest readiness.
Standard-library only; generated images are schematic synthetic data.
"""
from __future__ import annotations
import colorsys, hashlib, json, math, random
from pathlib import Path

WIDTH=96
HEIGHT=96
GROUP_THRESHOLDS=(0.25,0.50,0.75)

def appearance_score(hue_deg:float,saturation:float,brightness:float,texture:float)->float:
    return (hue_deg/360.0)*0.45+saturation*0.30+brightness*0.15+texture*0.10

def appearance_group(score:float, margin:float=0.012)->str|None:
    if min(abs(score-t) for t in GROUP_THRESHOLDS)<margin:
        return None
    return "appearance_group_"+str(1+sum(score>=t for t in GROUP_THRESHOLDS))

def _ppm(data):
    return f"P6\\n{WIDTH} {HEIGHT}\\n255\\n".encode()+bytes(data)
def _pgm(data):
    return f"P5\\n{WIDTH} {HEIGHT}\\n255\\n".encode()+bytes(data)

def _scene(seed:int,index:int):
    r=random.Random((seed<<20)^index)
    hue=r.uniform(0,360)
    saturation=r.uniform(.25,1.0)
    brightness=r.uniform(.2,1.0)
    texture=r.random()
    score=appearance_score(hue,saturation,brightness,texture)
    group=appearance_group(score)
    lighting=r.uniform(.55,1.35)
    viewpoint_yaw=r.uniform(-65,65)
    viewpoint_elevation=r.uniform(-35,35)
    occlusion=r.uniform(0,.42)
    return {"visible_hue_deg":round(hue,4),"saturation":round(saturation,5),
      "brightness":round(brightness,5),"surface_texture_index":round(texture,5),
      "appearance_score":round(score,7),"appearance_group":group,
      "lighting_gain":round(lighting,5),"viewpoint_yaw_deg":round(viewpoint_yaw,4),
      "viewpoint_elevation_deg":round(viewpoint_elevation,4),
      "occlusion_fraction_target":round(occlusion,5)}

def render_coconut(scene:dict,seed:int,index:int):
    rng=random.Random((seed<<24)^(index*7919))
    rgb=bytearray(); mask=bytearray()
    hue=scene["visible_hue_deg"]/360.0
    base=colorsys.hsv_to_rgb(hue,scene["saturation"],scene["brightness"])
    yaw=math.radians(scene["viewpoint_yaw_deg"])
    elev=math.radians(scene["viewpoint_elevation_deg"])
    rx=29*max(.42,abs(math.cos(yaw)))
    ry=34*max(.55,abs(math.cos(elev)))
    cx=48+rng.uniform(-3,3); cy=49+rng.uniform(-3,3)
    occ=scene["occlusion_fraction_target"]
    occ_h=int(HEIGHT*math.sqrt(occ)) if occ>0 else 0
    occ_y=HEIGHT-occ_h
    # A deterministic ellipse surface with lighting, low-frequency shading,
    # and pixel texture. The mask denotes coconut pixels before occluder overlay.
    for y in range(HEIGHT):
      for x in range(WIDTH):
        dx=(x-cx)/rx; dy=(y-cy)/ry
        inside=dx*dx+dy*dy<=1.0
        if inside:
          normal_z=math.sqrt(max(0.0,1.0-dx*dx-dy*dy))
          light=max(.18,min(1.45,.72+.42*(-dx*.35-dy*.55+normal_z*.35)))
          grain=(rng.random()-.5)*scene["surface_texture_index"]*.30
          stripe=math.sin((x*.27+y*.13)+(seed%17))*.035*scene["surface_texture_index"]
          factor=max(.05,min(1.6,scene["lighting_gain"]*light+grain+stripe))
          pix=[int(max(0,min(255,c*factor*255))) for c in base]
          label=1
        else:
          shade=0.10+0.07*(y/HEIGHT)
          pix=[int(28+shade*55),int(38+shade*65),int(31+shade*40)]
          label=0
        # Occluder is a synthetic leaf/branch crossing the lower edge.
        if occ_h and y>=occ_y and x>int(10+8*math.sin(y*.12)):
          pix=[34,83,43]; label=2
        rgb.extend(pix); mask.append(label)
    return _ppm(rgb),_pgm(mask)

def generate_c01_dataset(count:int=256,seed:int=8901,out_dir:str|Path="artifacts/c01_appearance"):
    if not 1<=count<=100000: raise ValueError("count must be between 1 and 100000")
    root=Path(out_dir)/f"seed_{seed}"; root.mkdir(parents=True,exist_ok=True)
    samples=[]
    for i in range(count):
      scene=_scene(seed,i)
      rgb,mask=render_coconut(scene,seed,i)
      folder=root/f"sample_{i:06d}"; folder.mkdir(exist_ok=True)
      files={}
      for name,data in (("rgb.ppm",rgb),("instance_mask.pgm",mask)):
        path=folder/name; path.write_bytes(data)
        files[name]={"path":str(path),"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}
      # Sequence families are assigned before split; all views from one family
      # must remain in one split when a downstream grouped split is made.
      samples.append({"sample_id":f"C01-{seed}-{i:06d}","family_id":f"coconut-family-{i//4:06d}",
        "scene_parameters":scene,"ground_truth":{"target":"external_appearance_group",
        "value":scene["appearance_group"],"status":"KNOWN" if scene["appearance_group"] else "UNKNOWN",
        "source":"declared_synthetic_appearance_parameters_and_deterministic_four_group_rule",
        "human_annotation":False,"pseudo_label":False,"ai_prediction_used_as_ground_truth":False,
        "boundary_rule":"UNKNOWN within 0.012 of score thresholds 0.25, 0.50, 0.75",
        "explicit_boundary":"not biological maturity, cultivar, internal quality or harvest readiness"},
        "files":files})
    # Deterministic family-level split, no sample-level leakage.
    family_ids=sorted({x["family_id"] for x in samples})
    split_map={}
    for j,fam in enumerate(family_ids):
      frac=(j*2654435761 % 10000)/10000
      split_map[fam]="train" if frac<.70 else ("validation" if frac<.85 else "test")
    for row in samples: row["split"]=split_map[row["family_id"]]
    manifest={"schema_version":1,"topic_code":"C01","product":"Coconut Harvest AI",
      "seed":seed,"record_count":count,"image_width":WIDTH,"image_height":HEIGHT,
      "modalities":["RGB_PPM","INSTANCE_MASK_PGM"],"classes":[
      "appearance_group_1","appearance_group_2","appearance_group_3","appearance_group_4"],
      "ground_truth_source":"synthetic_parameters_deterministic_rule",
      "split_unit":"family_id","split_counts":{k:sum(v==k for v in split_map.values()) for k in ("train","validation","test")},
      "human_annotation":False,"pseudo_labels":False,"ai_predictions_are_ground_truth":False,
      "training_authorized":False,"evidence_status":"SYNTHETIC_SCHEMATIC_NOT_PHYSICALLY_VALIDATED",
      "limitations":["not_biological_maturity","not_harvest_readiness","not_photorealistic",
      "lighting_viewpoint_texture_and_occlusion_are_simplified"],"samples":samples}
    raw=(json.dumps(manifest,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\\n").encode()
    mp=root/"manifest.json"; mp.write_bytes(raw)
    return {"topic_code":"C01","record_count":count,"output_dir":str(root),
      "manifest":str(mp),"manifest_sha256":hashlib.sha256(raw).hexdigest(),
      "split_unit":"family_id","split_counts":manifest["split_counts"],
      "training_authorized":False,"evidence_status":manifest["evidence_status"]}
