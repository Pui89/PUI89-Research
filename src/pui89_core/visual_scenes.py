"""Dependency-free 2D synthetic visual scenes with aligned RGB, depth and semantic masks.

These are schematic orthographic/top-down research fixtures, not photorealistic
renderings, calibrated camera simulation, or a physical simulator.
"""
from __future__ import annotations
import hashlib, json, random
from pathlib import Path
from typing import Any
from .topic_generators import TOPIC_PRODUCTS, generate_topic_records

WIDTH, HEIGHT = 96, 72
PALETTE = {
 0:(24,30,38), 1:(214,154,66), 2:(68,160,110), 3:(110,145,190),
 4:(210,90,80), 5:(180,180,190), 6:(90,190,205), 7:(190,130,190),
 8:(220,205,120), 9:(100,120,90), 10:(235,235,235)
}
CLASS_NAMES = {0:"background",1:"primary_object",2:"terrain_or_ground",3:"robot_or_vehicle",
 4:"person_or_hazard",5:"obstacle",6:"water_or_low_friction",7:"sensor_or_evidence",
 8:"route_or_target",9:"vegetation_or_texture",10:"sensitive_region"}
def _rect(x,y,w,h,depth,cls,name):
 x=max(0,min(WIDTH-1,int(x))); y=max(0,min(HEIGHT-1,int(y)))
 w=max(1,min(WIDTH-x,int(w))); h=max(1,min(HEIGHT-y,int(h)))
 return {"shape":"rect","bbox_xyxy":[x,y,x+w,y+h],"depth_m":round(float(depth),3),
         "class_id":cls,"class_name":CLASS_NAMES[cls],"object_name":name}
def _circle(cx,cy,rad,depth,cls,name):
 cx=max(0,min(WIDTH-1,int(cx))); cy=max(0,min(HEIGHT-1,int(cy))); rad=max(2,int(rad))
 x=max(0,cx-rad); y=max(0,cy-rad); x1=min(WIDTH,cx+rad+1); y1=min(HEIGHT,cy+rad+1)
 return {"shape":"ellipse","bbox_xyxy":[x,y,x1,y1],"depth_m":round(float(depth),3),
         "class_id":cls,"class_name":CLASS_NAMES[cls],"object_name":name}
def _objects(code, inputs, ground_truth, seed):
 r=random.Random(seed); a=[]
 simulator_state = ground_truth.get("simulator_state", {}) if isinstance(ground_truth, dict) else {}
 if code=="C01":
  a=[_circle(48,35,18,2.2,1,"coconut_external_surface")]
  a += [_rect(44,12,8,7,2.5,9,"stem"),_rect(42,55,12,4,2.4,9,"husk_texture_region")]
 elif code=="C02":
  target_range = simulator_state.get("range_m", 1.0)
  a=[_circle(48,35,13, max(1,target_range),1,"3d_coconut_target"),
     _rect(45,31,6,8,target_range,8,"projected_target_center")]
 elif code=="S01":
  a=[_rect(0,0,96,72,4,2,"terrain_surface")]
  for i in range(8):
   a.append(_circle(r.randint(5,90),r.randint(5,66),r.randint(3,8),r.uniform(1,5),5,"terrain_rock_or_step"))
  a.append(_rect(43,28,12,22,1.2,3,"sentinel_footprint"))
 elif code=="S02":
  a=[_rect(0,0,96,72,4,2,"ground_plane"),_rect(36,25,24,22,1.0,3,"robot_body")]
  for x,y in ((30,20),(64,20),(30,52),(64,52)): a.append(_circle(x,y,6,1.3,3,"robot_foot_contact"))
 elif code=="H01":
  a=[_rect(0,0,96,72,3,2,"room_plane"),_circle(48,35,12,2,4,"anonymous_person"),
     _rect(41,24,14,13,1.9,10,"synthetic_sensitive_action_region")]
 elif code=="H02":
  a=[_rect(0,0,96,72,5,2,"home_floor"),
     _rect(8,10,22,12,1.4,5,"water_leak_region" if inputs["observed_hazard_flags"]["water"] else "water_sensor_reference"),
     _circle(72,18,8,1.8,4,"smoke_or_air_hazard_region" if inputs["observed_hazard_flags"]["smoke"] else "air_sensor_reference"),
     _rect(58,45,18,12,1.2,7,"electrical_sensor_evidence"),
     _rect(36,8,10,8,1.5,7,"temperature_sensor_evidence"),
     _rect(14,48,12,8,1.6,7,"humidity_sensor_evidence")]
  sensor_positions={"water":(7,28),"smoke":(18,28),"temperature":(29,28),"electrical":(40,28),"humidity":(51,28)}
  for name,(sx,sy) in sensor_positions.items():
   if inputs["sensor_fault"][name]:
    a.append(_rect(sx,sy,5,5,1.0,4,f"{name}_sensor_fault_indicator"))
 elif code=="N01":
  event=simulator_state.get("event_type", "unknown")
  a=[_rect(0,0,96,72,4,2,"travel_surface"),
     _rect(30,24,36,26,1.2,1,f"smart_suitcase_body_{event}"),
     _circle(33,51,4,1.3,3,"suitcase_wheel_left"),
     _circle(63,51,4,1.3,3,"suitcase_wheel_right"),
     _rect(44,12,8,12,1.1,7,"inertial_sensor_module"),
     _rect(27,21,5,8,1.4,5,"contact_sensor_left"),
     _rect(64,21,5,8,1.4,5,"contact_sensor_right")]
  if simulator_state.get("contact_event", False):
   a.append(_rect(42,24,12,5,1.0,4,"simulated_contact_impact_marker"))
 elif code=="N02":
  temp=inputs["temperature_telemetry_c"]
  temp_y=30 if temp is None else max(12,min(55,int(60-(temp-20)*.8)))
  fan_width=max(2,min(40,int(inputs["fan_rpm"]/105)))
  degradation=simulator_state.get("degradation_state", "unknown")
  a=[_rect(0,0,96,72,4,2,"thermal_module_background"),
     _rect(18,18,60,36,1.5,1,"mobile_edge_ai_compute_module"),
     _rect(23,23,50,8,1.2,5,"passive_heat_sink"),
     _rect(23,37,fan_width,8,1.1,3,"variable_speed_cooling_fan"),
     _rect(8,10,10,10,1.0,7,"temperature_sensor_telemetry"),
     _rect(78,10,10,10,1.0,7,"fan_rpm_and_power_telemetry"),
     _rect(8,temp_y,80,4,1.0,4 if degradation!="healthy" else 6,"temperature_state_indicator")]
  if inputs["temperature_sensor_fault"] or inputs["temperature_sensor_stale"]:
   a.append(_rect(40,55,16,8,1.0,4,"temperature_sensor_fault_or_stale_indicator"))
 elif code=="V01":
  a=[_rect(0,0,96,72,15,2,"road_surface"),_rect(42,48,14,17,1.2,3,"ego_vehicle"),
     _rect(40,8,16,12,12,4,"tracked_road_hazard"),_rect(0,33,96,7,13,6,"water_or_low_friction_band")]
 elif code=="V02":
  a=[_rect(0,0,96,72,15,2,"road_surface"),_rect(40,48,16,16,1,3,"ego_vehicle"),
     _circle(18,18,7,10,7,"camera_evidence"),_circle(48,12,7,12,7,"radar_evidence"),
     _circle(78,18,7,11,7,"imu_evidence"),_rect(39,29,18,8,8,4,"road_hazard_candidate")]
 elif code=="M01":
  a=[_rect(0,0,96,72,8,2,"road_plane"),_rect(0,37,96,35,1.5,6,"flood_water_surface"),
     _rect(40,47,16,18,1,3,"scooter"),_rect(5,34,86,3,1.4,8,"waterline_reference")]
 elif code=="M02":
  a=[_rect(0,0,96,72,8,2,"road_surface"),_rect(40,42,16,22,1,3,"scooter_body"),
     _circle(39,58,7,1.2,1,"rear_wheel"),_circle(57,58,7,1.2,1,"front_wheel"),
     _rect(4,28,88,4,4,6,"low_friction_surface")]
 return a
def _inside(obj,x,y):
 x0,y0,x1,y1=obj["bbox_xyxy"]
 if not (x0<=x<x1 and y0<=y<y1): return False
 if obj["shape"]=="ellipse":
  cx=(x0+x1-1)/2; cy=(y0+y1-1)/2
  rx=max(1,(x1-x0)/2); ry=max(1,(y1-y0)/2)
  return ((x-cx)/rx)**2+((y-cy)/ry)**2<=1
 return True
def render_scene(topic_code: str, record: dict[str,Any]) -> dict[str,bytes]:
 code=topic_code.upper(); objects=_objects(code,record["inputs"],record["ground_truth"],record["seed"]+record["sample_index"])
 rgb=bytearray(); depth=bytearray(); mask=bytearray()
 for y in range(HEIGHT):
  for x in range(WIDTH):
   base=(30+int(12*y/HEIGHT),38+int(10*y/HEIGHT),44+int(8*y/HEIGHT))
   z=20.0; cls=0
   for obj in objects:
    if _inside(obj,x,y):
     z=obj["depth_m"]; cls=obj["class_id"]; base=PALETTE[cls]
   rgb.extend(base); mm=max(0,min(65535,int(z*1000))); depth.extend(((mm>>8)&255,mm&255)); mask.append(cls)
 header_rgb=f"P6\n{WIDTH} {HEIGHT}\n255\n".encode()
 header_depth=f"P5\n{WIDTH} {HEIGHT}\n65535\n".encode()
 header_mask=f"P5\n{WIDTH} {HEIGHT}\n255\n".encode()
 geometry={"schema_version":1,"topic_code":code,"sample_index":record["sample_index"],
  "coordinate_frame":"synthetic_orthographic_image_plane","width":WIDTH,"height":HEIGHT,
  "objects":objects,"ground_truth":record["ground_truth"],
  "limitations":["schematic_2d_not_photorealistic","depth_is_declared_object_layer_depth_not_calibrated_sensor_measurement"]}
 return {"rgb.ppm":header_rgb+bytes(rgb),"depth.pgm":header_depth+bytes(depth),
         "semantic_mask.pgm":header_mask+bytes(mask),
         "geometry.json":(json.dumps(geometry,sort_keys=True,indent=2)+"\n").encode()}
def generate_visual_dataset(topic_code: str,count: int=20,seed: int=89,out_dir: str|Path="artifacts/visual_synthetic") -> dict[str,Any]:
 code=topic_code.upper()
 if code not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic: {topic_code}")
 if not 1<=count<=10000: raise ValueError("count must be between 1 and 10000")
 root=Path(out_dir)/code/f"seed_{seed}"; root.mkdir(parents=True,exist_ok=True)
 records=generate_topic_records(code,count,seed); entries=[]
 for rec in records:
  folder=root/f"sample_{rec['sample_index']:06d}"; folder.mkdir(parents=True,exist_ok=True); files={}
  for name,data in render_scene(code,rec).items():
   path=folder/name; path.write_bytes(data); files[name]={"path":str(path),"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}
  entries.append({"record_id":rec["record_id"],"sample_index":rec["sample_index"],"sequence_id":rec["sequence_id"],
                  "timestamp_s":rec["timestamp_s"],"data_class":"SYNTHETIC","inputs":rec["inputs"],
                  "ground_truth":rec["ground_truth"],"files":files})
 manifest={"manifest_version":1,"topic_code":code,"product":TOPIC_PRODUCTS[code],"seed":seed,
  "record_count":count,"width":WIDTH,"height":HEIGHT,"modalities":["RGB_PPM","DEPTH_PGM_16BIT","SEMANTIC_MASK_PGM_8BIT","GEOMETRY_JSON"],
  "generator":"pui89_core.visual_scenes","human_annotation":False,"pseudo_labels":False,
  "ai_predictions_are_ground_truth":False,"training_authorized":False,
  "evidence_status":"SYNTHETIC_SCHEMATIC_DATA_NOT_PHYSICALLY_VALIDATED","samples":entries}
 raw=(json.dumps(manifest,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\n").encode()
 manifest_path=root/"manifest.json"; manifest_path.write_bytes(raw)
 return {"topic_code":code,"record_count":count,"output_dir":str(root),"manifest":str(manifest_path),
         "manifest_sha256":hashlib.sha256(raw).hexdigest(),"modalities":manifest["modalities"],
         "training_authorized":False,"evidence_status":manifest["evidence_status"]}
