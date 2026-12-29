"""Deterministic, dependency-free multimodal synthetic scenes for PUI89.

Produces RGB PPM frames, Wavefront OBJ geometry and topic-specific sensor traces.
These are procedural simulation artifacts, not physically validated sensor data.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
from pathlib import Path
from typing import Any

TOPIC_PRODUCTS = {
    "C01": "Coconut Harvest AI", "C02": "Coconut Harvest AI",
    "S01": "PUI89 Sentinel", "S02": "PUI89 Sentinel",
    "H01": "AI HOME", "H02": "AI HOME",
    "N01": "AI-Mobile-Assistant-Robot", "N02": "AI-Mobile-Assistant-Robot",
    "V01": "PUI89 AI Global SUV", "V02": "PUI89 AI Global SUV",
    "M01": "AI Step-Through Scooter", "M02": "AI Step-Through Scooter",
}
VERSION = "0.2.0"
LABEL_POLICY = {
    "human_annotation": False, "manual_label_correction": False,
    "ai_pseudo_labels": False, "ai_predictions_are_ground_truth": False,
    "unsupported_ground_truth": "UNKNOWN",
}

# Each profile declares its own sensor channels and units. Values are synthetic.
SENSOR_CHANNELS = {
    "C01": {"rgb_mean": "normalized_intensity", "surface_hue": "degree", "surface_reflectance": "ratio"},
    "C02": {"left_camera_u": "pixel", "right_camera_u": "pixel", "depth": "metre", "disparity": "pixel"},
    "S01": {"imu_accel_z": "m/s2", "foot_contact_count": "count", "terrain_slope": "degree"},
    "S02": {"imu_accel_z": "m/s2", "foot_contact_count": "count", "terrain_slope": "degree", "chassis_accel_x": "m/s2", "chassis_accel_y": "m/s2", "chassis_accel_z": "m/s2", "motor_current": "ampere"},
    "H01": {"pir_motion": "normalized_signal", "thermal_presence": "normalized_signal", "door_contact": "boolean"},
    "H02": {"water_leak": "boolean", "smoke": "normalized_signal", "temperature": "celsius", "current": "ampere", "humidity": "percent"},
    "N01": {"imu_accel_x": "m/s2", "imu_accel_y": "m/s2", "imu_accel_z": "m/s2", "angular_speed": "rad/s", "contact_impulse": "N s"},
    "N02": {"temperature": "celsius", "fan_rpm": "rpm", "fan_power": "watt", "battery_state": "percent"},
    "V01": {"camera_range": "metre", "radar_range": "metre", "wheel_speed": "m/s", "water_depth": "millimetre"},
    "V02": {"camera_risk": "ratio", "radar_risk": "ratio", "imu_yaw": "rad/s", "wheel_speed": "m/s", "timestamp_age": "second"},
    "M01": {"water_depth": "millimetre", "water_current": "m/s", "visibility": "ratio", "edge_clearance": "metre"},
    "M02": {"imu_yaw": "rad/s", "wheel_speed": "m/s", "steering": "ratio", "friction_estimate": "ratio"},
}

PALETTES = {
    "C01": (56, 126, 68), "C02": (174, 132, 67),
    "S01": (91, 108, 115), "S02": (78, 95, 112),
    "H01": (87, 145, 180), "H02": (174, 112, 73),
    "N01": (38, 84, 132), "N02": (68, 102, 146),
    "V01": (102, 116, 128), "V02": (72, 103, 137),
    "M01": (55, 126, 164), "M02": (105, 116, 128),
}

def _sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def _inside_circle(x: int, y: int, cx: int, cy: int, rx: int, ry: int) -> bool:
    return ((x-cx)/max(1,rx))**2 + ((y-cy)/max(1,ry))**2 <= 1.0

def _object_pixel(topic: str, x: int, y: int, cx: int, cy: int) -> bool:
    # Low-resolution topic-specific silhouettes; these are visualization proxies,
    # not photorealistic imagery or semantic segmentation ground truth.
    if topic == "C01":  # coconut appearance proxy
        return _inside_circle(x,y,cx,cy,10,9)
    if topic == "C02":  # calibrated multi-view target marker
        return abs(x-cx)<=2 or abs(y-cy)<=2 or _inside_circle(x,y,cx,cy,8,8)
    if topic == "S01":  # terrain rock
        return _inside_circle(x,y,cx,cy,12,8) and not (y<cy-6 and x<cx-5)
    if topic == "S02":  # vibration sensor / chassis block
        return abs(x-cx)<=10 and abs(y-cy)<=6 and ((y-cy)%3 != 0)
    if topic == "H01":  # doorway plus identity-free occupancy indicator
        return (abs(x-cx)<=8 and cy-10<=y<=cy+10) or _inside_circle(x,y,cx,cy-5,3,3)
    if topic == "H02":  # water droplet / hazard marker
        return _inside_circle(x,y,cx,cy+3,7,7) or (abs(x-cx)<=3 and cy-10<=y<cy+3)
    if topic == "N01":  # luggage case and handle
        return (abs(x-cx)<=9 and cy-7<=y<=cy+9) or (abs(y-(cy-10))<=1 and abs(x-cx)<=5)
    if topic == "N02":  # thermal electronics enclosure
        return abs(x-cx)<=10 and abs(y-cy)<=8 and ((y-cy)%4 != 0)
    if topic == "V01":  # vehicle side silhouette
        return (abs(x-cx)<=12 and cy-5<=y<=cy+4) or _inside_circle(x,y,cx-7,cy+5,4,4) or _inside_circle(x,y,cx+7,cy+5,4,4)
    if topic == "V02":  # road vehicle / lane scene
        return abs(x-cx)<=9 and cy-5<=y<=cy+7
    if topic == "M01":  # flood waterline and road edge marker
        return abs(y-cy)<=2 and cx-13<=x<=cx+13
    # M02: scooter profile with two wheels and a handlebar.
    return (_inside_circle(x,y,cx-7,cy+6,4,4) or _inside_circle(x,y,cx+8,cy+6,4,4)
            or (cx-7<=x<=cx+8 and cy<=y<=cy+2) or (cx+5<=x<=cx+7 and cy-8<=y<=cy))


def _frame_geometry(topic: str, frame: int, frames: int, scene: dict[str, Any]) -> tuple[int, int]:
    cx = int(22 + 105 * (frame / max(1, frames - 1)) + scene["motion_phase"] * 8) % 145
    cy = int(43 + scene["object_height"] * 24)
    return cx, cy

def _write_mask(path: Path, topic: str, frame: int, frames: int, scene: dict[str, Any]) -> dict[str, int]:
    w, h = 160, 120
    cx, cy = _frame_geometry(topic, frame, frames, scene)
    mask = bytearray()
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            foreground = _object_pixel(topic, x, y, cx, cy)
            mask.append(1 if foreground else 0)
            if foreground:
                xs.append(x)
                ys.append(y)
    path.write_bytes(f"P5\n{w} {h}\n255\n".encode("ascii") + mask)
    if not xs:
        return {"x_min": 0, "y_min": 0, "x_max": 0, "y_max": 0, "visible_pixels": 0}
    return {"x_min": min(xs), "y_min": min(ys), "x_max": max(xs), "y_max": max(ys),
            "visible_pixels": len(xs)}

def _write_depth(path: Path, topic: str, frame: int, frames: int, scene: dict[str, Any]) -> None:
    w, h = 160, 120
    cx, cy = _frame_geometry(topic, frame, frames, scene)
    object_depth = max(.1, float(scene["object_xyz_m"][2]))
    pixels = bytearray()
    for y in range(h):
        for x in range(w):
            d = object_depth if _object_pixel(topic, x, y, cx, cy) else 20.0
            pixels.append(max(1, min(254, int(round(d / 20.0 * 254)))))
    path.write_bytes(f"P5\n{w} {h}\n255\n".encode("ascii") + pixels)

def _write_ppm(path: Path, topic: str, frame: int, frames: int, scene: dict[str, Any]) -> None:
    # Procedural RGB renderer. Temporal motion is deterministic and topic-coded.
    w, h = 160, 120
    base = PALETTES[topic]
    shift = frame / max(1, frames - 1)
    obj_x = int(22 + 105 * shift + scene["motion_phase"] * 8) % 145
    obj_y = int(43 + scene["object_height"] * 24)
    pixels = bytearray()
    for y in range(h):
        for x in range(w):
            if y < 62:
                c = (min(255, 110 + y // 3), min(255, 155 + y // 4), min(255, 190 + y // 5))
            else:
                c = (max(0, base[0] - (y - 62) // 3), max(0, base[1] - (y - 62) // 3), max(0, base[2] - (y - 62) // 3))
            if _object_pixel(topic, x, y, obj_x, obj_y):
                c = base
            if topic in ("V01","V02") and y >= 62 and abs(x-80)<=1:
                c = (205,205,185) if (y//8)%2 == 0 else c
            if y == 61:
                c = (45, 55, 60)
            pixels.extend(c)
    path.write_bytes(f"P6\n{w} {h}\n255\n".encode("ascii") + pixels)

def _write_obj(path: Path, topic: str, scene: dict[str, Any]) -> None:
    """Write a topic-specific procedural mesh in metres (visual proxy only)."""
    verts: list[tuple[float, float, float]] = []
    faces: list[tuple[int, ...]] = []

    def box(cx: float, cy: float, cz: float, sx: float, sy: float, sz: float) -> None:
        n = len(verts)
        verts.extend([(cx-sx/2,cy-sy/2,cz-sz/2),(cx+sx/2,cy-sy/2,cz-sz/2),
                      (cx+sx/2,cy+sy/2,cz-sz/2),(cx-sx/2,cy+sy/2,cz-sz/2),
                      (cx-sx/2,cy-sy/2,cz+sz/2),(cx+sx/2,cy-sy/2,cz+sz/2),
                      (cx+sx/2,cy+sy/2,cz+sz/2),(cx-sx/2,cy+sy/2,cz+sz/2)])
        faces.extend([tuple(n+i for i in f) for f in
                      ((1,2,3,4),(5,8,7,6),(1,5,6,2),(2,6,7,3),(3,7,8,4),(4,8,5,1))])

    def ellipsoid(cx: float, cy: float, cz: float, rx: float, ry: float, rz: float,
                  rings: int = 6, segments: int = 12) -> None:
        n = len(verts)
        for j in range(rings + 1):
            phi = math.pi * j / rings
            for i in range(segments):
                theta = 2 * math.pi * i / segments
                verts.append((cx + rx*math.sin(phi)*math.cos(theta),
                              cy + ry*math.cos(phi),
                              cz + rz*math.sin(phi)*math.sin(theta)))
        for j in range(rings):
            for i in range(segments):
                a = n + j*segments + i
                b = n + j*segments + (i+1)%segments
                c = n + (j+1)*segments + (i+1)%segments
                d = n + (j+1)*segments + i
                faces.append((a+1,b+1,c+1,d+1))

    def cylinder_y(cx: float, cy: float, cz: float, radius: float, width: float,
                   segments: int = 12) -> None:
        n = len(verts)
        for yy in (cy-width/2, cy+width/2):
            for i in range(segments):
                a = 2*math.pi*i/segments
                verts.append((cx+radius*math.cos(a), yy, cz+radius*math.sin(a)))
        for i in range(segments):
            j = (i+1)%segments
            faces.append((n+i+1,n+j+1,n+segments+j+1,n+segments+i+1))
        faces.append(tuple(n+i+1 for i in range(segments)))
        faces.append(tuple(n+segments+i+1 for i in reversed(range(segments))))

    x, y, z = map(float, scene["object_xyz_m"])
    sx, sy, sz = map(float, scene["object_size_m"])
    # Ground reference plane. Topic objects are built from distinct primitives.
    box(0.0, -0.025, 0.0, 4.0, 0.05, 4.0)
    if topic == "C01":
        ellipsoid(x, y+sy/2, z, sx/2, sy/2, sz/2)  # coconut
    elif topic == "C02":
        ellipsoid(x, y+sy/2, z, sx/3, sy/3, sz/3)  # localization target
        box(x-0.45, y+0.65, z, 0.08, 1.3, 0.08)  # left camera mast
        box(x+0.45, y+0.65, z, 0.08, 1.3, 0.08)  # right camera mast
    elif topic == "S01":
        ellipsoid(x, y+sy/3, z, sx/2, sy/3, sz/2, rings=4, segments=9)  # rock
    elif topic == "S02":
        box(x, y+sy/2, z, sx, sy*0.35, sz)  # robot chassis
        for wx in (-sx*0.38, sx*0.38):
            for wz in (-sz*0.38, sz*0.38):
                cylinder_y(x+wx, y+0.12, z+wz, 0.13, 0.08)  # suspension wheels
    elif topic == "H01":
        box(x-sx/2, y+1.0, z, 0.08, 2.0, 0.12)
        box(x+sx/2, y+1.0, z, 0.08, 2.0, 0.12)
        box(x, y+2.0, z, sx+0.16, 0.08, 0.12)  # doorway frame
        ellipsoid(x, y+0.85, z+0.2, 0.16, 0.35, 0.12)  # anonymous occupancy proxy
    elif topic == "H02":
        ellipsoid(x, y+sy/2, z, sx*0.35, sy*0.55, sz*0.35)  # droplet
        box(x, y+0.015, z, sx*1.8, 0.03, sz*1.8)  # shallow puddle plane
    elif topic == "N01":
        box(x, y+sy/2, z, sx, sy, sz)  # luggage shell
        box(x, y+sy+0.18, z, sx*0.42, 0.06, 0.06)  # handle grip
        box(x-sx*0.18, y+sy+0.09, z, 0.05, 0.18, 0.05)
        box(x+sx*0.18, y+sy+0.09, z, 0.05, 0.18, 0.05)
    elif topic == "N02":
        box(x, y+sy/2, z, sx, sy, sz)  # thermal electronics enclosure
        cylinder_y(x, y+sy/2, z+sz/2+0.02, min(sx,sy)*0.22, 0.04)  # fan rotor proxy
    elif topic == "V01":
        box(x, y+sy*0.45, z, sx*1.5, sy*0.55, sz)  # SUV body
        box(x, y+sy*0.82, z-sz*0.08, sx*0.78, sy*0.42, sz*0.72)  # cabin
        for wx in (-sx*0.48, sx*0.48):
            for wz in (-sz*0.42, sz*0.42):
                cylinder_y(x+wx, y+0.16, z+wz, 0.22, 0.12)
    elif topic == "V02":
        box(x, y+0.015, z, 3.2, 0.03, 4.0)  # road surface
        for lane_x in (-0.55, 0.55):
            for lane_z in (-1.2, 0.0, 1.2):
                box(x+lane_x, y+0.04, z+lane_z, 0.035, 0.02, 0.45)
        box(x, y+0.35, z+0.6, 0.8, 0.55, 1.3)  # detected vehicle proxy
    elif topic == "M01":
        box(x, y+0.01, z, 3.0, 0.02, 4.0)  # road/flood plane
        box(x+1.25, y+0.12, z, 0.08, 0.24, 4.0)  # road edge marker
        box(x, y+0.06, z, 2.6, 0.08, 1.0)  # water-depth slab proxy
    else:  # M02 scooter
        cylinder_y(x-0.42, y+0.22, z, 0.22, 0.10)
        cylinder_y(x+0.42, y+0.22, z, 0.22, 0.10)
        box(x, y+0.43, z, 0.92, 0.10, 0.12)  # step-through frame
        box(x+0.28, y+0.78, z, 0.07, 0.72, 0.07)  # steering stem
        box(x+0.28, y+1.15, z, 0.52, 0.05, 0.06)  # handlebar

    lines = ["# PUI89 topic-specific procedural geometry; metres; synthetic proxy only",
             f"o {topic}_scene"]
    lines += [f"v {a:.6f} {b:.6f} {c:.6f}" for a,b,c in verts]
    lines += ["f " + " ".join(map(str, face)) for face in faces]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


SENSOR_MODEL_METADATA = {
    "C01": {"model": "appearance_reflectance_proxy", "equations": ["I=clamp(I0+epsilon_I,0,1)", "hue=(87*latent_state+epsilon_h) mod 360"], "calibrated": False},
    "C02": {"model": "pinhole_stereo_proxy", "equations": ["disparity=focal_baseline/depth", "depth=focal_baseline/disparity+epsilon_z"], "calibrated": False},
    "S01": {"model": "terrain_contact_imu_proxy", "equations": ["a_z=g+A*sin(2*pi*f*t)+epsilon_a", "slope=30*latent_state+epsilon_s"], "calibrated": False},
    "S02": {"model": "chassis_vibration_current_proxy", "equations": ["a_axis=A_axis*sin(2*pi*f*t)+epsilon_a", "current=I_idle+k*latent_state+epsilon_I"], "calibrated": False},
    "H01": {"model": "identity_free_presence_event_proxy", "equations": ["pir=clamp(latent_state+epsilon,0,1)", "thermal=clamp(0.9*latent_state+epsilon,0,1)"], "calibrated": False},
    "H02": {"model": "environment_hazard_proxy", "equations": ["temperature=22+38*latent_state+epsilon_T", "humidity=35+55*latent_state+epsilon_H", "leak=(latent_state>0.8)"], "calibrated": False},
    "N01": {"model": "luggage_impact_imu_proxy", "equations": ["a_z=g+3*latent_state+epsilon_a", "impulse=8*latent_state at impact frame"], "calibrated": False},
    "N02": {"model": "lumped_thermal_fan_proxy", "equations": ["T=T0+25*latent_state+0.2*t_index+epsilon_T", "rpm=max(0,(T-40)*110)", "P=max(0,(T-40)*0.04)"], "calibrated": False},
    "V01": {"model": "vehicle_range_wading_proxy", "equations": ["range=z+epsilon_r", "water_depth=350*latent_state+epsilon_w"], "calibrated": False},
    "V02": {"model": "multisensor_risk_timing_proxy", "equations": ["risk=clamp(latent_state+epsilon_r,0,1)", "timestamp_age=0.003*frame_index"], "calibrated": False},
    "M01": {"model": "scooter_flood_visibility_proxy", "equations": ["water_depth=300*latent_state+epsilon_w", "visibility=clamp(1-0.5*latent_state+epsilon_v,0,1)"], "calibrated": False},
    "M02": {"model": "scooter_dynamics_friction_proxy", "equations": ["yaw=0.2*latent_state+epsilon_y", "friction=max(0.05,1-0.6*latent_state+epsilon_mu)"], "calibrated": False},
}


def _sensor_trace(topic: str, rng: random.Random, scene: dict[str, Any], frames: int) -> list[dict[str, Any]]:
    """Generate deterministic equation-driven traces; profiles are illustrative and uncalibrated."""
    rows = []
    latent = float(scene["latent_state"])
    dt = 0.1
    distance = max(0.1, float(scene["object_xyz_m"][2]))
    focal_baseline_px_m = 24.0
    ambient_c = 25.0
    thermal_capacity = 18.0
    thermal_conductance = 0.8
    temperature_c = 28.0 + latent * 8.0
    battery = 90.0
    for i in range(frames):
        t = i * dt
        noise = lambda sigma: rng.gauss(0.0, sigma)
        phase = 2.0 * math.pi
        if topic == "C01":
            illumination = 0.55 + 0.08 * math.sin(phase * 0.5 * t)
            v = {"rgb_mean": round(max(0.0, min(1.0, illumination + noise(0.015))), 5),
                 "surface_hue": round((latent * 87.0 + 8.0 * math.sin(phase * 0.2 * t) + noise(1.0)) % 360.0, 4),
                 "surface_reflectance": round(max(0.0, min(1.0, 0.35 + 0.25 * latent + noise(0.015))), 5)}
        elif topic == "C02":
            true_disparity = focal_baseline_px_m / distance
            measured_disparity = max(0.05, true_disparity + noise(0.03))
            measured_depth = focal_baseline_px_m / measured_disparity
            left_u = 80.0 + 1.5 * math.sin(phase * 0.25 * t) + noise(0.08)
            v = {"left_camera_u": round(left_u, 3),
                 "right_camera_u": round(left_u - measured_disparity, 3),
                 "depth": round(measured_depth, 4), "disparity": round(measured_disparity, 4)}
        elif topic in ("S01", "S02"):
            freq = 2.0 if topic == "S01" else 18.0
            angular = phase * freq
            amplitude = 0.25 + 0.9 * latent
            vertical = 9.81 + amplitude * math.sin(angular * t) + noise(0.025)
            contacts = int(max(0, min(4, round(4.0 * (1.0 - latent) + 0.5 * math.sin(angular * t)))))
            slope = max(0.0, min(45.0, 5.0 + 35.0 * latent + 2.0 * math.sin(phase * 0.3 * t)))
            v = {"imu_accel_z": round(vertical, 5), "foot_contact_count": contacts,
                 "terrain_slope": round(slope + noise(0.15), 4)}
            if topic == "S02":
                v.update({"chassis_accel_x": round(amplitude * 0.65 * math.sin(angular*t) + noise(0.02), 5),
                          "chassis_accel_y": round(amplitude * 0.45 * math.cos(angular*t) + noise(0.02), 5),
                          "chassis_accel_z": round(vertical + amplitude * 0.2 * math.sin(angular*t) + noise(0.02), 5),
                          "motor_current": round(1.5 + 2.5 * latent + 0.15 * abs(math.sin(angular*t)) + noise(0.025), 4)})
        elif topic == "H01":
            occupancy = 1.0 if latent > 0.55 and (i % max(2, frames // 2 + 1)) != frames - 1 else 0.0
            v = {"pir_motion": round(max(0.0, min(1.0, occupancy + noise(0.015))), 5),
                 "thermal_presence": round(max(0.0, min(1.0, 0.9 * occupancy + noise(0.02))), 5),
                 "door_contact": bool(i == 0 and latent > 0.5)}
        elif topic == "H02":
            leak = latent > 0.8
            temperature = 22.0 + 12.0 * latent + 0.3 * math.sin(phase * 0.1 * t)
            humidity = 35.0 + 55.0 * latent + (5.0 if leak else 0.0)
            v = {"water_leak": leak, "smoke": round(max(0.0, min(1.0, 0.05 + 0.65 * latent + noise(0.01))), 5),
                 "temperature": round(temperature + noise(0.08), 3),
                 "current": round(0.5 + 4.0 * latent + (1.5 if leak else 0.0) + noise(0.03), 3),
                 "humidity": round(max(0.0, min(100.0, humidity + noise(0.2))), 3)}
        elif topic == "N01":
            impact_center = (frames - 1) / 2.0
            pulse = math.exp(-0.5 * ((i - impact_center) / 0.65) ** 2)
            impulse = 8.0 * latent * pulse
            v = {"imu_accel_x": round(noise(0.025), 5), "imu_accel_y": round(noise(0.025), 5),
                 "imu_accel_z": round(9.81 + impulse / max(dt, 0.01) * 0.08 + noise(0.04), 5),
                 "angular_speed": round(0.08 + 0.65 * latent * pulse + noise(0.008), 5),
                 "contact_impulse": round(max(0.0, impulse + noise(0.005)), 5)}
        elif topic == "N02":
            heat_power_w = 1.5 + 5.0 * latent
            fan_on = temperature_c >= 38.0
            fan_rpm = max(0.0, (temperature_c - 36.0) * 95.0) if fan_on else 0.0
            fan_power_w = 0.0 if fan_rpm == 0.0 else 0.8 + fan_rpm * 0.0008
            v = {"temperature": round(temperature_c + noise(0.035), 3),
                 "fan_rpm": round(fan_rpm, 2), "fan_power": round(fan_power_w, 4),
                 "battery_state": round(max(0.0, battery), 3)}
            # Explicit-Euler lumped thermal balance; illustrative coefficients only.
            cooling_w = thermal_conductance * (temperature_c - ambient_c)
            temperature_c += dt * (heat_power_w - cooling_w) / thermal_capacity
            battery = max(0.0, battery - dt * (0.002 + fan_power_w * 0.00002))
        elif topic == "V01":
            water_mm = max(0.0, min(700.0, latent * 420.0 + 12.0 * math.sin(phase * 0.2 * t)))
            speed = max(0.0, 8.0 - water_mm / 180.0)
            v = {"camera_range": round(max(0.1, distance + noise(0.035)), 4),
                 "radar_range": round(max(0.1, distance + noise(0.02)), 4),
                 "wheel_speed": round(speed + noise(0.025), 4), "water_depth": round(water_mm, 2)}
        elif topic == "V02":
            risk_base = max(0.0, min(1.0, latent + 0.08 * math.sin(phase * 0.2 * t)))
            v = {"camera_risk": round(max(0.0, min(1.0, risk_base + noise(0.012))), 5),
                 "radar_risk": round(max(0.0, min(1.0, risk_base + noise(0.008))), 5),
                 "imu_yaw": round(0.03 + 0.18 * latent * math.sin(phase * 0.4 * t) + noise(0.004), 5),
                 "wheel_speed": round(max(0.0, 12.0 * (1.0 - 0.35 * risk_base) + noise(0.025)), 4),
                 "timestamp_age": round(i * dt, 5)}
        elif topic == "M01":
            water_mm = max(0.0, min(300.0, latent * 280.0 + 8.0 * math.sin(phase * 0.15 * t)))
            current = 0.15 + water_mm / 300.0 * 0.75
            v = {"water_depth": round(water_mm, 2), "water_current": round(current + noise(0.008), 4),
                 "visibility": round(max(0.0, min(1.0, 1.0 - water_mm / 600.0 + noise(0.008))), 5),
                 "edge_clearance": round(max(0.05, 0.6 - water_mm / 1500.0 + noise(0.004)), 4)}
        else:  # M02 scooter dynamics / friction proxy
            steering = 0.25 * math.sin(phase * 0.35 * t) + noise(0.004)
            speed = max(0.0, 6.0 - 1.2 * latent + noise(0.02))
            friction = max(0.05, min(1.0, 1.0 - 0.65 * latent))
            yaw = speed * steering * 0.12 / max(0.2, 0.35 + friction)
            v = {"imu_yaw": round(yaw + noise(0.003), 5), "wheel_speed": round(speed, 4),
                 "steering": round(max(-1.0, min(1.0, steering)), 5),
                 "friction_estimate": round(max(0.05, min(1.0, friction + noise(0.006))), 5)}
        rows.append({"timestamp_s": round(t, 3), "topic_code": topic, "sample_interval_s": dt,
                     "model_profile": SENSOR_MODEL_METADATA[topic]["model"],
                     "channels": v, "channel_units": SENSOR_CHANNELS[topic]})
    return rows

def generate_topic_scene(topic: str, count: int, seed: int, output_dir: Path,
                         frames_per_scene: int = 4, encode_video: bool = False) -> dict[str, Any]:
    topic = topic.upper()
    if topic not in TOPIC_PRODUCTS:
        raise ValueError(f"unsupported topic: {topic}")
    if count < 1 or frames_per_scene < 2 or frames_per_scene > 120:
        raise ValueError("count >=1 and frames_per_scene 2..120 required")
    root = output_dir / topic
    root.mkdir(parents=True, exist_ok=False)
    artifacts = []
    for index in range(count):
        scene_seed = seed + index * 1009
        srng = random.Random(scene_seed)
        latent = srng.random()
        scene_id = f"{topic}-scene-{seed}-{index:05d}"
        scene = {
            "scene_id": scene_id, "topic_code": topic, "owner_product": TOPIC_PRODUCTS[topic],
            "latent_state": round(latent, 8),
            "object_xyz_m": [round(srng.uniform(-1,1),4), 0.0, round(srng.uniform(2,12),4)],
            "object_size_m": [round(srng.uniform(.2,1.2),4), round(srng.uniform(.3,1.8),4), round(srng.uniform(.2,1.2),4)],
            "object_height": round(srng.random(),5), "motion_phase": round(srng.random(),5),
            "ground_truth_source": "procedural_scene_state_and_declared_geometry",
            "ground_truth_status": "KNOWN",
            "geometry_profile": {"model": topic, "units": "metre", "status": "PROCEDURAL_PROXY_NOT_PHYSICALLY_VALIDATED"},
            "sensor_model": SENSOR_MODEL_METADATA[topic],
        }
        scene_dir = root / scene_id
        scene_dir.mkdir()
        frame_paths, mask_paths, depth_paths, frame_ground_truth = [], [], [], []
        for frame in range(frames_per_scene):
            p = scene_dir / f"frame_{frame:04d}.ppm"
            m = scene_dir / f"mask_{frame:04d}.pgm"
            d = scene_dir / f"depth_{frame:04d}.pgm"
            _write_ppm(p, topic, frame, frames_per_scene, scene)
            bbox = _write_mask(m, topic, frame, frames_per_scene, scene)
            _write_depth(d, topic, frame, frames_per_scene, scene)
            frame_paths.append(p.relative_to(output_dir).as_posix())
            mask_paths.append(m.relative_to(output_dir).as_posix())
            depth_paths.append(d.relative_to(output_dir).as_posix())
            frame_ground_truth.append({"frame_index": frame, "semantic_class_id": 1,
                "semantic_class_name": f"{topic}_procedural_object", "bbox_xyxy": bbox,
                "depth_m": round(float(scene["object_xyz_m"][2]), 4),
                "source": "procedural_silhouette_function_and_scene_geometry",
                "status": "KNOWN" if bbox["visible_pixels"] else "UNKNOWN"})
        mesh = scene_dir / "scene.obj"
        _write_obj(mesh, topic, scene)
        sensors = scene_dir / "sensors.jsonl"
        trace = _sensor_trace(topic, random.Random(scene_seed ^ 0x89A5), scene, frames_per_scene)
        sensors.write_text("".join(json.dumps(x, sort_keys=True, allow_nan=False)+"\n" for x in trace), encoding="utf-8")
        video = {"status": "FRAME_SEQUENCE_ONLY_NOT_ENCODED", "frames": frame_paths}
        if encode_video:
            # Optional ffmpeg path; deterministic source frames are retained.
            import shutil, subprocess
            ffmpeg = shutil.which("ffmpeg")
            if ffmpeg:
                target = scene_dir / "sequence.mp4"
                proc = subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", "10",
                    "-i", str(scene_dir / "frame_%04d.ppm"), "-pix_fmt", "yuv420p", str(target)],
                    capture_output=True, text=True, check=False)
                if proc.returncode == 0:
                    video = {"status": "ENCODED_WITH_LOCAL_FFMPEG", "path": target.relative_to(output_dir).as_posix()}
                else:
                    video = {"status": "ENCODING_FAILED", "error": proc.stderr[-1000:], "frames": frame_paths}
            else:
                video = {"status": "FFMPEG_NOT_AVAILABLE", "frames": frame_paths}
        artifacts.append({
            "scene_id": scene_id, "owner_product": TOPIC_PRODUCTS[topic],
            "topic_code": topic, "scene_state": scene, "sensor_model": SENSOR_MODEL_METADATA[topic], "frames": frame_paths,
            "segmentation_masks": mask_paths, "depth_maps": depth_paths,
            "frame_ground_truth": frame_ground_truth,
            "mesh": mesh.relative_to(output_dir).as_posix(),
            "sensor_trace": sensors.relative_to(output_dir).as_posix(),
            "video": video,
        })
    return {"topic_code": topic, "owner_product": TOPIC_PRODUCTS[topic],
            "scene_count": count, "frames_per_scene": frames_per_scene,
            "sensor_channels": SENSOR_CHANNELS[topic], "sensor_model": SENSOR_MODEL_METADATA[topic], "scenes": artifacts}

def generate_portfolio(output_dir: Path, count: int = 2, seed: int = 8901,
                       workers: int = 12, frames_per_scene: int = 4,
                       encode_video: bool = False) -> dict[str, Any]:
    from concurrent.futures import ProcessPoolExecutor
    if not 1 <= workers <= 12:
        raise ValueError("workers must be 1..12")
    output_dir = Path(output_dir)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"output directory must be empty: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    tasks = [(topic, count, seed+i*100003, output_dir, frames_per_scene, encode_video)
             for i, topic in enumerate(TOPIC_PRODUCTS)]
    if workers == 1:
        results = [_worker(task) for task in tasks]
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(_worker, tasks))
    topics = {r["topic_code"]: r for r in results}
    product_evidence = {}
    for product in dict.fromkeys(TOPIC_PRODUCTS.values()):
        owned = [code for code, owner in TOPIC_PRODUCTS.items() if owner == product]
        product_evidence[product] = {
            "owned_topics": owned, "status": "SYNTHETIC_ONLY_NOT_VALIDATED",
            "artifacts": {code: topics[code] for code in owned},
            "cross_product_transfer": "HOLD_PRODUCT_SPECIFIC_VALIDATION_REQUIRED",
        }
    workstreams = []
    for product in product_evidence:
        for topic, owner in TOPIC_PRODUCTS.items():
            is_owner = product == owner
            workstreams.append({"product": product, "topic_code": topic,
                "lane": "OWNER_EVIDENCE" if is_owner else "TRANSFER_REVIEW_HOLD",
                "status": "SYNTHETIC_ONLY_NOT_VALIDATED" if is_owner else "HOLD",
                "evidence_inherited": False})
    files = []
    for path in sorted(output_dir.rglob("*")):
        if path.is_file():
            files.append({"path": path.relative_to(output_dir).as_posix(),
                          "bytes": path.stat().st_size, "sha256": _sha(path)})
    manifest = {
        "schema_version": "pui89.multimodal.synthetic.v1", "generator_version": VERSION,
        "seed": seed, "product_count": 6, "topic_count": 12, "workstream_count": 72,
        "records_per_topic": count, "frames_per_scene": frames_per_scene,
        "execution": {"workers": min(workers,12), "parallel_topics": True},
        "modalities": ["RGB_PPM_IMAGES", "TEMPORAL_FRAME_SEQUENCES", "PGM_SEMANTIC_MASKS", "PGM_DEPTH_PREVIEWS", "TOPIC_SPECIFIC_WAVEFRONT_OBJ_GEOMETRY", "TOPIC_SPECIFIC_SENSOR_TRACES"],
        "simulation_profiles": {"geometry": "12 topic-specific procedural mesh profiles", "sensors": "12 deterministic equation-driven time-series profiles", "sensor_timebase_s": 0.1, "calibration": "NOT_PERFORMED", "physics_status": "ILLUSTRATIVE_UNCALIBRATED_PROXY"},
        "video_encoding": "OPTIONAL_FFMPEG; FRAME_SEQUENCE_RETAINED",
        "topics": topics, "product_evidence": product_evidence, "workstreams": workstreams,
        "label_policy": LABEL_POLICY,
        "evidence_boundary": "Procedural synthetic artifacts only; no real-world data, simulator-fidelity evidence, model training, physical validation, or safety claims.",
        "training_authorized": False, "model_training": "NOT_PERFORMED",
        "physical_validation": "NOT_PERFORMED", "simulator_fidelity": "NOT_VALIDATED",
        "files": files,
    }
    (output_dir / "multimodal_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True, ensure_ascii=False)+"\n", encoding="utf-8")
    return manifest


def audit_portfolio(output_dir: Path) -> dict[str, Any]:
    """Verify artifact inventory, modality files and product/topic isolation."""
    output_dir = Path(output_dir)
    manifest_path = output_dir / "multimodal_manifest.json"
    problems: list[str] = []
    if not manifest_path.is_file():
        return {"status": "FAIL", "problems": ["manifest_missing"], "files_checked": 0}
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "FAIL", "problems": [f"manifest_unreadable:{exc}"], "files_checked": 0}
    checked = 0
    inventory = manifest.get("files", [])
    seen_paths: set[str] = set()
    for item in inventory:
        rel = item.get("path", "")
        if not rel or rel in seen_paths or Path(rel).is_absolute() or ".." in Path(rel).parts:
            problems.append(f"invalid_or_duplicate_path:{rel}")
            continue
        seen_paths.add(rel)
        target = output_dir / rel
        if not target.is_file():
            problems.append(f"file_missing:{rel}")
            continue
        if target.stat().st_size != item.get("bytes"):
            problems.append(f"byte_count_mismatch:{rel}")
            continue
        if _sha(target) != item.get("sha256"):
            problems.append(f"sha256_mismatch:{rel}")
            continue
        checked += 1
    topics = manifest.get("topics", {})
    if set(topics) != set(TOPIC_PRODUCTS):
        problems.append("topic_registry_mismatch")
    if len(manifest.get("product_evidence", {})) != 6:
        problems.append("product_registry_mismatch")
    workstreams = manifest.get("workstreams", [])
    if len(workstreams) != 72:
        problems.append("workstream_count_mismatch")
    if sum(x.get("lane") == "OWNER_EVIDENCE" for x in workstreams) != 12:
        problems.append("owner_lane_count_mismatch")
    if sum(x.get("lane") == "TRANSFER_REVIEW_HOLD" for x in workstreams) != 60:
        problems.append("transfer_hold_count_mismatch")
    for topic, data in topics.items():
        owner = TOPIC_PRODUCTS.get(topic)
        if data.get("owner_product") != owner:
            problems.append(f"{topic}:owner_mismatch")
        for scene in data.get("scenes", []):
            if scene.get("owner_product") != owner or scene.get("topic_code") != topic:
                problems.append(f"{topic}:scene_owner_mismatch")
            for field in ("frames", "segmentation_masks", "depth_maps"):
                paths = scene.get(field, [])
                if len(paths) != data.get("frames_per_scene"):
                    problems.append(f"{topic}:{scene.get('scene_id')}:{field}_count")
                for rel in paths:
                    if rel not in seen_paths:
                        problems.append(f"{topic}:unindexed_artifact:{rel}")
            mesh_path = scene.get("mesh")
            if mesh_path not in seen_paths:
                problems.append(f"{topic}:mesh_unindexed")
            elif mesh_path:
                try:
                    mesh_lines = (output_dir / mesh_path).read_text(encoding="utf-8").splitlines()
                    vertex_count = sum(line.startswith("v ") for line in mesh_lines)
                    face_lines = [line for line in mesh_lines if line.startswith("f ")]
                    if vertex_count < 8 or not face_lines or not any(line == f"o {topic}_scene" for line in mesh_lines):
                        problems.append(f"{topic}:mesh_geometry_invalid")
                    for line in face_lines:
                        indices = [int(token.split("/")[0]) for token in line.split()[1:]]
                        if any(index < 1 or index > vertex_count for index in indices):
                            problems.append(f"{topic}:mesh_face_index_out_of_range")
                            break
                except (OSError, ValueError):
                    problems.append(f"{topic}:mesh_unreadable")
            profile = scene.get("sensor_model", {})
            if profile.get("calibrated") is not False or not profile.get("equations"):
                problems.append(f"{topic}:sensor_model_profile_missing_or_overclaimed")
            sensor_path = scene.get("sensor_trace")
            if sensor_path not in seen_paths:
                problems.append(f"{topic}:sensor_trace_unindexed")
            elif sensor_path:
                try:
                    rows = [json.loads(line) for line in (output_dir / sensor_path).read_text(encoding="utf-8").splitlines()]
                    if len(rows) != data.get("frames_per_scene") or any(row.get("topic_code") != topic for row in rows):
                        problems.append(f"{topic}:sensor_trace_schema_mismatch")
                    if any(set(row.get("channels", {})) != set(row.get("channel_units", {})) for row in rows):
                        problems.append(f"{topic}:sensor_units_mismatch")
                    if any(row.get("sample_interval_s") != 0.1 or
                           row.get("model_profile") != profile.get("model") for row in rows):
                        problems.append(f"{topic}:sensor_profile_or_sample_interval_mismatch")
                    for row in rows:
                        for value in row.get("channels", {}).values():
                            if isinstance(value, (int, float)) and not isinstance(value, bool) and not math.isfinite(value):
                                problems.append(f"{topic}:sensor_non_finite_value")
                                break
                    times = [row.get("timestamp_s") for row in rows]
                    if any(not isinstance(t, (int, float)) for t in times) or times != sorted(times) or len(set(times)) != len(times):
                        problems.append(f"{topic}:sensor_timebase_invalid")
                except (OSError, json.JSONDecodeError):
                    problems.append(f"{topic}:sensor_trace_unreadable")
    if manifest.get("training_authorized") is not False:
        problems.append("training_must_remain_unauthorized")
    if manifest.get("physical_validation") != "NOT_PERFORMED":
        problems.append("physical_validation_status_mismatch")
    return {"status": "PASS" if not problems else "FAIL",
            "topics_checked": len(topics), "products_checked": len(manifest.get("product_evidence", {})),
            "workstreams_checked": len(workstreams), "files_checked": checked,
            "problems": problems,
            "scope": "File integrity, modality inventory, sensor schema and product/topic ownership only; no physical or simulator-fidelity validation."}

def _worker(task: tuple) -> dict[str, Any]:
    return generate_topic_scene(*task)
