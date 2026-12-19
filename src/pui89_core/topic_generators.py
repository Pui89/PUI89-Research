"""Topic-specific deterministic synthetic scenarios and automatic GT for PUI89."""
from __future__ import annotations
import hashlib, json, random
from typing import Any
GENERATOR_VERSION="0.2.0"
POLICY="pui89-no-human-label-no-pseudo-label-v1"
TOPIC_PRODUCTS={"C01":"Coconut Harvest AI","C02":"Coconut Harvest AI","S01":"PUI89 Sentinel","S02":"PUI89 Sentinel","H01":"AI HOME","H02":"AI HOME","N01":"AI NOMAD","N02":"AI NOMAD","V01":"PUI89 AI Global SUV","V02":"PUI89 AI Global SUV","M01":"AI Step-Through Scooter","M02":"AI Step-Through Scooter"}
def _r(v,n=5): return round(float(v),n)
def _scenario(c,r):
 if c=="C01":
  h=r.uniform(0,360); s=r.uniform(.25,1); b=r.uniform(.2,1); t=r.random(); q=h/360*.45+s*.30+b*.15+t*.10; known=min(abs(q-z) for z in (.25,.5,.75))>=.012
  return {"visible_hue_deg":_r(h,3),"saturation":_r(s),"brightness":_r(b),"surface_texture_index":_r(t),"appearance_score":_r(q),"observable":True},{"target":"external_appearance_group","value":"appearance_group_"+str(1+sum(q>=z for z in (.25,.5,.75))) if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_material_parameters","rule":"four_bin_observable_appearance_score_v1; not biological maturity"}
 if c=="C02":
  xyz=[_r(r.uniform(-1.7,1.7)),_r(r.uniform(-1.7,1.7)),_r(r.uniform(4,12))]
  fx=800.0; fy=800.0; cx=640.0; cy=360.0
  # Four calibrated pinhole views; occlusion is an explicit scene-state variable.
  offsets=(-0.45,-0.15,0.15,0.45)
  occlusion_mask=[r.random()<.35 for _ in offsets]
  projected=[]
  for view,occluded in enumerate(occlusion_mask):
   if not occluded:
    x_cam=xyz[0]-offsets[view]; z_cam=xyz[2]
    projected.append({"view_id":view,"u_px":_r(fx*x_cam/z_cam+cx,3),"v_px":_r(fy*xyz[1]/z_cam+cy,3),"occluded":False})
  views=len(projected)
  err=_r(r.uniform(0,2.5),3); visible=len(projected)>=2; d=_r(sum(v*v for v in xyz)**.5)
  return {"target_center_camera_m":xyz,"range_m":d,"visible_views":views,"occlusion_mask":occlusion_mask,"projected_pixels":projected,"camera_intrinsics":{"fx_px":fx,"fy_px":fy,"cx_px":cx,"cy_px":cy},"camera_lateral_offsets_m":list(offsets),"reprojection_error_px":err,"camera_calibration_known":True,"target_geometry_known":True},{"target":"3d_harvest_target_localization","value":{"localization_valid":err<=2,"range_m":d,"center_camera_m":xyz} if visible else None,"status":"KNOWN" if visible else "UNKNOWN","source":"known_3d_geometry_and_calibrated_pinhole_projection","rule":"project known 3D center into each calibrated view; visible in at least two views; reprojection threshold 2px; synthetic projection only"}
 if c=="S01":
  s=r.uniform(0,45); rough=r.random(); step=r.uniform(0,.35); clear=r.uniform(0,.45); mu=r.uniform(.1,1); known=r.random()>.04; safe=s<=25 and rough<=.55 and step<=.18 and clear>=.18 and mu>=.35
  return {"slope_deg":_r(s,3),"roughness_index":_r(rough),"step_height_m":_r(step,3),"footprint_clearance_m":_r(clear,3),"friction_coefficient":_r(mu),"robot_config_id":"sentinel_quadruped_baseline_v1","geometry_known":known},{"target":"robot_specific_traversability","value":("traversable" if safe else "non_traversable") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"terrain_mesh_geometry_and_declared_robot_limits","rule":"slope<=25deg;roughness<=0.55;step<=0.18m;clearance>=0.18m;friction>=0.35"}
 if c=="S02":
  roll=r.uniform(-35,35); pitch=r.uniform(-30,30); rate=r.uniform(-120,120); margin=r.uniform(-.12,.18); contacts=r.randint(0,4); known=contacts>=2; unstable=abs(roll)>22 or abs(pitch)>20 or abs(rate)>75 or margin<0
  return {"body_roll_deg":_r(roll,3),"body_pitch_deg":_r(pitch,3),"roll_rate_deg_s":_r(rate,3),"support_margin_m":_r(margin,4),"foot_contacts":contacts,"joint_state_source":"simulator_state"},{"target":"balance_state","value":("balance_loss_risk" if unstable else "stable") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"simulator_body_pose_joint_and_contact_state","rule":"thresholded_roll_pitch_rate_and_support_margin_v1"}
 if c=="H01":
  sensitive=bool(r.getrandbits(1)); present=bool(r.getrandbits(1))
  # Identity-free synthetic sensor channels; no face, voice, biometric or persistent ID fields.
  motion=_r(max(0.0,min(1.0,(.72 if present else .08)+r.uniform(-.12,.12))))
  thermal=_r(max(0.0,min(1.0,(.68 if present else .10)+r.uniform(-.14,.14))))
  door_event=bool(present and r.random()<.25)
  return {"identity_features_required":False,"camera_in_private_zone":False,"motion_energy_index":motion,"thermal_presence_index":thermal,"door_event":door_event,"sensitive_action_visible":sensitive,"raw_identity_data_collected":False},{"target":"identity_free_occupancy_state","value":"occupied" if present else "unoccupied","status":"KNOWN","source":"synthetic_scene_occupancy_geometry_and_agent_presence_state","rule":"occupancy label from simulator agent presence; sensor channels are noisy identity-free observations; sensitive-region visibility is handled separately by privacy policy"}
 if c=="H02":
  leak=r.random()<.12; smoke=r.uniform(0,.8); temp=r.uniform(18,75); current=r.uniform(0,24); humidity=r.uniform(25,98)
  quality={name:r.random() for name in ("water","smoke","temperature","electrical","humidity")}
  fault={name:(quality[name]<.18) for name in quality}
  sensor_age={name:_r(r.uniform(0,1800),1) for name in quality}
  latent={"water_leak":leak,"smoke_level":smoke,"temperature_c":temp,"electrical_current_a":current,"humidity_pct":humidity}
  observed={"water":leak,"smoke":smoke>.25,"temperature":temp>55,"electrical":current>18,"humidity":humidity>85}
  usable=[name for name in quality if not fault[name] and sensor_age[name]<=1000]
  supported=[observed[name] for name in usable]
  conflict=len(set(supported))>1 and any(supported)
  enough=len(usable)>=3 and not conflict
  hazard=any(observed[name] for name in usable)
  value=("hazard_supported" if hazard else "no_hazard_supported") if enough else None
  return {"simulator_hazard_state":latent,"sensor_quality":{k:_r(v) for k,v in quality.items()},"sensor_fault":fault,"sensor_age_ms":sensor_age,"observed_hazard_flags":observed,"usable_sensor_count":len(usable),"cross_sensor_conflict":conflict},{"target":"multimodal_home_hazard_evidence_state","value":value,"status":"KNOWN" if enough else "UNKNOWN","source":"simulator_physical_event_state_sensor_response_and_injected_faults","rule":"require_at_least_3_fresh_nonfaulty_modalities_and_no_cross_sensor_conflict; hazard if any usable modality crosses its declared physical threshold; UNKNOWN otherwise"}
 if c=="N01":
  event=r.choice(("pickup","set_down","tilt","impact","rolling","stationary")); payload=r.uniform(2,18)
  orientation=r.uniform(-90,90); ax=r.uniform(-3,3); ay=r.uniform(-3,3); az=r.uniform(-3,3)
  impulse=r.uniform(0,18) if event in ("set_down","impact") else r.uniform(0,1.5)
  contact=event in ("set_down","impact"); t0=r.uniform(0,2); sensor_offset=r.uniform(-.025,.025)
  peak=(ax*ax+ay*ay+az*az)**.5+impulse/max(payload,1)
  return {"event_timestamp_s":_r(t0,4),"sensor_timestamp_offset_s":_r(sensor_offset,5),"payload_mass_kg":_r(payload,3),"orientation_pitch_deg":_r(orientation,3),"imu_accel_xyz_mps2":[_r(ax,4),_r(ay,4),_r(az,4)],"imu_angular_speed_rad_s":_r(r.uniform(0,8),4),"contact_event":contact,"contact_impulse_ns":_r(impulse,4),"simulator_event_state":event,"peak_impact_exposure_index":_r(peak,4)},{"target":"luggage_handling_event_reconstruction","value":{"event_type":event,"event_time_s":_r(t0,4),"impact_exposure_index":_r(peak,4),"impact_event":contact},"status":"KNOWN","source":"rigid_body_simulator_state_contact_events_and_time_aligned_inertial_measurements","rule":"event label from simulator state; impact exposure from contact impulse and payload; impact is not proof of damage"}
 if c=="N02":
  # Simplified lumped thermal RC simulator. Ground truth comes only from injected
  # simulator parameters/state; this is not a validated hardware thermal model.
  ambient=r.uniform(20,40); workload=r.uniform(3,18); battery=r.uniform(35,95)
  dt=1.0; steps=90; cth=1800.0
  baseline_rth=r.uniform(.65,1.05)
  degradation=r.choice(("healthy","heatsink_resistance_increase","fan_efficiency_loss","airflow_obstruction"))
  severity=r.uniform(1.25,2.0) if degradation!="healthy" else 1.0
  rth=baseline_rth*(severity if degradation=="heatsink_resistance_increase" else 1.0)
  fan_efficiency=(1.0/severity) if degradation=="fan_efficiency_loss" else 1.0
  airflow_factor=(1.0/severity) if degradation=="airflow_obstruction" else 1.0
  temp=ambient+2.0; fan_rpm=0.0; fan_power=0.0; samples=[]
  for step in range(steps):
   # Policy uses measured temperature only; the simulator retains true state.
   fan_rpm=0.0 if temp<48 else min(4200.0,900.0+(temp-48.0)*115.0)
   fan_power=0.0 if fan_rpm==0 else .7+2.3*(fan_rpm/4200.0)**2
   fan_gain=(fan_rpm/4200.0)*.55*fan_efficiency*airflow_factor
   g_total=(1.0/rth)+fan_gain
   heat_out=max(0.0,(temp-ambient)*g_total)
   temp += ((workload-heat_out)/cth)*dt
   # Synthetic telemetry noise and a deterministic stale/fault injection.
   measured=temp+r.uniform(-.18,.18)
   samples.append((measured,fan_rpm,fan_power,temp))
  sensor_fault=r.random()<.08
  stale_sensor=r.random()<.05
  final_measured,fan_rpm,fan_power,true_temp=samples[-1]
  if stale_sensor: final_measured=samples[-12][0]
  if sensor_fault: final_measured=None
  # Healthy reference predicts equilibrium under the declared final fan state.
  ref_g=(1.0/baseline_rth)+(fan_rpm/4200.0)*.55
  predicted_temp=ambient+workload/max(ref_g,1e-6)
  residual=None if final_measured is None else _r(final_measured-predicted_temp,4)
  enough=not sensor_fault and not stale_sensor
  detected=(residual is not None and residual>2.0)
  energy_wh=_r(sum(x[2] for x in samples)*dt/3600.0,6)
  return {"ambient_temperature_c":_r(ambient,3),"workload_heat_w":_r(workload,3),
   "battery_state_pct":_r(battery,3),"thermal_capacitance_j_per_k":cth,
   "healthy_thermal_resistance_k_per_w":_r(baseline_rth,4),
   "simulator_thermal_resistance_k_per_w":_r(rth,4),
   "cooling_degradation_injected":degradation,"degradation_severity":_r(severity,4),
   "fan_efficiency_factor":_r(fan_efficiency,4),"airflow_factor":_r(airflow_factor,4),
   "temperature_telemetry_c":_r(final_measured,4) if final_measured is not None else None,
   "simulator_true_temperature_c":_r(true_temp,4),"fan_rpm":_r(fan_rpm,2),
   "fan_power_w":_r(fan_power,4),"fan_energy_wh":energy_wh,
   "temperature_sensor_fault":sensor_fault,"temperature_sensor_stale":stale_sensor,
   "thermal_model_residual_c":residual,"workload_control_policy":"fan_off_below_48c_variable_speed_above_48c_simulation_only"},  {"target":"cooling_degradation_and_energy_aware_control",
   "value":{"degradation_state":degradation,"degradation_detectable_from_telemetry":detected,
    "thermal_model_residual_c":residual,"fan_energy_wh":energy_wh,
    "thermal_limit_exceeded":true_temp>=75.0} if enough else None,
   "status":"KNOWN" if enough else "UNKNOWN",
   "source":"known_lumped_thermal_rc_simulator_parameters_state_and_injected_sensor_faults",
   "rule":"compare measured temperature with healthy-reference RC estimate; residual>2C flags cooling degradation; stale_or_faulty_temperature_sensor_means_UNKNOWN; energy is integrated simulated fan power; thermal_limit_75C_is_a_simulator_threshold_not_a_product_safety_claim"}
 if c=="V01":
  dist=r.uniform(5,120); speed=r.uniform(0,35); ttc=dist/max(speed,.1); water=r.uniform(0,900); mu=r.uniform(.1,.9); known=r.random()>.03; hazard=ttc<3 or water>300 or mu<.25
  return {"hazard_distance_m":_r(dist,3),"ego_speed_mps":_r(speed,3),"time_to_collision_s":_r(ttc,4),"water_depth_mm":_r(water,2),"road_friction":_r(mu),"track_sequence_known":known},{"target":"temporal_road_hazard_state","value":("hazard" if hazard else "no_declared_hazard") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_trajectory_road_and_water_geometry","rule":"ttc<3s_or_water_depth>300mm_or_friction<0.25"}
 if c=="V02":
  names=("camera","radar","wheel_speed","imu")
  latent_hazard=r.random()
  quality={n:_r(r.random()) for n in names}
  timestamps={n:_r(r.uniform(0,.5),4) for n in names}
  estimates={n:_r(max(0.0,min(1.0,latent_hazard+r.gauss(0,.06))),4) for n in names}
  usable=[estimates[n] for n in names if quality[n]>=.5 and timestamps[n]<=.2]
  spread=max(usable)-min(usable) if len(usable)>=2 else None
  enough=len(usable)>=3 and spread is not None and spread<=.2
  value={"risk_state":"hazard" if latent_hazard>=.5 else "no_declared_hazard","latent_hazard_score":_r(latent_hazard),"evidence_sufficient":True,"usable_modalities":len(usable),"estimate_spread":_r(spread)} if enough else None
  return {"latent_hazard_score":_r(latent_hazard),"modality_quality":{k:_r(v) for k,v in quality.items()},"sensor_timestamp_age_s":timestamps,"normalized_hazard_estimates":estimates,"usable_modality_count":len(usable),"estimate_spread":_r(spread) if spread is not None else None},{"target":"asynchronous_multimodal_vehicle_risk_evidence","value":value,"status":"KNOWN" if enough else "UNKNOWN","source":"simulator_latent_hazard_state_sensor_observation_noise_timestamps_and_injected_quality_faults","rule":"use only modalities with quality>=0.5 and timestamp_age<=0.2s; require at least 3 usable modalities and estimate spread<=0.2; otherwise UNKNOWN and abstain"}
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
