"""Topic-specific deterministic synthetic scenarios and automatic GT for PUI89."""
from __future__ import annotations
import hashlib, json, random
from typing import Any
GENERATOR_VERSION="0.7.0"
POLICY="pui89-no-human-label-no-pseudo-label-v1"
TOPIC_PRODUCTS={"C01":"Coconut Harvest AI","C02":"Coconut Harvest AI","S01":"PUI89 Sentinel","S02":"PUI89 Sentinel","H01":"AI HOME","H02":"AI HOME","N01":"AI NOMAD","N02":"AI NOMAD","V01":"PUI89 AI Global SUV","V02":"PUI89 AI Global SUV","M01":"AI Step-Through Scooter","M02":"AI Step-Through Scooter"}
def _r(v,n=5): return round(float(v),n)
def _scenario(c,r):
 if c=="C01":
  # Latent appearance parameters define simulator truth; model inputs are noisy
  # camera-derived observations. The exact score is never exposed to the model.
  h_true=r.uniform(0,360); s_true=r.uniform(.25,1); b_true=r.uniform(.2,1); t_true=r.random()
  q=_r(h_true/360*.45+s_true*.30+b_true*.15+t_true*.10)
  known=min(abs(q-z) for z in (.25,.5,.75))>=.012
  h_obs=_r((h_true+r.gauss(0,3.0))%360,3)
  s_obs=_r(max(0.0,min(1.0,s_true+r.gauss(0,.03))))
  b_obs=_r(max(0.0,min(1.0,b_true+r.gauss(0,.04))))
  t_obs=_r(max(0.0,min(1.0,t_true+r.gauss(0,.05))))
  latent={"appearance_score":q,"visible_hue_deg_true":_r(h_true,4),"saturation_true":_r(s_true,5),"brightness_true":_r(b_true,5),"surface_texture_index_true":_r(t_true,5)}
  return {"visible_hue_deg":h_obs,"saturation":s_obs,"brightness":b_obs,"surface_texture_index":t_obs,"appearance_measurement_noise_model":"hue_sigma_3deg;saturation_sigma_0.03;brightness_sigma_0.04;texture_sigma_0.05","observable":True},{"target":"external_appearance_group","value":"appearance_group_"+str(1+sum(q>=z for z in (.25,.5,.75))) if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"latent_synthetic_material_parameters_with_noisy_camera_feature_observations","rule":"four_bin_observable_appearance_score_v1; score retained only in simulator GT audit; not biological maturity","simulator_latent_truth_audit_only":latent}
 if c=="C02":
  z=_r(r.uniform(4.0,12.0),4)
  # Latent 3D target geometry is simulator truth; only noisy 2D detections
  # and declared camera calibration are exposed as model inputs.
  x_limit=max(.1,(640.0-30.0)*z/800.0-.45)
  y_limit=max(.1,(360.0-30.0)*z/800.0)
  xyz=[_r(r.uniform(-x_limit,x_limit)),_r(r.uniform(-y_limit,y_limit)),z]
  fx=800.0; fy=800.0; cx=640.0; cy=360.0
  offsets=(-0.45,-0.15,0.15,0.45)
  occlusion_mask=[r.random()<.45 for _ in offsets]
  projected=[]; residual_sq=[]
  for view,occluded in enumerate(occlusion_mask):
   if not occluded:
    x_cam=xyz[0]-offsets[view]; z_cam=xyz[2]
    true_u=fx*x_cam/z_cam+cx; true_v=fy*xyz[1]/z_cam+cy
    du=r.gauss(0,.35); dv=r.gauss(0,.35)
    measured_u=_r(true_u+du,3); measured_v=_r(true_v+dv,3)
    projected.append({"view_id":view,"u_px":measured_u,"v_px":measured_v})
    residual_sq.extend((du*du,dv*dv))
  views=len(projected)
  err=_r((sum(residual_sq)/len(residual_sq))**.5,4) if residual_sq else None
  localization_valid=views>=2 and err is not None and err<=1.0
  d=_r(sum(v*v for v in xyz)**.5)
  value={"localization_valid":localization_valid,"range_m":d,"center_camera_m":xyz,"reprojection_error_px":err}
  return {"visible_views":views,"projected_pixels":projected,"camera_intrinsics":{"fx_px":fx,"fy_px":fy,"cx_px":cx,"cy_px":cy},"camera_lateral_offsets_m":list(offsets),"camera_calibration_known":True,"projection_noise_sigma_px":.35},{"target":"3d_harvest_target_localization","value":value,"status":"KNOWN","source":"known_3d_geometry_calibrated_pinhole_projection_and_injected_pixel_noise","rule":"all scenes retain deterministic simulator 3D truth; model sees only noisy 2D detections and declared calibration; localization_valid is false when fewer than two views or reprojection RMS exceeds 1px; geometry regression metrics must be reported only on valid-localization scenes; synthetic projection only"}
 if c=="S01":
  # Latent terrain properties define simulator truth; inputs are noisy estimates.
  s_true=r.uniform(0,45); rough_true=r.random(); step_true=r.uniform(0,.35); clear_true=r.uniform(0,.45); mu_true=r.uniform(.1,1)
  s=_r(max(0.0,s_true+r.gauss(0,.8)),3)
  rough=_r(max(0.0,min(1.0,rough_true+r.gauss(0,.04))))
  step=_r(max(0.0,step_true+r.gauss(0,.015)),3)
  clear=_r(max(0.0,clear_true+r.gauss(0,.015)),3)
  mu_est=_r(max(.05,min(1.0,mu_true+r.gauss(0,.06))))
  known=r.random()>.04
  safe=s_true<=25 and rough_true<=.55 and step_true<=.18 and clear_true>=.18 and mu_true>=.35
  latent={"slope_true_deg":_r(s_true,4),"roughness_true_index":_r(rough_true,5),"step_height_true_m":_r(step_true,4),"footprint_clearance_true_m":_r(clear_true,4),"surface_friction_true":_r(mu_true,5)}
  return {"slope_estimate_deg":s,"roughness_estimate_index":rough,"step_height_estimate_m":step,"footprint_clearance_estimate_m":clear,"friction_estimate":mu_est,"measurement_noise_model":"slope_sigma_0.8deg;roughness_sigma_0.04;step_sigma_0.015m;clearance_sigma_0.015m;friction_sigma_0.06","robot_config_id":"sentinel_quadruped_baseline_v1","geometry_known":known},{"target":"robot_specific_traversability","value":("traversable" if safe else "non_traversable") if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"latent_terrain_mesh_physics_and_declared_robot_limits","rule":"GT uses latent terrain truth: slope<=25deg;roughness<=0.55;step<=0.18m;clearance>=0.18m;friction>=0.35; model inputs are noisy estimates only","simulator_latent_truth_audit_only":latent}
 if c=="S02":
  from .s02_vibration import generate_s02_episode
  sensor_fault=r.choice(("none","none","none","none","none","none","none","none","bias","drift","dropout","saturation"))
  episode=generate_s02_episode(seed=r.getrandbits(32),episode_index=0,sensor_fault=sensor_fault)
  return episode["inputs"],episode["ground_truth"]
 if c=="H01":
  sensitive=bool(r.getrandbits(1)); present=bool(r.getrandbits(1))
  # Identity-free synthetic sensor channels; no face, voice, biometric or persistent ID fields.
  motion=_r(max(0.0,min(1.0,(.72 if present else .08)+r.uniform(-.12,.12))))
  thermal=_r(max(0.0,min(1.0,(.68 if present else .10)+r.uniform(-.14,.14))))
  door_event=bool(present and r.random()<.25)
  return {"identity_features_required":False,"camera_in_private_zone":False,"motion_energy_index":motion,"thermal_presence_index":thermal,"door_event":door_event,"sensitive_action_visible":sensitive,"raw_identity_data_collected":False},{"target":"identity_free_occupancy_state","value":"occupied" if present else "unoccupied","status":"KNOWN","source":"synthetic_scene_occupancy_geometry_and_agent_presence_state","rule":"occupancy label from simulator agent presence; sensor channels are noisy identity-free observations; sensitive-region visibility is handled separately by privacy policy"}
 if c=="H02":
  leak=r.random()<.12; smoke=r.uniform(0,.8); temp=r.uniform(18,75); current=r.uniform(0,24); humidity=r.uniform(25,98)
  names=("water","smoke","temperature","electrical","humidity")
  quality={name:r.random() for name in names}
  common_mode_fault=r.random()<.04
  fault={name:(common_mode_fault or quality[name]<.18) for name in names}
  sensor_age={name:_r(r.uniform(0,1800),1) for name in names}
  latent={"water_leak":leak,"smoke_level":smoke,"temperature_c":temp,"electrical_current_a":current,"humidity_pct":humidity}
  # Sensor responses are noisy measurements; thresholded hazard flags are never
  # exposed. Ground-truth hazard state is computed independently from latent truth.
  readings={
   "water_level_mm":_r(max(0.0,(12.0 if leak else 0.0)+r.gauss(0,2.0)),3),
   "smoke_ppm":_r(max(0.0,smoke*100.0+r.gauss(0,3.0)),3),
   "temperature_c":_r(temp+r.gauss(0,.8),3),
   "electrical_current_a":_r(max(0.0,current+r.gauss(0,.25)),3),
   "humidity_pct":_r(max(0.0,min(100.0,humidity+r.gauss(0,1.5))),3),
  }
  usable=[name for name in names if not fault[name] and sensor_age[name]<=1000]
  enough=len(usable)>=3
  hazard=leak or smoke>.25 or temp>55 or current>18 or humidity>85
  value=("hazard_supported" if hazard else "no_hazard_supported") if enough else None
  return {"sensor_quality":{k:_r(v) for k,v in quality.items()},"sensor_fault":fault,"common_mode_fault":common_mode_fault,"sensor_age_ms":sensor_age,"sensor_readings":readings,"usable_sensor_count":len(usable)},{"target":"multimodal_home_hazard_evidence_state","value":value,"status":"KNOWN" if enough else "UNKNOWN","source":"latent_simulator_hazard_state_with_noisy_physical_sensor_response_and_independent_fault_injection","simulator_latent_truth_audit_only":latent,"rule":"hazard GT is computed from latent event state (water leak OR smoke>0.25 OR temperature>55C OR current>18A OR humidity>85%); model inputs contain noisy continuous sensor readings, never thresholded hazard flags; require at least three fresh nonfaulty modalities; otherwise UNKNOWN"}
 if c=="N01":
  event=r.choice(("pickup","set_down","tilt","impact","rolling","stationary")); payload=r.uniform(2,18)
  t0=r.uniform(0,2); sensor_offset=r.uniform(-.025,.025)
  ax=ay=az=0.0; omega=0.0; impulse=0.0; contact=False
  if event=="pickup":
   orientation=r.uniform(-65,-20); az=r.uniform(1.0,3.0); omega=r.uniform(.2,1.5)
  elif event=="set_down":
   orientation=r.uniform(-12,12); az=r.uniform(-5,-1); impulse=r.uniform(2,9); contact=True
  elif event=="impact":
   orientation=r.uniform(-25,25); ax=r.uniform(-2,2); ay=r.uniform(-2,2); az=r.uniform(-8,-2); impulse=r.uniform(8,18); contact=True
  elif event=="tilt":
   orientation=r.choice((-1,1))*r.uniform(25,80); omega=r.uniform(1.0,4.0)
  elif event=="rolling":
   orientation=r.uniform(-8,8); ax=r.uniform(-.8,.8); ay=r.uniform(-.8,.8); omega=r.uniform(.1,.8)
  else:
   orientation=r.uniform(-2,2); ax=r.uniform(-.08,.08); ay=r.uniform(-.08,.08); az=r.uniform(-.08,.08); omega=r.uniform(0,.05)
  accel=[_r(ax,4),_r(ay,4),_r(az,4)]
  peak=(ax*ax+ay*ay+az*az)**.5+impulse/max(payload,1)
  return {"event_timestamp_s":_r(t0,4),"sensor_timestamp_offset_s":_r(sensor_offset,5),"payload_mass_kg":_r(payload,3),"orientation_pitch_deg":_r(orientation,3),"imu_accel_xyz_mps2":accel,"imu_angular_speed_rad_s":_r(omega,4),"contact_event":contact,"contact_impulse_ns":_r(impulse,4)},{"target":"luggage_handling_event_reconstruction","value":{"event_type":event,"event_time_s":_r(t0,4),"impact_exposure_index":_r(peak,4),"impact_event":contact},"status":"KNOWN","source":"rigid_body_simulator_event_state_contact_impulse_and_event_conditioned_inertial_measurements","rule":"event-conditioned orientation, inertial response and contact impulse; pickup/tilt/rolling/stationary have no impact contact; set_down/impact include contact impulse; impact exposure is not proof of damage"}
 if c=="N02":
  # Simplified lumped thermal RC simulator. Hidden simulator state is reserved for
  # deterministic ground truth and MUST NOT be exposed as model input features.
  ambient=r.uniform(20,40); workload=r.uniform(3,18); battery=r.uniform(35,95)
  dt=5.0; steps=180; cth=1800.0
  baseline_rth=r.uniform(.65,1.05)
  degradation=r.choice(("healthy","heatsink_resistance_increase","fan_efficiency_loss","airflow_obstruction"))
  severity=r.uniform(1.25,2.0) if degradation!="healthy" else 1.0
  rth=baseline_rth*(severity if degradation=="heatsink_resistance_increase" else 1.0)
  fan_efficiency=(1.0/severity) if degradation=="fan_efficiency_loss" else 1.0
  airflow_factor=(1.0/severity) if degradation=="airflow_obstruction" else 1.0
  temp=ambient+2.0; healthy_ref_temp=ambient+2.0; fan_rpm=0.0; fan_power=0.0; samples=[]
  for step in range(steps):
   # The same fan command drives degraded and healthy-reference trajectories.
   fan_rpm=0.0 if temp<48 else min(4200.0,900.0+(temp-48.0)*115.0)
   fan_power=0.0 if fan_rpm==0 else .7+2.3*(fan_rpm/4200.0)**2
   fan_gain=(fan_rpm/4200.0)*.55*fan_efficiency*airflow_factor
   g_total=(1.0/rth)+fan_gain
   heat_out=max(0.0,(temp-ambient)*g_total)
   temp += ((workload-heat_out)/cth)*dt
   healthy_gain=(fan_rpm/4200.0)*.55
   healthy_g=(1.0/baseline_rth)+healthy_gain
   healthy_heat_out=max(0.0,(healthy_ref_temp-ambient)*healthy_g)
   healthy_ref_temp += ((workload-healthy_heat_out)/cth)*dt
   measured=temp+r.uniform(-.18,.18)
   samples.append((measured,fan_rpm,fan_power,temp,healthy_ref_temp))
  sensor_fault=r.random()<.08
  stale_sensor=r.random()<.05
  final_measured,fan_rpm,fan_power,true_temp,predicted_temp=samples[-1]
  if stale_sensor: final_measured=samples[-12][0]
  if sensor_fault: final_measured=None
  residual=None if final_measured is None else _r(final_measured-predicted_temp,4)
  enough=not sensor_fault and not stale_sensor
  detected=(residual is not None and residual>1.0)
  energy_wh=_r(sum(x[2] for x in samples)*dt/3600.0,6)
  # Only operationally observable/calibrated values enter inputs. Injected
  # degradation parameters and simulator-only true temperature remain hidden.
  return {"ambient_temperature_c":_r(ambient,3),"workload_heat_w":_r(workload,3),
   "battery_state_pct":_r(battery,3),"thermal_capacitance_j_per_k":cth,
   "simulation_step_s":dt,"simulation_steps":steps,
   "healthy_reference_temperature_c":_r(predicted_temp,4),
   "healthy_thermal_resistance_k_per_w":_r(baseline_rth,4),
   "temperature_telemetry_c":_r(final_measured,4) if final_measured is not None else None,
   "fan_rpm":_r(fan_rpm,2),"fan_power_w":_r(fan_power,4),"fan_energy_wh":energy_wh,
   "temperature_sensor_fault":sensor_fault,"temperature_sensor_stale":stale_sensor,
   "workload_control_policy":"fan_off_below_48c_variable_speed_above_48c_simulation_only"},  {"target":"cooling_degradation_and_energy_aware_control",
   "value":{"degradation_state":degradation,"degradation_detectable_from_telemetry":detected,
    "thermal_model_residual_c":residual,"fan_energy_wh":energy_wh,
    "thermal_limit_exceeded":true_temp>=75.0} if enough else None,
   "status":"KNOWN" if enough else "UNKNOWN",
   "source":"known_lumped_thermal_rc_simulator_parameters_state_and_injected_sensor_faults",
   "rule":"compare observed temperature telemetry with a healthy-reference RC trajectory driven by the same fan command; residual>1C flags detectable cooling degradation; injected degradation parameters and true simulator temperature are hidden from model inputs; stale_or_faulty_temperature_sensor_means_UNKNOWN; energy is integrated simulated fan power; thermal_limit_75C_is_a_simulator_threshold_not_a_product_safety_claim"}
 if c=="V01":
  dist=r.uniform(5,120); speed=r.uniform(0,35); water=r.uniform(0,900); mu=r.uniform(.1,.9)
  camera_q=r.random(); radar_q=r.random(); wheel_q=r.random()
  measured_dist=max(0.0,dist+r.gauss(0,.25+(.02*dist)))
  measured_speed=max(0.0,speed+r.gauss(0,.15))
  measured_water=max(0.0,water+r.gauss(0,12.0))
  measured_mu=max(.01,min(1.0,mu+r.gauss(0,.025)))
  usable=sum(q>=.35 for q in (camera_q,radar_q,wheel_q))
  known=usable>=2 and r.random()>.03
  ttc=dist/max(speed,.1); hazard=ttc<3 or water>300 or mu<.25
  return {"hazard_distance_measurement_m":_r(measured_dist,3),"ego_speed_measurement_mps":_r(measured_speed,3),"water_depth_measurement_mm":_r(measured_water,2),"road_friction_estimate":_r(measured_mu),"camera_quality":_r(camera_q),"radar_quality":_r(radar_q),"wheel_speed_quality":_r(wheel_q),"usable_modality_count":usable,"measurement_noise_model":"distance_sigma_0.25m_plus_2pct;speed_sigma_0.15mps;water_sigma_12mm;friction_sigma_0.025"},{"target":"temporal_road_hazard_state","value":{"hazard_state":"hazard" if hazard else "no_declared_hazard","time_to_collision_s":_r(ttc,4),"scene_water_depth_mm":_r(water,2),"scene_friction":_r(mu)} if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"latent_synthetic_road_water_trajectory_geometry_with_noisy_sensor_observations","rule":"ground truth from latent scene geometry; observations include declared modality noise; require at least two modalities with quality>=0.35; TTC<3s_or_water_depth>300mm_or_friction<0.25; UNKNOWN when coverage is insufficient"}
 if c=="V02":
  names=("camera","radar","wheel_speed","imu")
  latent_hazard=r.random()
  # Keep meaningful asynchronous latency and quality variation while ensuring
  # enough aligned observations exist to evaluate selective risk/abstention.
  quality={n:_r(r.uniform(.35,1.0)) for n in names}
  timestamps={n:_r(r.uniform(0,.3),4) for n in names}
  estimates={n:_r(max(0.0,min(1.0,latent_hazard+r.gauss(0,.06))),4) for n in names}
  usable=[estimates[n] for n in names if quality[n]>=.5 and timestamps[n]<=.2]
  spread=max(usable)-min(usable) if len(usable)>=2 else None
  enough=len(usable)>=3 and spread is not None and spread<=.2
  value={"risk_state":"hazard" if latent_hazard>=.5 else "no_declared_hazard","latent_hazard_score":_r(latent_hazard),"evidence_sufficient":True,"usable_modalities":len(usable),"estimate_spread":_r(spread)} if enough else None
  return {"modality_quality":{k:_r(v) for k,v in quality.items()},"sensor_timestamp_age_s":timestamps,"normalized_hazard_estimates":estimates,"usable_modality_count":len(usable),"estimate_spread":_r(spread) if spread is not None else None},{"target":"asynchronous_multimodal_vehicle_risk_evidence","value":value,"status":"KNOWN" if enough else "UNKNOWN","source":"simulator_latent_hazard_state_sensor_observation_noise_timestamps_and_injected_quality_faults","rule":"use only modalities with quality>=0.5 and timestamp_age<=0.2s; require at least 3 usable modalities and estimate spread<=0.2; otherwise UNKNOWN and abstain"}
 if c=="M01":
  water=r.uniform(0,450); current=r.uniform(0,2); vis=r.random(); edge=r.uniform(.05,.8)
  camera_q=r.random(); reference_known=r.random()>.05
  depth_noise=8.0+(1.0-vis)*35.0
  observed_water=max(0.0,water+r.gauss(0,depth_noise))
  observed_current=max(0.0,current+r.gauss(0,.08))
  observed_visibility=max(0.0,min(1.0,vis+r.gauss(0,.04)))
  observed_edge=max(0.0,edge+r.gauss(0,.025))
  known=reference_known and camera_q>=.25
  hazard=water>100 or current>.7 or vis<.25
  return {"rider_view_water_depth_estimate_mm":_r(observed_water,2),"water_current_estimate_mps":_r(observed_current,3),"surface_visibility_estimate":_r(observed_visibility),"road_edge_clearance_estimate_m":_r(observed_edge,3),"camera_quality":_r(camera_q),"water_surface_reference_known":reference_known,"depth_measurement_noise_sigma_mm":_r(depth_noise,2)},{"target":"rider_view_flood_hazard_assessment","value":{"hazard_state":"hazard" if hazard else "no_declared_hazard","scene_water_depth_mm":_r(water,2),"scene_current_mps":_r(current,3),"scene_visibility":_r(vis)} if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"latent_synthetic_water_surface_and_road_geometry_with_visibility_dependent_camera_measurement_noise","rule":"scene ground truth from synthetic water/road geometry; camera depth noise increases as visibility decreases; UNKNOWN when camera quality<0.25 or water-surface reference is unavailable; depth>100mm_or_current>0.7mps_or_visibility<0.25; never_authorizes_riding"}
 if c=="M02":
  speed=r.uniform(0,15); steer=r.uniform(-.45,.45); mu=r.uniform(.12,.9)
  terrain_roughness=r.uniform(0,1)
  fault=r.choice(("none","imu_bias","wheel_speed_dropout","friction_mismatch"))
  imu_bias=r.uniform(.35,.9) if fault=="imu_bias" else 0.0
  imu_valid=True; wheel_valid=fault!="wheel_speed_dropout"
  mu_observed=min(.95,mu+r.uniform(.2,.45)) if fault=="friction_mismatch" else mu
  true_yaw=speed*steer*max(mu,.05)/.32
  model_yaw=speed*steer*max(mu_observed,.05)/.32
  observed_yaw=true_yaw+imu_bias+r.gauss(0,.035)
  wheel_speed= None if not wheel_valid else speed+r.gauss(0,.035)
  residual=abs(observed_yaw-model_yaw) if imu_valid else None
  known=imu_valid and wheel_valid
  anomaly=(residual is not None and residual>.25)
  return {"speed_mps":_r(speed,3),"steering_fraction":_r(steer),"surface_friction_estimate":_r(mu_observed),"terrain_roughness_index":_r(terrain_roughness),"wheel_speed_mps":_r(wheel_speed,4) if wheel_speed is not None else None,"imu_yaw_rate_rad_s":_r(observed_yaw,4) if imu_valid else None,"reference_yaw_rate_rad_s":_r(model_yaw,4),"imu_valid":imu_valid,"wheel_speed_valid":wheel_valid,"yaw_model":"yaw_rate=v*steering*friction/0.32"},{"target":"two_wheel_stability_anomaly_under_sensor_faults","value":{"anomaly":"detected" if anomaly else "not_detected","yaw_residual_rad_s":_r(residual,4) if residual is not None else None,"fault_injected":fault} if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"declared_two_wheel_reference_dynamics_and_injected_sensor_fault_state","rule":"compare IMU yaw against friction-estimate-conditioned reference yaw; injected IMU bias and friction-estimate mismatch produce residuals; UNKNOWN if required IMU or wheel-speed channel is unavailable; simplified dynamics only, not a vehicle safety model"}
 raise ValueError(f"unsupported topic: {c}")

def generate_topic_records(topic_code: str,count: int=100,seed: int=89) -> list[dict[str,Any]]:
 c=topic_code.upper()
 if c not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic code: {topic_code}")
 if not 1<=count<=100000: raise ValueError("count must be between 1 and 100000")
 rng=random.Random(seed); rows=[]
 for i in range(count):
  inputs,gt=_scenario(c,rng)
  rows.append({"schema_version":1,"record_id":f"{c}-topic-v1-{seed}-{i:06d}","topic_code":c,"product":TOPIC_PRODUCTS[c],"scene_id":f"{c}-scene-{seed}-{i:06d}","sample_index":i,"timestamp_s":_r(i*.1,3),"seed":seed,"data_class":"SYNTHETIC","generator_version":GENERATOR_VERSION,"inputs":inputs,"ground_truth":{**gt,"human_annotation":False,"manual_label_correction":False,"pseudo_label":False,"ai_prediction_used_as_ground_truth":False}})
 return rows

def canonical_jsonl(rows):
 return "".join(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)+"\n" for x in rows).encode("utf-8")
def build_manifest(rows):
 if not rows: raise ValueError("cannot create manifest for empty dataset")
 return {"manifest_version":1,"dataset_id":f"PUI89-{rows[0]['topic_code']}-SYNTH-{rows[0]['seed']}","topic_code":rows[0]["topic_code"],"record_count":len(rows),"generator_version":GENERATOR_VERSION,"policy":POLICY,"data_class":"SYNTHETIC","human_annotation":False,"pseudo_labels":False,"ai_predictions_are_ground_truth":False,"sha256_jsonl":hashlib.sha256(canonical_jsonl(rows)).hexdigest(),"training_authorized":False,"evidence_status":"SYNTHETIC_GENERATED_NOT_PHYSICALLY_VALIDATED"}
def validate_topic_records(rows):
 errors=[]; seen=set(); scene_ids=set(); codes=set()
 if not rows: errors.append("dataset_empty")
 for i,row in enumerate(rows):
  p=f"row_{i}"
  if not isinstance(row,dict): errors.append(f"{p}:not_object"); continue
  required={"record_id","topic_code","product","scene_id","sample_index","timestamp_s","seed","data_class","generator_version","inputs","ground_truth"}; missing=required-row.keys()
  if missing: errors.append(f"{p}:missing_fields:{','.join(sorted(missing))}"); continue
  c=row["topic_code"]; codes.add(c)
  if c not in TOPIC_PRODUCTS or row["product"]!=TOPIC_PRODUCTS.get(c): errors.append(f"{p}:topic_product_mismatch")
  if row["record_id"] in seen: errors.append(f"{p}:duplicate_record_id")
  seen.add(row["record_id"])
  scene_id=row.get("scene_id")
  if not isinstance(scene_id,str) or not scene_id: errors.append(f"{p}:missing_scene_id")
  elif scene_id in scene_ids: errors.append(f"{p}:duplicate_scene_id")
  else: scene_ids.add(scene_id)
  if row["data_class"]!="SYNTHETIC": errors.append(f"{p}:data_class_must_be_SYNTHETIC")
  gt=row["ground_truth"]
  if not isinstance(gt,dict): errors.append(f"{p}:ground_truth_not_object"); continue
  if (gt.get("human_annotation") is not False or gt.get("manual_label_correction") is not False
          or gt.get("pseudo_label") is not False): errors.append(f"{p}:label_policy_violation")
  if gt.get("ai_prediction_used_as_ground_truth") is not False: errors.append(f"{p}:ai_prediction_gt_forbidden")
  if gt.get("status") not in {"KNOWN","UNKNOWN"}: errors.append(f"{p}:invalid_status")
  if gt.get("status")=="UNKNOWN" and gt.get("value") is not None: errors.append(f"{p}:unknown_value_must_be_null")
  if gt.get("status")=="KNOWN" and not gt.get("source"): errors.append(f"{p}:known_gt_requires_source")
  if any(k in gt for k in ("prediction","model_prediction","pseudo_label_value","human_label")): errors.append(f"{p}:forbidden_gt_field")
  forbidden_by_topic={
   "C01":{"appearance_score","appearance_group"},
   "C02":{"target_center_camera_m","range_m","reprojection_error_px"},
   "S01":{"slope_true_deg","roughness_true_index","step_height_true_m","footprint_clearance_true_m","surface_friction_true"},
   "S02":{"simulator_latent_truth_audit_only","gait_component_mps2","terrain_component_mps2",
    "robot_anomaly_component_mps2","sensor_noise_component_mps2","terrain_event_indices",
    "robot_fault_type","terrain_type","sensor_fault_injected"},
   "H02":{"simulator_hazard_state"},
   "N01":{"simulator_event_state","peak_impact_exposure_index"},
   "N02":{"simulator_thermal_resistance_k_per_w","cooling_degradation_injected",
    "degradation_severity","fan_efficiency_factor","airflow_factor","simulator_true_temperature_c",
    "thermal_model_residual_c"},
   "V02":{"latent_hazard_score"},
   "M02":{"surface_friction_true","simulator_true_yaw_rate_rad_s","sensor_fault_injected"}
  }
  if isinstance(row.get("inputs"),dict) and forbidden_by_topic.get(c,set()).intersection(row["inputs"]):
   errors.append(f"{p}:{c.lower()}_simulator_oracle_leakage")
  if c=="N02" and isinstance(row.get("inputs"),dict):
   inputs=row["inputs"]
   forbidden_n02={"simulator_thermal_resistance_k_per_w","cooling_degradation_injected",
    "degradation_severity","fan_efficiency_factor","airflow_factor",
    "simulator_true_temperature_c","thermal_model_residual_c"}
   if forbidden_n02.intersection(inputs): errors.append(f"{p}:n02_simulator_oracle_leakage")
   if inputs.get("temperature_sensor_fault") or inputs.get("temperature_sensor_stale"):
    if gt.get("status")!="UNKNOWN": errors.append(f"{p}:n02_faulted_telemetry_must_be_UNKNOWN")
   if gt.get("status")=="KNOWN":
    value=gt.get("value") or {}
    telemetry=inputs.get("temperature_telemetry_c")
    reference=inputs.get("healthy_reference_temperature_c")
    residual=value.get("thermal_model_residual_c")
    if telemetry is None or reference is None or not isinstance(residual,(int,float)):
     errors.append(f"{p}:n02_known_record_missing_residual_inputs")
    elif abs(residual-round(float(telemetry)-float(reference),4))>0.0002:
     errors.append(f"{p}:n02_residual_inconsistent_with_observations")
 if len(codes)>1: errors.append("mixed_topic_dataset_not_allowed")
 return {"status":"PASS" if not errors else "FAIL","records_checked":len(rows),"topic_codes":sorted(codes),"errors":errors,"human_annotation_used":False,"pseudo_labels_used":False,"training_authorized":False}
def generate_topic_dataset(topic_code,count=100,seed=89):
 rows=generate_topic_records(topic_code,count,seed)
 return {"records":rows,"manifest":build_manifest(rows),"validation":validate_topic_records(rows)}
