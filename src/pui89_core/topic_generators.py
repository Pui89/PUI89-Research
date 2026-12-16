"""Topic-specific deterministic synthetic scenarios and automatic GT for PUI89."""
from __future__ import annotations
import hashlib, json, random
from typing import Any
GENERATOR_VERSION="0.1.0"
POLICY="pui89-no-human-label-no-pseudo-label-v1"
TOPIC_PRODUCTS={"C01":"Coconut Harvest AI","C02":"Coconut Harvest AI","S01":"PUI89 Sentinel","S02":"PUI89 Sentinel","H01":"AI HOME","H02":"AI HOME","N01":"AI NOMAD","N02":"AI NOMAD","V01":"PUI89 AI Global SUV","V02":"PUI89 AI Global SUV","M01":"AI Step-Through Scooter","M02":"AI Step-Through Scooter"}
def _r(v,n=5): return round(float(v),n)
def _scenario(c,r):
 if c=="C01":
  h=r.uniform(0,360); s=r.uniform(.25,1); b=r.uniform(.2,1); t=r.random(); q=h/360*.45+s*.30+b*.15+t*.10; known=min(abs(q-z) for z in (.25,.5,.75))>=.012
  return {"visible_hue_deg":_r(h,3),"saturation":_r(s),"brightness":_r(b),"surface_texture_index":_r(t),"appearance_score":_r(q),"observable":True},{"target":"external_appearance_group","value":"appearance_group_"+str(1+sum(q>=z for z in (.25,.5,.75))) if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_material_parameters","rule":"four_bin_observable_appearance_score_v1; not biological maturity"}
 if c=="C02":
  xyz=[_r(r.uniform(-2,2)),_r(r.uniform(.5,4)),_r(r.uniform(1,12))]; views=r.randint(0,4); err=_r(r.uniform(0,5),3); visible=views>=2; d=_r(sum(v*v for v in xyz)**.5)
  return {"target_center_camera_m":xyz,"range_m":d,"visible_views":views,"reprojection_error_px":err,"camera_calibration_known":True,"target_geometry_known":True},{"target":"3d_harvest_target_localization","value":{"localization_valid":err<=2,"range_m":d,"center_camera_m":xyz} if visible else None,"status":"KNOWN" if visible else "UNKNOWN","source":"known_3d_geometry_and_camera_projection","rule":"visible_in_at_least_two_views; reprojection_threshold_2px"}
 if c=="S01":
  s=r.uniform(0,45); rough=r.random(); step=r.uniform(0,.35); clear=r.uniform(0,.45); mu=r.uniform(.1,1); known=r.random()>.04; safe=s<=25 and rough<=.55 and step<=.18 and clear>=.18 and mu>=.35
  return {"slope_deg":_r(s,3),"roughness_index":_r(rough),"step_height_m":_r(step,3),"footprint_clearance_m":_r(clear,3),"friction_coefficient":_r(mu),"robot_config_id":"sentinel_quadruped_baseline_v1","geometry_known":known},{"target":"robot_specific_traversability","value":("traversable" if safe else "non_traversable") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"terrain_mesh_geometry_and_declared_robot_limits","rule":"slope<=25deg;roughness<=0.55;step<=0.18m;clearance>=0.18m;friction>=0.35"}
 if c=="S02":
  roll=r.uniform(-35,35); pitch=r.uniform(-30,30); rate=r.uniform(-120,120); margin=r.uniform(-.12,.18); contacts=r.randint(0,4); known=contacts>=2; unstable=abs(roll)>22 or abs(pitch)>20 or abs(rate)>75 or margin<0
  return {"body_roll_deg":_r(roll,3),"body_pitch_deg":_r(pitch,3),"roll_rate_deg_s":_r(rate,3),"support_margin_m":_r(margin,4),"foot_contacts":contacts,"joint_state_source":"simulator_state"},{"target":"balance_state","value":("balance_loss_risk" if unstable else "stable") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"simulator_body_pose_joint_and_contact_state","rule":"thresholded_roll_pitch_rate_and_support_margin_v1"}
 if c=="H01":
  sensitive=bool(r.getrandbits(1)); present=bool(r.getrandbits(1))
  return {"person_present":present,"sensitive_action_visible":sensitive,"identity_features_required":False,"camera_in_private_zone":False},{"target":"privacy_preserving_processing_action","value":"mask_or_pause" if sensitive else "process_minimally","status":"KNOWN","source":"synthetic_scene_privacy_state","rule":"mask_sensitive_region_or_pause_capture_v1"}
 if c=="H02":
  rx=r.uniform(0,10); ry=r.uniform(0,10); heading=r.uniform(-3.14159,3.14159); clearance=r.uniform(0,1.5); obstacle=r.uniform(.1,3); person=r.uniform(.1,3); sensor_age=r.uniform(0,1200); conflict=bool(r.getrandbits(1)); collision=obstacle<.25 or person<.25; known=r.random()>.03; hold=clearance<.6 or obstacle<.6 or person<.8 or sensor_age>500 or conflict or collision
  return {"robot_xy_m":[_r(rx,3),_r(ry,3)],"robot_heading_rad":_r(heading,4),"route_clearance_m":_r(clearance,3),"nearest_obstacle_distance_m":_r(obstacle,3),"nearest_person_distance_m":_r(person,3),"sensor_age_ms":_r(sensor_age,2),"track_conflict":conflict,"simulated_collision":collision,"robot_footprint_radius_m":0.25},{"target":"human_aware_navigation_safe_hold","value":("SAFE_HOLD" if hold else "NAVIGATION_PERMITTED_BY_SYNTHETIC_RULE") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_agent_positions_robot_footprint_route_geometry_and_sensor_state","rule":"hold_if_route_clearance<0.6m_or_obstacle<0.6m_or_person<0.8m_or_sensor_age>500ms_or_track_conflict_or_collision; not a real safety authorization"}
 if c=="N01":
  wheel=r.uniform(0,2.5); body=r.uniform(0,2); radius=r.uniform(.07,.15); slip=abs(wheel*radius-body)/max(abs(wheel*radius),.1); load=r.uniform(5,35); mu=r.uniform(.1,.9)
  return {"wheel_angular_speed_rad_s":_r(wheel),"wheel_radius_m":_r(radius,4),"body_speed_mps":_r(body),"estimated_slip_ratio":_r(slip),"payload_kg":_r(load,2),"surface_friction":_r(mu)},{"target":"wheel_terrain_interaction_state","value":"high_slip" if slip>.35 or mu<.2 else "normal_traction","status":"KNOWN","source":"simulated_wheel_kinematics_and_surface_parameters","rule":"slip_ratio>0.35_or_friction<0.2"}
 if c=="N02":
  slope=r.uniform(0,40); sink=r.uniform(0,.16); clear=r.uniform(.02,.3); load=r.uniform(.2,1.3); mu=r.uniform(.1,.9); known=r.random()>.04; fail=slope>25 or sink>.08 or clear<.08 or load>1 or mu<.2
  return {"slope_deg":_r(slope,3),"wheel_sinkage_m":_r(sink,4),"underbody_clearance_m":_r(clear,3),"payload_limit_ratio":_r(load),"surface_friction":_r(mu),"terrain_geometry_known":known},{"target":"mobility_failure_risk","value":("high_risk" if fail else "lower_risk") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"terrain_geometry_load_and_contact_physics","rule":"slope>25deg_or_sinkage>0.08m_or_clearance<0.08m_or_load_ratio>1_or_mu<0.2"}
 if c=="V01":
  dist=r.uniform(5,120); speed=r.uniform(0,35); ttc=dist/max(speed,.1); water=r.uniform(0,900); mu=r.uniform(.1,.9); known=r.random()>.03; hazard=ttc<3 or water>300 or mu<.25
  return {"hazard_distance_m":_r(dist,3),"ego_speed_mps":_r(speed,3),"time_to_collision_s":_r(ttc,4),"water_depth_mm":_r(water,2),"road_friction":_r(mu),"track_sequence_known":known},{"target":"temporal_road_hazard_state","value":("hazard" if hazard else "no_declared_hazard") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_trajectory_road_and_water_geometry","rule":"ttc<3s_or_water_depth>300mm_or_friction<0.25"}
 if c=="V02":
  names=("camera","radar","wheel_speed","imu"); quality={n:r.random() for n in names}; est={n:r.random() for n in names}; usable=[est[n] for n in names if quality[n]>=.5]; spread=max(usable)-min(usable) if len(usable)>=2 else None; enough=len(usable)>=3 and spread is not None and spread<=.2
  return {"modality_quality":{k:_r(v) for k,v in quality.items()},"normalized_hazard_estimates":{k:_r(v) for k,v in est.items()},"usable_modality_count":len(usable),"estimate_spread":_r(spread) if spread is not None else None},{"target":"evidence_sufficiency","value":"sufficient_evidence" if enough else "abstain_insufficient_or_conflicting_evidence","status":"KNOWN","source":"synthetic_sensor_quality_and_known_latent_hazard_state","rule":"at_least_3_usable_modalities_and_spread<=0.2"}
 if c=="M01":
  water=r.uniform(0,450); current=r.uniform(0,2); vis=r.random(); edge=r.uniform(.05,.8); known=r.random()>.03; hazard=water>100 or current>.7 or vis<.25
  return {"water_depth_mm":_r(water,2),"water_current_mps":_r(current,3),"surface_visibility":_r(vis),"road_edge_clearance_m":_r(edge,3),"water_surface_reference_known":known},{"target":"flood_hazard_assessment","value":("hazard" if hazard else "no_declared_hazard") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_water_surface_and_road_geometry","rule":"depth>100mm_or_current>0.7mps_or_visibility<0.25; never_authorizes_riding"}
 if c=="M02":
  speed=r.uniform(0,15); throttle=r.random(); brake=r.random(); steer=r.uniform(-.5,.5); mu=r.uniform(.1,.9); dt=.2; accel=2*throttle-4*brake-.015*speed*speed; nxt=max(0,speed+accel*dt); yaw=speed*steer*max(mu,.05)/2; known=r.random()>.04; risk=mu<.2 or abs(yaw)>1 or nxt>speed+1
  state={"next_speed_mps":_r(nxt,4),"yaw_rate_rad_s":_r(yaw,4),"risk_state":"elevated" if risk else "lower"}
  return {"speed_mps":_r(speed,3),"throttle_fraction":_r(throttle),"brake_fraction":_r(brake),"steering_fraction":_r(steer),"surface_friction":_r(mu),"prediction_horizon_s":dt,"model_equation":"a=2*throttle-4*brake-0.015*v^2; yaw_rate=v*steer*mu/2"},{"target":"action_conditioned_future_state_and_risk","value":state if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"declared_simplified_dynamics_equations_and_initial_state","rule":"physics_like_one_step_prediction_v1; simulator target only; no actuator command"}
 raise ValueError(f"unsupported topic: {c}")

def generate_topic_records(topic_code: str,count: int=100,seed: int=89) -> list[dict[str,Any]]:
 c=topic_code.upper()
 if c not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic code: {topic_code}")
 if not 1<=count<=100000: raise ValueError("count must be between 1 and 100000")
 rng=random.Random(seed); rows=[]
 for i in range(count):
  inputs,gt=_scenario(c,rng)
  rows.append({"schema_version":1,"record_id":f"{c}-topic-v1-{seed}-{i:06d}","topic_code":c,"product":TOPIC_PRODUCTS[c],"sequence_id":f"{c}-seq-{seed}-{i//10:05d}","sample_index":i,"timestamp_s":_r(i*.1,3),"seed":seed,"data_class":"SYNTHETIC","generator_version":GENERATOR_VERSION,"inputs":inputs,"ground_truth":{**gt,"human_annotation":False,"pseudo_label":False,"ai_prediction_used_as_ground_truth":False}})
 return rows

def canonical_jsonl(rows):
 return "".join(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)+"\n" for x in rows).encode("utf-8")
def build_manifest(rows):
 if not rows: raise ValueError("cannot create manifest for empty dataset")
 return {"manifest_version":1,"dataset_id":f"PUI89-{rows[0]['topic_code']}-SYNTH-{rows[0]['seed']}","topic_code":rows[0]["topic_code"],"record_count":len(rows),"generator_version":GENERATOR_VERSION,"policy":POLICY,"data_class":"SYNTHETIC","human_annotation":False,"pseudo_labels":False,"ai_predictions_are_ground_truth":False,"sha256_jsonl":hashlib.sha256(canonical_jsonl(rows)).hexdigest(),"training_authorized":False,"evidence_status":"SYNTHETIC_GENERATED_NOT_PHYSICALLY_VALIDATED"}
def validate_topic_records(rows):
 errors=[]; seen=set(); codes=set()
 if not rows: errors.append("dataset_empty")
 for i,row in enumerate(rows):
  p=f"row_{i}"
  if not isinstance(row,dict): errors.append(f"{p}:not_object"); continue
  required={"record_id","topic_code","product","sequence_id","sample_index","timestamp_s","seed","data_class","generator_version","inputs","ground_truth"}; missing=required-row.keys()
  if missing: errors.append(f"{p}:missing_fields:{','.join(sorted(missing))}"); continue
  c=row["topic_code"]; codes.add(c)
  if c not in TOPIC_PRODUCTS or row["product"]!=TOPIC_PRODUCTS.get(c): errors.append(f"{p}:topic_product_mismatch")
  if row["record_id"] in seen: errors.append(f"{p}:duplicate_record_id")
  seen.add(row["record_id"])
  if row["data_class"]!="SYNTHETIC": errors.append(f"{p}:data_class_must_be_SYNTHETIC")
  gt=row["ground_truth"]
  if not isinstance(gt,dict): errors.append(f"{p}:ground_truth_not_object"); continue
  if gt.get("human_annotation") is not False or gt.get("pseudo_label") is not False: errors.append(f"{p}:label_policy_violation")
  if gt.get("ai_prediction_used_as_ground_truth") is not False: errors.append(f"{p}:ai_prediction_gt_forbidden")
  if gt.get("status") not in {"KNOWN","UNKNOWN"}: errors.append(f"{p}:invalid_status")
  if gt.get("status")=="UNKNOWN" and gt.get("value") is not None: errors.append(f"{p}:unknown_value_must_be_null")
  if gt.get("status")=="KNOWN" and not gt.get("source"): errors.append(f"{p}:known_gt_requires_source")
  if any(k in gt for k in ("prediction","model_prediction","pseudo_label_value","human_label")): errors.append(f"{p}:forbidden_gt_field")
 if len(codes)>1: errors.append("mixed_topic_dataset_not_allowed")
 return {"status":"PASS" if not errors else "FAIL","records_checked":len(rows),"topic_codes":sorted(codes),"errors":errors,"human_annotation_used":False,"pseudo_labels_used":False,"training_authorized":False}
def generate_topic_dataset(topic_code,count=100,seed=89):
 rows=generate_topic_records(topic_code,count,seed)
 return {"records":rows,"manifest":build_manifest(rows),"validation":validate_topic_records(rows)}
