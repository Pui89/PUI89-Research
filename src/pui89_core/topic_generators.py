"""Topic-specific deterministic synthetic scenarios and automatic GT for PUI89."""
from __future__ import annotations
import hashlib, json, random, math
from typing import Any
GENERATOR_VERSION="1.0.1"
POLICY="pui89-no-human-label-no-pseudo-label-v1"
TOPIC_PRODUCTS={"C01":"Coconut Harvest AI","C02":"Coconut Harvest AI","S01":"PUI89 Sentinel","S02":"PUI89 Sentinel","H01":"AI HOME","H02":"AI HOME","N01":"AI NOMAD","N02":"AI NOMAD","V01":"PUI89 AI Global SUV","V02":"PUI89 AI Global SUV","M01":"AI Step-Through Scooter","M02":"AI Step-Through Scooter"}
H02_SENSOR_COVERAGE = {
 "water": ("water_leak", "humidity_event"),
 "smoke": ("smoke_event",),
 "temperature": ("smoke_event", "overheat_event", "electrical_overload_event"),
 "electrical": ("overheat_event", "electrical_overload_event"),
 "humidity": ("water_leak", "humidity_event"),
}
H02_HAZARD_FAMILIES = ("water_leak", "smoke_event", "overheat_event",
                       "electrical_overload_event", "humidity_event")
def _r(v,n=5): return round(float(v),n)
def _scenario(c,r):
 if c=="C01":
  h=r.uniform(0,360); s=r.uniform(.25,1); b=r.uniform(.2,1); t=r.random(); q=_r(h/360*.45+s*.30+b*.15+t*.10); known=min(abs(q-z) for z in (.25,.5,.75))>=.012
  return {"visible_hue_deg":_r(h,3),"saturation":_r(s),"brightness":_r(b),"surface_texture_index":_r(t),"appearance_score":q,"observable":True},{"target":"external_appearance_group","value":"appearance_group_"+str(1+sum(q>=z for z in (.25,.5,.75))) if known else None,"status":"KNOWN" if known else "UNKNOWN","source":"synthetic_material_parameters","rule":"four_bin_observable_appearance_score_v1; not biological maturity"}
 if c=="C02":
  z=_r(r.uniform(4.0,12.0),4)
  # Keep the synthetic target inside the common calibrated image frustum.
  x_limit=max(.1,(640.0-30.0)*z/800.0-.45)
  y_limit=max(.1,(360.0-30.0)*z/800.0)
  xyz=[_r(r.uniform(-x_limit,x_limit)),_r(r.uniform(-y_limit,y_limit)),z]
  fx=800.0; fy=800.0; cx=640.0; cy=360.0
  offsets=(-0.45,-0.15,0.15,0.45)
  occlusion_mask=[r.random()<.35 for _ in offsets]
  projected=[]; residual_sq=[]
  for view,occluded in enumerate(occlusion_mask):
   if not occluded:
    x_cam=xyz[0]-offsets[view]; z_cam=xyz[2]
    true_u=fx*x_cam/z_cam+cx; true_v=fy*xyz[1]/z_cam+cy
    du=r.gauss(0,.35); dv=r.gauss(0,.35)
    measured_u=_r(true_u+du,3); measured_v=_r(true_v+dv,3)
    projected.append({"view_id":view,"u_px":measured_u,"v_px":measured_v,"occluded":False})
    residual_sq.extend((du*du,dv*dv))
  views=len(projected)
  err=_r((sum(residual_sq)/len(residual_sq))**.5,4) if residual_sq else None
  visible=views>=2 and err is not None and err<=1.0
  d=_r(sum(v*v for v in xyz)**.5)
  return {"visible_views":views,"occlusion_mask":occlusion_mask,"projected_pixels":projected,"camera_intrinsics":{"fx_px":fx,"fy_px":fy,"cx_px":cx,"cy_px":cy},"camera_lateral_offsets_m":list(offsets),"camera_calibration_known":True,"target_geometry_known":True,"projection_noise_sigma_px":.35},{"target":"3d_harvest_target_localization","value":{"localization_valid":visible and err<=1.0,"range_m":d,"center_camera_m":xyz,"reprojection_error_px":err} if visible else None,"status":"KNOWN" if visible else "UNKNOWN","source":"known_3d_geometry_calibrated_pinhole_projection_and_injected_pixel_noise","rule":"target sampled inside common image frustum; four calibrated lateral views; per-pixel Gaussian observation noise sigma=0.35px; RMS residual calculated against known projected geometry; at least two visible views required; synthetic projection only"}
 if c=="S01":
  true_slope=r.uniform(0,45); true_rough=r.random(); true_step=r.uniform(0,.35)
  true_clear=r.uniform(0,.45); true_mu=r.uniform(.1,1.0)
  s=_r(true_slope+r.gauss(0,3.0),3)
  rough=_r(max(0.0,min(1.0,true_rough+r.gauss(0,.08))))
  step=_r(max(0.0,true_step+r.gauss(0,.025)),3)
  clear=_r(max(0.0,true_clear+r.gauss(0,.03)),3)
  mu=_r(max(.01,min(1.0,true_mu+r.gauss(0,.05))))
  known=r.random()>.04
  safe=true_slope<=25 and true_rough<=.55 and true_step<=.18 and true_clear>=.18 and true_mu>=.35
  reference={"slope_deg":true_slope,"roughness_index":true_rough,
   "step_height_m":true_step,"footprint_clearance_m":true_clear,
   "friction_coefficient":true_mu}
  return {"slope_deg":s,"roughness_index":rough,"step_height_m":step,
   "footprint_clearance_m":clear,"friction_coefficient":mu,
   "robot_config_id":"sentinel_quadruped_baseline_v1","geometry_known":known,
   "measurement_noise_model":"slope_sigma_3deg;roughness_sigma_0.08;step_sigma_0.025m;clearance_sigma_0.03m;friction_sigma_0.05"},{
   "target":"robot_specific_traversability","value":("traversable" if safe else "non_traversable") if known else None,
   "status":"KNOWN" if known else "UNKNOWN","source":"latent_terrain_mesh_geometry_and_noisy_robot_conditioned_measurements",
   "rule":"labels use latent terrain geometry and declared robot limits; model inputs are noisy observations; slope<=25deg;roughness<=0.55;step<=0.18m;clearance>=0.18m;friction>=0.35",
   "evaluation_reference":reference}
 if c=="S02":
  from .s02_vibration import generate_s02_episode
  sensor_fault=r.choice(("none","none","none","none","none","none","none","none","bias","drift","dropout","saturation"))
  episode=generate_s02_episode(seed=r.getrandbits(32),episode_index=0,sensor_fault=sensor_fault)
  inputs=dict(episode["inputs"])
  inputs["sample_rate_hz"]=episode["sample_rate_hz"]
  gt=dict(episode["ground_truth"])
  gt["scenario_context"]={"episode_family_id":episode["episode_family_id"],
                          "counterfactual_pair_id":episode["counterfactual_pair_id"]}
  return inputs,gt
 if c=="H01":
  sensitive=bool(r.getrandbits(1)); present=bool(r.getrandbits(1))
  background_motion=r.random(); thermal_reflection=r.random()
  pet_motion=r.random(); curtain_motion=r.random()
  # Identity-free channels include explicit nuisance sources to test false occupancy alarms.
  motion=_r(max(0.0,min(1.0,(.62 if present else .25)+.12*background_motion
                   +.20*pet_motion+.10*curtain_motion+r.uniform(-.25,.25))))
  thermal=_r(max(0.0,min(1.0,(.58 if present else .20)+.15*thermal_reflection
                    +.12*pet_motion+r.uniform(-.25,.25))))
  door_event=bool(present and r.random()<.25)
  return {"identity_features_required":False,"camera_in_private_zone":False,
   "motion_energy_index":motion,"thermal_presence_index":thermal,"door_event":door_event,
   "raw_identity_data_collected":False},{"target":"identity_free_occupancy_state","value":"occupied" if present else "unoccupied","status":"KNOWN","source":"synthetic_scene_occupancy_geometry_agent_presence_and_injected_nuisance_motion_thermal_reflection","rule":"occupancy label from simulator agent presence; motion and thermal channels include independent nuisance sources for pets, curtains, background movement and thermal reflections; nuisance factors remain simulator-only scenario context and are not model inputs; identity-free observations only; sensitive-region visibility is handled separately by privacy policy","scenario_context":{"background_motion_index":_r(background_motion),"thermal_reflection_index":_r(thermal_reflection),"pet_motion_index":_r(pet_motion),"curtain_motion_index":_r(curtain_motion),"sensitive_action_visible":sensitive}}
 if c=="H02":
  # Explicit synthetic coverage: each hazard family is observed by at least
  # two declared channels. The matrix is an assumption, not a hardware claim.
  latent={"water_leak":r.random()<.10,"smoke_event":r.random()<.08,
          "overheat_event":r.random()<.10,"electrical_overload_event":r.random()<.08,
          "humidity_event":r.random()<.10}
  hazard=any(latent.values())
  quality={name:_r(r.uniform(0,.09) if r.random()<.05 else r.uniform(.4,1.0),5) for name in H02_SENSOR_COVERAGE}
  sensor_age={name:_r(r.uniform(1000,1800) if r.random()<.05 else r.uniform(0,800),1) for name in quality}
  sensitivity={"water":.92,"smoke":.94,"temperature":.90,"electrical":.92,"humidity":.89}
  specificity={"water":.97,"smoke":.98,"temperature":.96,"electrical":.97,"humidity":.95}
  observed={}
  injected={}
  fault_truth={}
  health_score={}
  fault_estimate={}
  for name, covered_families in H02_SENSOR_COVERAGE.items():
   mode=r.choices(("none","false_positive","false_negative","stuck_positive","stuck_negative"),
                  weights=(.95,.015,.015,.01,.01),k=1)[0]
   injected[name]=mode
   truth=(mode!="none")
   fault_truth[name]=truth
   score=r.betavariate(2.0,5.0) if truth else r.betavariate(5.0,2.0)
   health_score[name]=_r(score,4)
   fault_estimate[name]=health_score[name]<.5
   channel_reports={}
   for family in covered_families:
    present=latent[family]
    if mode=="stuck_positive": flag=True
    elif mode=="stuck_negative": flag=False
    elif mode=="false_positive": flag=True if not present else (r.random()<sensitivity[name])
    elif mode=="false_negative": flag=False if present else (r.random()>=specificity[name])
    else:
     probability=sensitivity[name] if present else (1.0-specificity[name])
     flag=r.random()<probability
    channel_reports[family]=bool(flag)
   observed[name]=channel_reports
  usable=[name for name in H02_SENSOR_COVERAGE
          if not fault_estimate[name] and quality[name]>=.10 and sensor_age[name]<=1000]
  reports_by_family={
   family:[observed[name][family] for name in usable if family in H02_SENSOR_COVERAGE[name]]
   for family in H02_HAZARD_FAMILIES}
  usable_by_family={family:len(reports) for family,reports in reports_by_family.items()}
  conflict_by_family={family:len(set(reports))>1 for family,reports in reports_by_family.items()}
  conflict=any(conflict_by_family.values())
  positive_supported=any(len(reports)>=2 and all(reports) for reports in reports_by_family.values())
  all_negative=all(len(reports)>=2 and all(not flag for flag in reports)
                   for reports in reports_by_family.values())
  known=(not conflict) and (positive_supported or all_negative)
  value=("hazard_supported" if positive_supported else "no_hazard_supported") if known else None
  return {"sensor_quality":quality,"sensor_health_score":health_score,
   "sensor_fault":fault_estimate,"sensor_age_ms":sensor_age,
   "sensor_coverage":{k:list(v) for k,v in H02_SENSOR_COVERAGE.items()},
   "observed_hazard_flags":observed,"usable_sensor_count":len(usable),
   "usable_sensor_count_by_family":usable_by_family,
   "cross_sensor_conflict_by_family":conflict_by_family,
   "cross_sensor_conflict":conflict},{"target":"multimodal_home_hazard_evidence_state",
   "value":value,"status":"KNOWN" if known else "UNKNOWN",
   "source":"synthetic_sensor_specific_hazard_coverage_with_imperfect_health_diagnostics_and_injected_faults",
   "rule":"each hazard family has two declared observing channels; injected sensor faults affect only their channel and are GT-only; model-visible health scores have overlapping healthy/faulty distributions and sensor_fault is the score-threshold estimate; only channels with estimated healthy state, quality >=0.10 and age <=1000 ms are usable; contradictory reports for the same hazard family yield UNKNOWN; hazard is supported by at least two agreeing positive observers for any family; no-hazard is supported only when every family has at least two agreeing negative observers; otherwise UNKNOWN",
   "evaluation_reference":{"latent_hazard_present":hazard,"hazard_families":latent,
                           "sensor_fault_mode":injected,"sensor_fault_truth":fault_truth}}
 if c=="N01":
  event=r.choice(("pickup","set_down","tilt","impact","rolling","stationary")); payload=r.uniform(2,18)
  t0=r.uniform(0,2); sensor_offset=r.uniform(-.025,.025)
  ax=ay=az=0.0; omega=0.0; impulse=0.0; contact=False
  if event=="pickup":
   orientation=r.uniform(-55,-5); az=r.uniform(.4,3.2); omega=r.uniform(.1,2.0)
  elif event=="set_down":
   orientation=r.uniform(-20,20); az=r.uniform(-5,-.5); impulse=r.uniform(1,12); contact=True
  elif event=="impact":
   orientation=r.uniform(-35,35); ax=r.uniform(-3,3); ay=r.uniform(-3,3); az=r.uniform(-8,-1); impulse=r.uniform(4,20); contact=True
  elif event=="tilt":
   orientation=r.choice((-1,1))*r.uniform(15,80); omega=r.uniform(.6,3.8)
  elif event=="rolling":
   orientation=r.uniform(-20,20); ax=r.uniform(-1.2,1.2); ay=r.uniform(-1.2,1.2); omega=r.uniform(.05,1.2)
  else:
   orientation=r.uniform(-10,10); ax=r.uniform(-.25,.25); ay=r.uniform(-.25,.25); az=r.uniform(-.25,.25); omega=r.uniform(0,.25)
  # Sensor observations include overlapping noise and occasional channel invalidity.
  measured_payload=max(.1,payload+r.gauss(0,.35))
  measured_orientation=orientation+r.gauss(0,5.0)
  accel=[_r(ax+r.gauss(0,.35),4),_r(ay+r.gauss(0,.35),4),_r(az+r.gauss(0,.45),4)]
  measured_omega=max(0.0,omega+r.gauss(0,.18))
  measured_impulse=max(0.0,impulse+r.gauss(0,2.0)) if contact else max(0.0,min(6.0,r.gauss(0,2.0)))
  contact_valid=r.random()>.025; imu_valid=r.random()>.02
  measured_contact=(contact if contact_valid else bool(r.random()<.05))
  peak=(ax*ax+ay*ay+az*az)**.5+impulse/max(payload,1)
  known=contact_valid and imu_valid
  return {"event_timestamp_s":_r(t0,4),"sensor_timestamp_offset_s":_r(sensor_offset,5),
   "payload_mass_kg":_r(measured_payload,3),"orientation_pitch_deg":_r(measured_orientation,3),
   "imu_accel_xyz_mps2":accel,"imu_angular_speed_rad_s":_r(measured_omega,4),
   "contact_event":measured_contact,"contact_impulse_ns":_r(measured_impulse,4),
   "imu_valid":imu_valid,"contact_sensor_valid":contact_valid},{"target":"luggage_handling_event_reconstruction",
   "value":{"event_type":event,"event_time_s":_r(t0,4),"impact_exposure_index":_r(peak,4),"impact_event":contact} if known else None,
   "status":"KNOWN" if known else "UNKNOWN","source":"rigid_body_simulator_event_state_contact_impulse_and_noisy_inertial_measurements",
   "rule":"event-conditioned inertial response and contact impulse with overlapping class distributions, measurement noise and explicit sensor invalidity; UNKNOWN when IMU or contact sensor is invalid; impact exposure is not proof of damage"}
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
   # Healthy reference uses the commanded fan trajectory; degradation changes
   # observable fan-current, airflow and pressure signatures.
   command_rpm=0.0 if temp<48 else min(4200.0,900.0+(temp-48.0)*115.0)
   fan_rpm=command_rpm*fan_efficiency
   fan_current=(.12+.72*(command_rpm/4200.0)**2)*(severity if degradation=="fan_efficiency_loss" else 1.0)
   airflow=(fan_rpm/4200.0)*.65*airflow_factor
   pressure_drop=28.0+78.0*(1.0-airflow_factor)
   fan_power=12.0*fan_current
   fan_gain=(fan_rpm/4200.0)*.55*airflow_factor
   g_total=(1.0/rth)+fan_gain
   heat_out=max(0.0,(temp-ambient)*g_total)
   temp += ((workload-heat_out)/cth)*dt
   healthy_gain=(command_rpm/4200.0)*.55
   healthy_g=(1.0/baseline_rth)+healthy_gain
   healthy_heat_out=max(0.0,(healthy_ref_temp-ambient)*healthy_g)
   healthy_ref_temp += ((workload-healthy_heat_out)/cth)*dt
   measured=temp+r.uniform(-.18,.18)
   measured_current=max(0.0,fan_current+r.gauss(0,.025))
   measured_airflow=max(0.0,airflow+r.gauss(0,.025))
   measured_pressure=max(0.0,pressure_drop+r.gauss(0,3.0))
   samples.append((measured,fan_rpm,fan_power,temp,healthy_ref_temp,command_rpm,
                   measured_current,measured_airflow,measured_pressure))
  sensor_fault=r.random()<.08
  stale_sensor=r.random()<.05
  final_measured,fan_rpm,fan_power,true_temp,predicted_temp,command_rpm,fan_current,airflow,pressure_drop=samples[-1]
  if stale_sensor: final_measured=samples[-12][0]
  if sensor_fault: final_measured=None
  measured_residual=None if final_measured is None else _r(final_measured-predicted_temp,4)
  latent_residual=_r(true_temp-predicted_temp,4)
  enough=not sensor_fault and not stale_sensor
  detected=(measured_residual is not None and measured_residual>1.0)
  energy_wh=_r(sum(x[2] for x in samples)*dt/3600.0,6)
  # Only operationally observable/calibrated values enter inputs. The latent
  # temperature and latent residual are evaluation references, never model inputs.
  inputs={"ambient_temperature_c":_r(ambient,3),"workload_heat_w":_r(workload,3),
   "battery_state_pct":_r(battery,3),"thermal_capacitance_j_per_k":cth,
   "simulation_step_s":dt,"simulation_steps":steps,
   "healthy_reference_temperature_c":_r(predicted_temp,4),
   "healthy_thermal_resistance_k_per_w":_r(baseline_rth,4),
   "temperature_telemetry_c":_r(final_measured,4) if final_measured is not None else None,
   "fan_rpm":_r(fan_rpm,2),"fan_command_rpm":_r(command_rpm,2),
   "fan_command_pct":_r(100.0*command_rpm/4200.0,3),
   "fan_current_a":_r(fan_current,4),"airflow_estimate_lps":_r(airflow*10.0,4),
   "fan_pressure_drop_pa":_r(pressure_drop,3),
   "fan_power_w":_r(fan_power,4),"fan_energy_wh":energy_wh,
   "temperature_sensor_fault":sensor_fault,"temperature_sensor_stale":stale_sensor,
   "workload_control_policy":"fan_off_below_48c_variable_speed_above_48c_simulation_only"}
  gt={"target":"cooling_degradation_and_energy_aware_control",
   "value":{"degradation_state":degradation,"degradation_detectable_from_telemetry":detected,
    "thermal_model_residual_c":latent_residual,"fan_energy_wh":energy_wh,
    "thermal_limit_exceeded":true_temp>=75.0} if enough else None,
   "status":"KNOWN" if enough else "UNKNOWN",
   "source":"known_lumped_thermal_rc_simulator_parameters_state_and_injected_sensor_faults",
   "rule":"latent thermal residual is true simulator temperature minus healthy-reference RC temperature; measured residual is computed from noisy telemetry; injected degradation parameters and true simulator temperature are hidden from model inputs; stale_or_faulty_temperature_sensor_means_UNKNOWN; energy is integrated simulated fan power; thermal_limit_75C_is_a_simulator_threshold_not_a_product_safety_claim"}
  if enough:
   gt["evaluation_reference"]={"true_temperature_c":true_temp,"healthy_reference_temperature_c":predicted_temp,
                               "thermal_model_residual_c":true_temp-predicted_temp}
  return inputs,gt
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
  wheel_speed=None if not wheel_valid else speed+r.gauss(0,.035)
  residual_estimate=abs(observed_yaw-model_yaw) if imu_valid else None
  sensor_error=abs(observed_yaw-true_yaw)
  model_error=abs(model_yaw-true_yaw)
  latent_residual=max(sensor_error,model_error)
  known=imu_valid and wheel_valid
  anomaly=latent_residual>.25
  inputs={"speed_mps":_r(speed,3),"steering_fraction":_r(steer),
   "surface_friction_estimate":_r(mu_observed),"terrain_roughness_index":_r(terrain_roughness),
   "wheel_speed_mps":_r(wheel_speed,4) if wheel_speed is not None else None,
   "imu_yaw_rate_rad_s":_r(observed_yaw,4) if imu_valid else None,
   "reference_yaw_rate_rad_s":_r(model_yaw,4),
   "yaw_residual_estimate_rad_s":_r(residual_estimate,4) if residual_estimate is not None else None,
   "imu_valid":imu_valid,"wheel_speed_valid":wheel_valid,
   "yaw_model":"yaw_rate=v*steering*friction/0.32"}
  gt={"target":"two_wheel_stability_anomaly_under_sensor_faults",
   "value":{"anomaly":"detected" if anomaly else "not_detected",
    "yaw_residual_rad_s":_r(latent_residual,4),"fault_injected":fault} if known else None,
   "status":"KNOWN" if known else "UNKNOWN",
   "source":"latent_two_wheel_yaw_state_with_independent_imu_and_friction_model_error",
   "rule":"ground-truth yaw residual is max of IMU measurement error and friction-conditioned model error relative to latent true yaw; observable residual is an estimate only; UNKNOWN if wheel-speed or IMU channel unavailable; simplified dynamics only, not a vehicle safety model"}
  if known:
   gt["evaluation_reference"]={"true_yaw_rate_rad_s":true_yaw,"sensor_yaw_error_rad_s":sensor_error,
                               "friction_model_error_rad_s":model_error,"latent_yaw_residual_rad_s":latent_residual}
  return inputs,gt
 raise ValueError(f"unsupported topic: {c}")


def _qbin(value, low, high, bins=4):
 if not isinstance(value,(int,float)) or not math.isfinite(float(value)): return "NA"
 if high<=low or bins<2: raise ValueError("invalid scenario bin specification")
 return str(max(0,min(bins-1,int((float(value)-low)/(high-low)*bins))))

def _mean_numeric(values):
 numeric=[float(v) for v in values if isinstance(v,(int,float)) and math.isfinite(float(v))]
 return sum(numeric)/len(numeric) if numeric else None

def _scenario_group_id(topic, inputs, ground_truth):
 value=ground_truth.get("value")
 value=value if isinstance(value,dict) else {}
 context=ground_truth.get("scenario_context")
 context=context if isinstance(context,dict) else {}
 if topic=="C01":
  parts=[_qbin(inputs["visible_hue_deg"],0,360,8),_qbin(inputs["saturation"],0,1,4),
         _qbin(inputs["brightness"],0,1,4),_qbin(inputs["surface_texture_index"],0,1,4)]
 elif topic=="C02":
  mask="".join("1" if flag else "0" for flag in inputs["occlusion_mask"])
  pixels=inputs["projected_pixels"]
  parts=[mask,str(inputs["visible_views"]),_qbin(_mean_numeric([p["u_px"] for p in pixels]),0,1280,4),
         _qbin(_mean_numeric([p["v_px"] for p in pixels]),0,720,4),
         _qbin(_mean_numeric(inputs["camera_lateral_offsets_m"]),-0.5,0.5,4)]
 elif topic=="H01":
  parts=[_qbin(context["background_motion_index"],0,1,3),
         _qbin(context["thermal_reflection_index"],0,1,3),
         _qbin(context["pet_motion_index"],0,1,3),
         _qbin(context["curtain_motion_index"],0,1,3),
         _qbin(inputs["motion_energy_index"],0,1,2),
         _qbin(inputs["thermal_presence_index"],0,1,2),
         str(int(inputs["door_event"])),str(int(context["sensitive_action_visible"]))]
 elif topic=="H02":
  faults=inputs["sensor_fault"]
  parts=["".join("1" if faults[k] else "0" for k in sorted(faults)),
         str(inputs["usable_sensor_count"]),
         _qbin(max(inputs["sensor_age_ms"].values()),0,1800,6),
         _qbin(_mean_numeric(list(inputs["sensor_quality"].values())),0,1,4)]
 elif topic=="M01":
  parts=[_qbin(inputs["rider_view_water_depth_estimate_mm"],0,450,4),
         _qbin(inputs["water_current_estimate_mps"],0,2,4),
         _qbin(inputs["surface_visibility_estimate"],0,1,4),
         _qbin(inputs["road_edge_clearance_estimate_m"],.05,.8,4)]
 elif topic=="M02":
  parts=[_qbin(inputs["speed_mps"],0,15,4),_qbin(inputs["steering_fraction"],-.45,.45,4),
         _qbin(inputs["surface_friction_estimate"],.12,.9,4),
         _qbin(inputs["terrain_roughness_index"],0,1,4)]
 elif topic=="N01":
  accel=inputs["imu_accel_xyz_mps2"]
  magnitude=math.sqrt(sum(float(x)**2 for x in accel if isinstance(x,(int,float))))
  parts=[_qbin(inputs["payload_mass_kg"],2,18,6),
         _qbin(inputs["orientation_pitch_deg"],-80,80,6),_qbin(magnitude,0,10,6),
         _qbin(inputs["imu_angular_speed_rad_s"],0,4,6),
         _qbin(inputs["contact_impulse_ns"],0,20,6),str(int(inputs["contact_event"]))]
 elif topic=="N02":
  parts=[_qbin(inputs["ambient_temperature_c"],20,40,6),_qbin(inputs["workload_heat_w"],3,18,6),
         _qbin(inputs["battery_state_pct"],35,95,6),_qbin(inputs["fan_rpm"],0,4200,6),
         str(int(inputs["temperature_sensor_fault"])),str(int(inputs["temperature_sensor_stale"]))]
 elif topic=="S01":
  parts=[_qbin(inputs["slope_deg"],0,45,4),_qbin(inputs["roughness_index"],0,1,4),
         _qbin(inputs["step_height_m"],0,.35,4),_qbin(inputs["friction_coefficient"],.1,1,4)]
 elif topic=="S02":
  parts=[str(context["episode_family_id"])]
 elif topic=="V01":
  parts=[_qbin(inputs["hazard_distance_measurement_m"],5,120,4),
         _qbin(inputs["ego_speed_measurement_mps"],0,35,4),
         _qbin(inputs["water_depth_measurement_mm"],0,900,4),
         _qbin(inputs["road_friction_estimate"],.1,.9,4)]
 elif topic=="V02":
  quality=inputs["modality_quality"]; ages=inputs["sensor_timestamp_age_s"]
  parts=[str(inputs["usable_modality_count"]),
         _qbin(_mean_numeric(list(quality.values())),0,1,8),
         _qbin(max(ages.values()),0,.5,8),
         _qbin(inputs["estimate_spread"],0,.2,8)]
 else:
  raise ValueError(f"unsupported scenario-group topic: {topic}")
 digest=hashlib.sha256(json.dumps([topic,*parts],ensure_ascii=False,separators=(",",":")).encode()).hexdigest()[:16]
 return f"{topic}-scenario-{digest}"

def generate_topic_records(topic_code: str,count: int=100,seed: int=89) -> list[dict[str,Any]]:
 c=topic_code.upper()
 if c not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic code: {topic_code}")
 if not 1<=count<=100000: raise ValueError("count must be between 1 and 100000")
 rng=random.Random(seed); rows=[]
 for i in range(count):
  inputs,gt=_scenario(c,rng)
  group_id=_scenario_group_id(c,inputs,gt)
  rows.append({"schema_version":1,"record_id":f"{c}-topic-v1-{seed}-{i:06d}","topic_code":c,"product":TOPIC_PRODUCTS[c],"sequence_id":f"{c}-sample-seq-{seed}-{i:06d}","scenario_group_id":group_id,"sample_index":i,"timestamp_s":_r(i*.1,3),"seed":seed,"data_class":"SYNTHETIC","generator_version":GENERATOR_VERSION,"inputs":inputs,"ground_truth":{**gt,"human_annotation":False,"manual_label_correction":False,"pseudo_label":False,"ai_prediction_used_as_ground_truth":False}})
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
  required={"record_id","topic_code","product","sequence_id","scenario_group_id","sample_index","timestamp_s","seed","data_class","generator_version","inputs","ground_truth"}; missing=required-row.keys()
  if missing: errors.append(f"{p}:missing_fields:{','.join(sorted(missing))}"); continue
  c=row["topic_code"]; codes.add(c)
  if c not in TOPIC_PRODUCTS or row["product"]!=TOPIC_PRODUCTS.get(c): errors.append(f"{p}:topic_product_mismatch")
  if row["record_id"] in seen: errors.append(f"{p}:duplicate_record_id")
  if not isinstance(row.get("scenario_group_id"),str) or not row["scenario_group_id"].startswith(f"{c}-scenario-"):
   errors.append(f"{p}:invalid_scenario_group_id")
  seen.add(row["record_id"])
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
   "C02":{"target_center_camera_m","range_m","reprojection_error_px"},
   "S02":{"simulator_latent_truth_audit_only","gait_component_mps2","terrain_component_mps2",
    "robot_anomaly_component_mps2","sensor_noise_component_mps2","terrain_event_indices",
    "robot_fault_type","terrain_type","sensor_fault_injected"},
   "H02":{"simulator_hazard_state","latent_hazard_present","hazard_families","sensor_fault_truth","sensor_fault_mode"},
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
    evaluation_reference=gt.get("evaluation_reference") or {}
    true_temperature=evaluation_reference.get("true_temperature_c")
    reference_temperature=evaluation_reference.get("healthy_reference_temperature_c")
    residual=value.get("thermal_model_residual_c")
    telemetry=inputs.get("temperature_telemetry_c")
    observed_reference=inputs.get("healthy_reference_temperature_c")
    if (true_temperature is None or reference_temperature is None
        or not isinstance(residual,(int,float)) or telemetry is None or observed_reference is None):
     errors.append(f"{p}:n02_known_record_missing_residual_inputs")
    elif abs(float(residual)-round(float(true_temperature)-float(reference_temperature),4))>0.0002:
     errors.append(f"{p}:n02_latent_residual_inconsistent_with_simulator_reference")
    elif abs(round(float(telemetry)-float(observed_reference),4)-float(residual))>0.181:
     errors.append(f"{p}:n02_observed_residual_exceeds_declared_sensor_noise")
 if len(codes)>1: errors.append("mixed_topic_dataset_not_allowed")
 return {"status":"PASS" if not errors else "FAIL","records_checked":len(rows),"topic_codes":sorted(codes),"errors":errors,"human_annotation_used":False,"pseudo_labels_used":False,"training_authorized":False}
def generate_topic_dataset(topic_code,count=100,seed=89):
 rows=generate_topic_records(topic_code,count,seed)
 return {"records":rows,"manifest":build_manifest(rows),"validation":validate_topic_records(rows)}