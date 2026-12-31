"""Topic-specific deterministic synthetic scenarios and automatic GT for PUI89."""
from __future__ import annotations
import hashlib, json, math, random
from typing import Any
GENERATOR_VERSION="0.7.5"
POLICY="pui89-no-human-label-no-pseudo-label-v1"
TOPIC_PRODUCTS={"C01":"Coconut Harvest AI","C02":"Coconut Harvest AI","S01":"PUI89 Sentinel","S02":"PUI89 Sentinel","H01":"AI HOME","H02":"AI HOME","N01":"AI NOMAD","N02":"AI NOMAD","V01":"PUI89 AI Global SUV","V02":"PUI89 AI Global SUV","M01":"AI Step-Through Scooter","M02":"AI Step-Through Scooter"}
def _r(v,n=5): return round(float(v),n)
def _scenario(c,r,context=None):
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
  context=context or {}
  occupant_count=r.choices((0,1,2,3),(0.38,0.40,0.17,0.05))[0]
  present=occupant_count>0
  pet_motion=r.random()<.22; moving_curtain=r.random()<.18
  # Heater state and small sensor offsets are shared within an episode/site-device
  # group to make grouped holdouts meaningful rather than one-row pseudo-groups.
  heater_active=context["heater_active"] if "heater_active" in context else r.random()<.20
  motion_bias=float(context.get("motion_sensor_bias",0.0))
  thermal_bias=float(context.get("thermal_sensor_bias",0.0))
  room_area=float(context.get("room_area_m2",24.0))
  mount_height=float(context.get("sensor_mount_height_m",2.1))
  wall_offset=float(context.get("sensor_wall_offset_m",.25))
  room_profile=str(context.get("room_layout_profile","rectangular"))
  geometry_gain=max(.65,min(1.25,1.15/math.sqrt(max(.25,room_area/24.0))))
  motionless_occupant=present and r.random()<.28; thermal_occlusion=present and r.random()<.24
  tof_detection_probability=max(.55,min(.96,.92-.04*(mount_height-2.1)-.10*(room_area/48.0)-(.18 if thermal_occlusion else 0.0)))
  tof_detected_count=sum(1 for _ in range(occupant_count) if r.random()<tof_detection_probability)
  # Anonymous 4x4 low-resolution range grid: each detected occupant creates
  # one or two adjacent range returns. Nearby people may merge at this resolution.
  tof_grid=[[None for _ in range(4)] for _ in range(4)]
  for _ in range(tof_detected_count):
   rr=r.randrange(4); cc=r.randrange(4)
   depth=max(.25,r.uniform(.35,2.2)+r.gauss(0,.035))
   tof_grid[rr][cc]=_r(depth,3)
   if r.random()<.55:
    neighbors=[(rr-1,cc),(rr+1,cc),(rr,cc-1),(rr,cc+1)]
    neighbors=[(nr,nc) for nr,nc in neighbors if 0<=nr<4 and 0<=nc<4]
    if neighbors:
     nr,nc=r.choice(neighbors)
     if tof_grid[nr][nc] is None:
      tof_grid[nr][nc]=_r(max(.25,depth+r.gauss(0,.025)),3)
  # Nuisance returns model pets/curtains without exposing their latent labels.
  if (pet_motion or moving_curtain) and r.random()<.08:
   rr=r.randrange(4); cc=r.randrange(4)
   if tof_grid[rr][cc] is None:
    tof_grid[rr][cc]=_r(r.uniform(.35,2.2),3)
  tof_fault=r.random()<.02
  if tof_fault:
   tof_grid=[[None for _ in range(4)] for _ in range(4)]
  tof_valid=sum(value is not None for row in tof_grid for value in row)
  tof_coverage=tof_valid/16.0
  motion_latent=(r.uniform(.02,.48)*(1.0+.18*max(0,occupant_count-1))) if present else r.uniform(0,.38)
  if pet_motion: motion_latent+=r.uniform(.12,.38)
  if moving_curtain: motion_latent+=r.uniform(.05,.28)
  if motionless_occupant: motion_latent*=r.uniform(.05,.35)
  thermal_latent=(r.uniform(.12,.72)*(1.0+.10*max(0,occupant_count-1))) if present else r.uniform(.08,.62)
  if heater_active: thermal_latent+=r.uniform(.08,.25)
  if thermal_occlusion: thermal_latent*=r.uniform(.35,.75)
  motion=_r(max(0.0,min(1.0,motion_latent*geometry_gain+motion_bias+r.gauss(0,.09))))
  thermal=_r(max(0.0,min(1.0,thermal_latent*geometry_gain+thermal_bias+r.gauss(0,.10))))
  door_event=r.random()<(.18 if present else .14)
  motion_fault=r.random()<.025; thermal_fault=r.random()<.025
  if motion_fault: motion=None
  if thermal_fault: thermal=None
  enough=not (motion_fault and thermal_fault and tof_fault)
  return (
   {"identity_features_required":False,"camera_in_private_zone":False,
    "room_layout_profile":room_profile,"room_area_m2":_r(room_area,3),
    "sensor_mount_height_m":_r(mount_height,3),"sensor_wall_offset_m":_r(wall_offset,3),
    "motion_energy_index":motion,"thermal_presence_index":thermal,"door_event":door_event,
    "tof_range_grid_m":tof_grid,"tof_range_grid_shape":[4,4],
    "tof_range_coverage_fraction":_r(tof_coverage,4),"tof_sensor_fault":tof_fault,
    "motion_sensor_fault":motion_fault,"thermal_sensor_fault":thermal_fault,
    "sensitive_action_visible":bool(r.getrandbits(1)),"raw_identity_data_collected":False},
   {"target":"identity_free_occupancy_state","value":("occupied" if present else "unoccupied") if enough else None,
    "status":"KNOWN" if enough else "UNKNOWN",
    "simulator_latent_truth_audit_only":{"occupancy_present":present,"occupancy_count":occupant_count,"pet_motion":pet_motion,
     "moving_curtain":moving_curtain,"heater_active":heater_active,
     "motionless_occupant":motionless_occupant,"thermal_occlusion":thermal_occlusion,
     "motion_sensor_bias_audit_only":_r(motion_bias,5),
     "thermal_sensor_bias_audit_only":_r(thermal_bias,5)},
    "source":"synthetic_grouped_episode_occupancy_geometry_with_identity_free_sensors_and_shared_site_device_confounders",
    "rule":"anonymous occupancy count 0-3 is simulator-only GT; model-visible ToF input is a noisy 4x4 range grid with connected-component count baseline; nearby occupants may merge, nuisance returns may create false components; no identity or biometric data; UNKNOWN only when all primary modalities fail"}
   )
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
  ambient=r.uniform(18,38); workload=r.uniform(18,55); battery=r.uniform(30,95)
  dt=2.0; steps=900; c_core=900.0; c_sink=2200.0
  # Freeze nominal healthy-model parameters across records; vary the
  # synthetic plant independently so residuals measure model mismatch rather
  # than revealing per-record simulator parameters. Values are assumptions,
  # not calibrated hardware parameters.
  nominal_r_core_sink=.17; nominal_r_sink_air=.75
  context=context or {}
  r_core_sink=float(context.get("r_core_sink",r.uniform(.12,.22)))
  r_sink_air=float(context.get("r_sink_air",r.uniform(.55,.95)))
  degradation=r.choice(("healthy","heatsink_resistance_increase","fan_efficiency_loss","airflow_obstruction"))
  severity=r.uniform(1.25,1.8) if degradation!="healthy" else 1.0
  if degradation=="heatsink_resistance_increase": r_core_sink*=severity
  fan_efficiency=(1.0/severity) if degradation=="fan_efficiency_loss" else 1.0
  airflow_factor=(1.0/severity) if degradation=="airflow_obstruction" else 1.0
  core=ambient+3.0; sink=ambient+1.5
  predicted_core=ambient+3.0; predicted_sink=ambient+1.5
  energy_wh=0.0; samples=[]
  for step in range(steps):
   command=min(1.0,max(0.0,(core-38.0)/24.0))
   nominal_rpm=500.0+3500.0*command
   fan_rpm=max(0.0,min(4200.0,nominal_rpm*fan_efficiency+r.gauss(0,18.0)))
   fan_current=.18+.00022*fan_rpm+r.gauss(0,.025)
   airflow=max(0.0,(fan_rpm/4200.0)*airflow_factor+r.gauss(0,.018))
   q_core_sink=(core-sink)/r_core_sink
   q_sink_air=(sink-ambient)*((1.0/r_sink_air)+2.2*airflow)
   core+=((workload-q_core_sink)/c_core)*dt
   sink+=((q_core_sink-q_sink_air)/c_sink)*dt
   # Independent nominal two-node predictor: healthy resistance and ideal
   # fan/airflow response, driven only by declared ambient/workload inputs.
   pred_command=min(1.0,max(0.0,(predicted_core-38.0)/24.0))
   pred_rpm=500.0+3500.0*pred_command
   pred_airflow=max(0.0,min(1.0,pred_rpm/4200.0))
   pred_q_core_sink=(predicted_core-predicted_sink)/nominal_r_core_sink
   pred_q_sink_air=(predicted_sink-ambient)*((1.0/nominal_r_sink_air)+2.2*pred_airflow)
   predicted_core+=((workload-pred_q_core_sink)/c_core)*dt
   predicted_sink+=((pred_q_core_sink-pred_q_sink_air)/c_sink)*dt
   energy_wh+=(12.0*fan_current)*dt/3600.0
   if step%30==0:
    samples.append((core+r.gauss(0,.22),sink+r.gauss(0,.18),
     fan_rpm+r.gauss(0,12),fan_current+r.gauss(0,.012),
     airflow+r.gauss(0,.012),predicted_core,predicted_sink))
  core_obs,sink_obs,rpm_obs,current_obs,airflow_obs,pred_core_obs,pred_sink_obs=samples[-1]
  core_fault=r.random()<.035; sink_fault=r.random()<.035; stale=r.random()<.035
  if core_fault: core_obs=None
  if sink_fault: sink_obs=None
  if stale and len(samples)>2: core_obs,sink_obs=samples[-3][0],samples[-3][1]
  enough=not core_fault and not sink_fault and not stale
  core_residual=(core_obs-pred_core_obs) if enough else None
  sink_residual=(sink_obs-pred_sink_obs) if enough else None
  residual_trace=[[_r(sample[0]-sample[5],4),_r(sample[1]-sample[6],4)] for sample in samples] if enough else None
  inputs={"ambient_temperature_c":_r(ambient,3),"workload_heat_w":_r(workload,3),
   "battery_state_pct":_r(battery,3),"core_temperature_telemetry_c":_r(core_obs,4) if core_obs is not None else None,
   "heatsink_temperature_telemetry_c":_r(sink_obs,4) if sink_obs is not None else None,
   "thermal_model_core_residual_c":_r(core_residual,4) if core_residual is not None else None,
   "thermal_model_heatsink_residual_c":_r(sink_residual,4) if sink_residual is not None else None,
   "thermal_model_residual_trace_c":residual_trace,
   "residual_model_revision":"nominal_two_node_rc_healthy_reference_v1",
   "fan_rpm":_r(rpm_obs,2),"fan_current_a":_r(current_obs,4),"airflow_proxy":_r(airflow_obs,4),
   "fan_command_fraction":_r(command,4),"fan_commanded_rpm":_r(nominal_rpm,2),
   "fan_speed_ratio":_r(rpm_obs/max(nominal_rpm,1.0),4),
   "airflow_to_fan_speed_ratio":_r(airflow_obs/max(rpm_obs/4200.0,.05),4),
   "core_heatsink_delta_c":_r(core_obs-sink_obs,4) if core_obs is not None and sink_obs is not None else None,
   "fan_energy_wh":_r(energy_wh,6),"temperature_sensor_fault":core_fault or sink_fault,
   "temperature_sensor_stale":stale,"simulation_step_s":dt,"simulation_steps":steps,
   "measurement_model":"two_node_core_heatsink_rc;nominal_model_residuals;fan_rpm_current_airflow_proxy_noisy;simulation_only"}
  gt={"target":"cooling_degradation_and_energy_aware_control",
   "value":{"degradation_state":degradation} if enough else None,
   "status":"KNOWN" if enough else "UNKNOWN",
   "source":"two_node_synthetic_thermal_rc_with_independent_nominal_healthy_model_residuals_and_actuator_fault_injection",
   "simulator_latent_truth_audit_only":{
    "ambient_temperature_c":_r(ambient,3),"workload_heat_w":_r(workload,3),
    "battery_state_pct":_r(battery,3),"r_core_sink_k_per_w":_r(r_core_sink,5),
    "r_sink_air_k_per_w":_r(r_sink_air,5),"fan_efficiency_factor":_r(fan_efficiency,5),
    "airflow_factor":_r(airflow_factor,5)
   },
   "rule":"model inputs include independently computed measured-minus-nominal-healthy-two-node-RC residuals; injected plant degradation does not alter nominal predictor parameters; residuals are observations, not ground truth; all model parameters are synthetic uncalibrated assumptions"}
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
  context=context or {}
  mass=float(context.get("mass_kg",r.uniform(35,75))); track=float(context.get("track_width_m",r.uniform(.42,.62)))
  com_height=float(context.get("com_height_m",r.uniform(.28,.52)))
  inertia=float(context.get("roll_inertia_kg_m2",r.uniform(2.5,6.5))); wheelbase=float(context.get("wheelbase_m",r.uniform(1.0,1.4)))
  scenario_mode=str(context.get("scenario_mode","randomized_exploratory"))
  mu=float(context.get("surface_friction",r.uniform(.25,.95)))
  # Keep operating speed and steering distributions identical across control modes.
  # Only the injected road excitation or sensor-integrity condition changes.
  speed=r.uniform(2.0,5.0); steering=r.uniform(-.005,.005)
  if scenario_mode=="nominal_stable":
   disturbance_scale=.05; fault="none"
  elif scenario_mode=="road_disturbance_only":
   disturbance_scale=r.uniform(.3,.7); fault="none"
  elif scenario_mode=="instability":
   disturbance_scale=r.uniform(10.0,12.0); fault="none"
  elif scenario_mode=="sensor_only_fault":
   disturbance_scale=.05; fault="imu_bias"
  elif scenario_mode=="sensor_dropout":
   disturbance_scale=.05; fault="wheel_speed_dropout"
  else:
   disturbance_scale=float(context.get("disturbance_scale",r.uniform(0,3.5)))
   fault=r.choice(("none","imu_bias","wheel_speed_dropout","friction_mismatch"))
  imu_bias=r.uniform(.06,.22) if fault=="imu_bias" else 0.0
  mu_est=min(1.0,mu+r.uniform(.12,.30)) if fault=="friction_mismatch" else max(.05,min(1.0,mu+r.gauss(0,.035)))
  dt=.02; steps=150; roll=0.0; roll_rate=0.0; samples=[]; latent_roll=[]; latent_roll_rate=[]
  friction_saturation_steps=0; requested_lateral_peak=0.0
  curvature=math.tan(steering)/wheelbase
  for step in range(steps):
   if scenario_mode=="instability" and step%9<6:
    disturbance=r.choice((-1.0,1.0))*r.uniform(10.0,disturbance_scale)
   elif step%9==0:
    disturbance=disturbance_scale*r.uniform(-1,1)
   else:
    disturbance=0.0
   requested_lateral_accel=speed*speed*curvature+disturbance
   friction_limit=mu*9.81
   actual_lateral_accel=max(-friction_limit,min(friction_limit,requested_lateral_accel))
   requested_lateral_peak=max(requested_lateral_peak,abs(requested_lateral_accel))
   if abs(requested_lateral_accel)>friction_limit+.35: friction_saturation_steps+=1
   # Simplified roll-moment balance: I*phi_ddot = m*h*a_y - m*g*h*sin(phi) - c*phi_dot.
   # Torque terms are N*m; division by kg*m^2 yields rad/s^2.
   damping_nms=1.35
   roll_torque=mass*com_height*actual_lateral_accel-mass*9.81*com_height*math.sin(roll)-damping_nms*roll_rate
   roll_accel=roll_torque/inertia
   roll_rate+=roll_accel*dt; roll+=roll_rate*dt
   yaw_rate=actual_lateral_accel/max(speed,.1)
   imu_roll=roll+r.gauss(0,.012); imu_roll_rate=roll_rate+imu_bias+r.gauss(0,.025)
   imu_yaw=yaw_rate+imu_bias+r.gauss(0,.025)
   front=speed+r.gauss(0,.035); rear=speed+r.gauss(0,.035)
   contact=max(0.0,mass*9.81+r.gauss(0,2.0))
   samples.append((imu_roll,imu_roll_rate,imu_yaw,front,rear,contact))
   latent_roll.append(roll); latent_roll_rate.append(roll_rate)
  unstable=(max(abs(v) for v in latent_roll)>.32
            or max(abs(v) for v in latent_roll_rate)>1.25
            or friction_saturation_steps>=5)
  imu_roll,imu_roll_rate,imu_yaw,front,rear,contact=samples[-1]
  # Episode-level summaries are computed from noisy sensor observations, not latent state.
  imu_roll_abs_peak=max(abs(sample[0]) for sample in samples)
  imu_roll_rate_abs_peak=max(abs(sample[1]) for sample in samples)
  imu_yaw_rate_abs_peak=max(abs(sample[2]) for sample in samples)
  imu_roll_rms=math.sqrt(sum(sample[0]*sample[0] for sample in samples)/len(samples))
  imu_roll_rate_rms=math.sqrt(sum(sample[1]*sample[1] for sample in samples)/len(samples))
  wheel_valid=fault!="wheel_speed_dropout"; enough=wheel_valid
  sample_time=_r((steps-1)*dt,5)
  front_time=_r(sample_time+r.uniform(-.008,.008),5)
  rear_time=_r(sample_time+r.uniform(-.008,.008),5)
  return (
   {"timestamped_imu_roll_rad":_r(imu_roll,5),"timestamped_imu_roll_rate_rad_s":_r(imu_roll_rate,5),
    "timestamped_imu_yaw_rate_rad_s":_r(imu_yaw,5),"imu_sample_timestamp_s":sample_time,
    "front_wheel_speed_mps":_r(front,4) if wheel_valid else None,
    "rear_wheel_speed_mps":_r(rear,4) if wheel_valid else None,
    "front_wheel_sample_timestamp_s":front_time,"rear_wheel_sample_timestamp_s":rear_time,
    "steering_angle_rad":_r(steering,5),"vehicle_speed_mps":_r(speed,4),
    "surface_friction_estimate":_r(mu_est,4),"contact_load_n":_r(contact,3),
    "imu_roll_abs_peak_rad":_r(imu_roll_abs_peak,5),
    "imu_roll_rate_abs_peak_rad_s":_r(imu_roll_rate_abs_peak,5),
    "imu_yaw_rate_abs_peak_rad_s":_r(imu_yaw_rate_abs_peak,5),
    "imu_roll_rms_rad":_r(imu_roll_rms,5),
    "imu_roll_rate_rms_rad_s":_r(imu_roll_rate_rms,5),
    "wheel_speed_valid":wheel_valid,"sample_period_s":dt,"episode_samples":steps},
   {"target":"two_wheel_stability_anomaly_under_sensor_faults",
    "value":{"stability_state":"unstable" if unstable else "stable",
     "roll_angle_peak_rad":_r(max(abs(v) for v in latent_roll),5),
     "roll_rate_peak_rad_s":_r(max(abs(v) for v in latent_roll_rate),5),
     "friction_saturation_steps":friction_saturation_steps,"fault_injected":fault} if enough else None,
    "status":"KNOWN" if enough else "UNKNOWN",
    "simulator_latent_truth_audit_only":{"mass_kg":_r(mass,4),"track_width_m":_r(track,4),
     "com_height_m":_r(com_height,4),"roll_inertia_kg_m2":_r(inertia,4),
     "wheelbase_m":_r(wheelbase,4),"speed_mps":_r(speed,4),
     "surface_friction":_r(mu,4),"steering_angle_rad":_r(steering,5),
     "requested_lateral_accel_peak_mps2":_r(requested_lateral_peak,4),
     "friction_saturation_steps":friction_saturation_steps,
     "scenario_mode":scenario_mode,"sensor_fault_mode":fault,
     "road_disturbance_scale_mps2":_r(disturbance_scale,4),
     "road_disturbance_only":scenario_mode=="road_disturbance_only"},
    "source":"latent_planar_cornering_and_roll_moment_balance_with_friction_limited_tire_force_and_injected_sensor_faults",
    "rule":"dimensionally consistent simplified roll-moment balance; front/rear wheel observations for a two-wheel scooter; simulator parameters and true friction are audit-only; UNKNOWN on wheel-speed dropout; synthetic simulation only, not a vehicle safety model"}
  )
 raise ValueError(f"unsupported topic: {c}")

def generate_topic_records(topic_code: str,count: int=100,seed: int=89) -> list[dict[str,Any]]:
 c=topic_code.upper()
 if c not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic code: {topic_code}")
 if not 1<=count<=100000: raise ValueError("count must be between 1 and 100000")
 rng=random.Random(seed); rows=[]; h01_group_contexts={}; h01_episode_contexts={}; n02_group_contexts={}; m02_group_contexts={}
 for i in range(count):
  context=None; group_fields={}
  if c=="H01":
   episode_index=i//5
   site_device_index=episode_index//5
   if site_device_index not in h01_group_contexts:
    h01_group_contexts[site_device_index]={
     "motion_sensor_bias":rng.uniform(-.025,.025),
     "thermal_sensor_bias":rng.uniform(-.035,.035),
     "room_area_m2":rng.uniform(12.0,48.0),
     "sensor_mount_height_m":rng.uniform(1.8,2.6),
     "sensor_wall_offset_m":rng.uniform(.1,.6),
     "room_layout_profile":rng.choice(("compact_rectangular","wide_rectangular","open_plan","offset_l_shape")),
    }
   if episode_index not in h01_episode_contexts:
    h01_episode_contexts[episode_index]={"heater_active":rng.random()<.20}
   context={**h01_group_contexts[site_device_index],**h01_episode_contexts[episode_index]}
   group_fields={
    "episode_id":f"H01-episode-{seed}-{episode_index:05d}",
    "room_layout_group_id":f"H01-room-layout-{seed}-{site_device_index:04d}",
    "site_device_group_id":f"H01-site-device-{seed}-{site_device_index:04d}",
    "site_id":f"H01-site-{seed}-{site_device_index:04d}",
    "device_id":f"H01-device-{seed}-{site_device_index:04d}",
   }
  if c=="N02":
   group_index=i//5
   if group_index not in n02_group_contexts:
    n02_group_contexts[group_index]={"r_core_sink":rng.uniform(.12,.22),"r_sink_air":rng.uniform(.55,.95)}
   context=n02_group_contexts[group_index]
   group_fields={"thermal_group_id":f"N02-thermal-group-{seed}-{group_index:05d}",
    "thermal_parameter_set_id":f"N02-parameter-set-{seed}-{group_index:05d}",
    "episode_id":f"N02-episode-{seed}-{i:06d}"}
  if c=="M02":
   group_index=i//5
   if group_index not in m02_group_contexts:
    m02_group_contexts[group_index]={"mass_kg":rng.uniform(35,75),"track_width_m":rng.uniform(.42,.62),
     "com_height_m":rng.uniform(.28,.52),"roll_inertia_kg_m2":rng.uniform(2.5,6.5),
     "wheelbase_m":rng.uniform(1.0,1.4),"surface_friction":rng.uniform(.25,.95),
     "disturbance_scale":rng.uniform(0,3.5)}
   scenario_modes=("nominal_stable","road_disturbance_only","instability","sensor_only_fault","sensor_dropout")
   context={**m02_group_contexts[group_index],"scenario_mode":scenario_modes[i%len(scenario_modes)]}
   group_fields={"dynamics_group_id":f"M02-dynamics-group-{seed}-{group_index:05d}",
    "vehicle_rider_parameter_set_id":f"M02-vehicle-rider-{seed}-{group_index:05d}",
    "road_condition_group_id":f"M02-road-condition-{seed}-{group_index:05d}",
    "episode_id":f"M02-episode-{seed}-{i:06d}"}
  inputs,gt=_scenario(c,rng,context)
  rows.append({"schema_version":1,"record_id":f"{c}-topic-v1-{seed}-{i:06d}","topic_code":c,"product":TOPIC_PRODUCTS[c],"scene_id":f"{c}-scene-{seed}-{i:06d}",**group_fields,"sample_index":i,"timestamp_s":_r(i*.1,3),"seed":seed,"data_class":"SYNTHETIC","generator_version":GENERATOR_VERSION,"inputs":inputs,"ground_truth":{**gt,"human_annotation":False,"manual_label_correction":False,"pseudo_label":False,"ai_prediction_used_as_ground_truth":False}})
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
    "thermal_model_residual_c","healthy_reference_temperature_c","healthy_thermal_resistance_k_per_w"},
   "V02":{"latent_hazard_score"},
   "M02":{"surface_friction_true","simulator_true_yaw_rate_rad_s","sensor_fault_injected","reference_yaw_rate_rad_s","yaw_residual_rad_s"}
  }
  if isinstance(row.get("inputs"),dict) and forbidden_by_topic.get(c,set()).intersection(row["inputs"]):
   errors.append(f"{p}:{c.lower()}_simulator_oracle_leakage")
  if c=="H01":
   for key in ("episode_id","site_device_group_id","site_id","device_id","room_layout_group_id"):
    if not isinstance(row.get(key),str) or not row[key]:
     errors.append(f"{p}:h01_missing_group_metadata:{key}")
  if c=="N02":
   for key in ("thermal_group_id","thermal_parameter_set_id","episode_id"):
    if not isinstance(row.get(key),str) or not row[key]: errors.append(f"{p}:n02_missing_group_metadata:{key}")
  if c=="M02":
   for key in ("dynamics_group_id","vehicle_rider_parameter_set_id","road_condition_group_id","episode_id"):
    if not isinstance(row.get(key),str) or not row[key]: errors.append(f"{p}:m02_missing_group_metadata:{key}")
  if c=="N02" and isinstance(row.get("inputs"),dict):
   inputs=row["inputs"]
   forbidden_n02={"simulator_thermal_resistance_k_per_w","cooling_degradation_injected","degradation_severity",
    "fan_efficiency_factor","airflow_factor","simulator_true_temperature_c","thermal_model_residual_c",
    "healthy_reference_temperature_c","healthy_thermal_resistance_k_per_w"}
   if forbidden_n02.intersection(inputs): errors.append(f"{p}:n02_simulator_oracle_leakage")
   if (inputs.get("temperature_sensor_fault") or inputs.get("temperature_sensor_stale")) and gt.get("status")!="UNKNOWN":
    errors.append(f"{p}:n02_faulted_telemetry_must_be_UNKNOWN")
   if gt.get("status")=="KNOWN":
    value=gt.get("value") or {}
    for key in ("core_temperature_telemetry_c","heatsink_temperature_telemetry_c",
                "thermal_model_core_residual_c","thermal_model_heatsink_residual_c",
                "fan_rpm","fan_current_a","airflow_proxy"):
     if not isinstance(inputs.get(key),(int,float)): errors.append(f"{p}:n02_missing_observable:{key}")
    if inputs.get("residual_model_revision")!="nominal_two_node_rc_healthy_reference_v1":
     errors.append(f"{p}:n02_residual_model_revision_missing")
    trace=inputs.get("thermal_model_residual_trace_c")
    if not isinstance(trace,list) or len(trace)!=30 or any(not isinstance(pair,list) or len(pair)!=2 or any(not isinstance(v,(int,float)) for v in pair) for pair in trace):
     errors.append(f"{p}:n02_residual_trace_must_have_30_numeric_pairs")
    if value.get("degradation_state") not in {"healthy","heatsink_resistance_increase","fan_efficiency_loss","airflow_obstruction"}:
     errors.append(f"{p}:n02_invalid_degradation_state")
   elif any(inputs.get(key) is not None for key in ("thermal_model_core_residual_c","thermal_model_heatsink_residual_c","thermal_model_residual_trace_c")):
    errors.append(f"{p}:n02_unknown_residual_must_be_null")
 if len(codes)>1: errors.append("mixed_topic_dataset_not_allowed")
 return {"status":"PASS" if not errors else "FAIL","records_checked":len(rows),"topic_codes":sorted(codes),"errors":errors,"human_annotation_used":False,"pseudo_labels_used":False,"training_authorized":False}
def generate_topic_dataset(topic_code,count=100,seed=89):
 rows=generate_topic_records(topic_code,count,seed)
 return {"records":rows,"manifest":build_manifest(rows),"validation":validate_topic_records(rows)}
