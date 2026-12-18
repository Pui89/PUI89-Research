"""Deterministic 2D geometry-only observability simulator for AI NOMAD N02.

This is a synthetic research fixture, not a validated sensing model or safety system.
No ML inference, human labels, pseudo-labels, or external dependencies are used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
SECTORS = {
    "FRONT": (-45.0, 45.0),
    "LEFT": (45.0, 135.0),
    "REAR": (135.0, 225.0),
    "RIGHT": (225.0, 315.0),
}
SCENARIOS = (
    "healthy",
    "camera_shutter_closed",
    "camera_power_cut",
    "proximity_sensor_failed",
    "correlated_power_failure",
    "occluded_front",
)
DEFAULT_RADIUS_M = 4.0
MOTION_SCENARIOS = (
    "approaching_front",
    "crossing_front_to_left",
    "approaching_from_rear",
)
MOTION_PRESETS = {
    # Positions are metres in the wearer frame; velocities are metres/second.
    "approaching_front": {"object_id": "MOVING_FRONT_01", "x_m": 3.5, "y_m": 0.0, "vx_mps": -0.5, "vy_mps": 0.0},
    "crossing_front_to_left": {"object_id": "MOVING_CROSS_01", "x_m": 2.8, "y_m": -1.2, "vx_mps": -0.35, "vy_mps": 0.55},
    "approaching_from_rear": {"object_id": "MOVING_REAR_01", "x_m": -3.5, "y_m": 0.0, "vx_mps": 0.5, "vy_mps": 0.0},
}

MULTI_OBJECT_SCENARIOS = ("mixed_multi_object", "multi_object_crossing")
MULTI_OBJECT_PRESETS = {
    "mixed_multi_object": [
        {"object_id":"OBJ_FRONT_01","x_m":3.6,"y_m":0.0,"vx_mps":-0.55,"vy_mps":0.0,"radius_m":0.25},
        {"object_id":"OBJ_REAR_01","x_m":-3.4,"y_m":0.0,"vx_mps":0.45,"vy_mps":0.0,"radius_m":0.25},
        {"object_id":"OBJ_LEFT_01","x_m":0.0,"y_m":3.2,"vx_mps":0.0,"vy_mps":-0.2,"radius_m":0.2},
    ],
    "multi_object_crossing": [
        {"object_id":"OBJ_CROSS_01","x_m":2.8,"y_m":-1.2,"vx_mps":-0.35,"vy_mps":0.55,"radius_m":0.25},
        {"object_id":"OBJ_RIGHT_01","x_m":-2.8,"y_m":-1.4,"vx_mps":0.3,"vy_mps":0.35,"radius_m":0.25},
        {"object_id":"OBJ_FRONT_02","x_m":4.2,"y_m":0.6,"vx_mps":-0.4,"vy_mps":-0.05,"radius_m":0.3},
    ],
}


def _angle_delta(a: float, b: float) -> float:
    return (a - b + 180.0) % 360.0 - 180.0


def _distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _ray_circle_blocked(
    origin: tuple[float, float],
    target: tuple[float, float],
    circle: dict[str, float],
) -> bool:
    """Return whether a circular obstacle intersects the open origin-target segment."""
    dx, dy = target[0] - origin[0], target[1] - origin[1]
    denom = dx * dx + dy * dy
    if denom <= 1e-15:
        return False
    cx, cy = circle["x_m"] - origin[0], circle["y_m"] - origin[1]
    t = (cx * dx + cy * dy) / denom
    if not 0.0 < t < 1.0:
        return False
    px, py = origin[0] + t * dx, origin[1] + t * dy
    return math.hypot(px - circle["x_m"], py - circle["y_m"]) < circle["radius_m"]


def _sensor_templates() -> list[dict[str, Any]]:
    return [
        {"sensor_id": "CAM_FRONT", "kind": "camera", "x_m": 0.0, "y_m": 0.0,
         "bearing_deg": 0.0, "fov_deg": 110.0, "range_m": 4.0, "healthy": True},
        {"sensor_id": "CAM_REAR", "kind": "camera", "x_m": 0.0, "y_m": 0.0,
         "bearing_deg": 180.0, "fov_deg": 110.0, "range_m": 4.0, "healthy": True},
        {"sensor_id": "PROX_RING", "kind": "proximity", "x_m": 0.0, "y_m": 0.0,
         "bearing_deg": 0.0, "fov_deg": 360.0, "range_m": 1.5, "healthy": True},
    ]


def build_scenario(name: str) -> dict[str, Any]:
    if name not in SCENARIOS:
        raise ValueError(f"unknown scenario {name!r}; choose from {', '.join(SCENARIOS)}")
    sensors = _sensor_templates()
    privacy = {"shutter": "OPEN", "camera_power": "ON"}
    obstacles: list[dict[str, float]] = []
    hazards = [
        {"object_id": "HAZARD_FRONT_01", "x_m": 2.5, "y_m": 0.0, "radius_m": 0.2},
        {"object_id": "HAZARD_LEFT_01", "x_m": -1.5, "y_m": 2.0, "radius_m": 0.2},
    ]
    if name == "camera_shutter_closed":
        privacy["shutter"] = "CLOSED"
    elif name == "camera_power_cut":
        privacy["camera_power"] = "CUT"
    elif name == "proximity_sensor_failed":
        sensors[2]["healthy"] = False
    elif name == "correlated_power_failure":
        privacy["camera_power"] = "CUT"
        sensors[2]["healthy"] = False
    elif name == "occluded_front":
        obstacles.append({"x_m": 1.1, "y_m": 0.0, "radius_m": 0.45})
    return {
        "scenario_id": name,
        "wearer_frame": {"origin": [0.0, 0.0], "x_axis": "forward", "y_axis": "left",
                         "angle_convention": "0deg=front; positive=left; degrees"},
        "privacy_state": privacy,
        "sensors": sensors,
        "occluders": obstacles,
        "hazards": hazards,
    }


def _sensor_available(sensor: dict[str, Any], privacy: dict[str, str]) -> bool:
    if not sensor["healthy"]:
        return False
    if sensor["kind"] == "camera":
        return privacy["shutter"] == "OPEN" and privacy["camera_power"] == "ON"
    return True


def _sample_sector(sector: str, radius_m: float, radial_steps: int, angular_steps: int):
    lo, hi = SECTORS[sector]
    for ri in range(1, radial_steps + 1):
        radius = radius_m * ri / radial_steps
        for ai in range(angular_steps):
            angle = lo + (hi - lo) * (ai + 0.5) / angular_steps
            rad = math.radians(angle)
            yield (radius * math.cos(rad), radius * math.sin(rad))


def _covers(sensor: dict[str, Any], point: tuple[float, float],
            occluders: list[dict[str, float]]) -> bool:
    dx, dy = point[0] - sensor["x_m"], point[1] - sensor["y_m"]
    distance = math.hypot(dx, dy)
    if distance > sensor["range_m"] or distance <= 1e-12:
        return False
    bearing = math.degrees(math.atan2(dy, dx)) % 360.0
    delta = abs(_angle_delta(bearing, sensor["bearing_deg"] % 360.0))
    if delta > sensor["fov_deg"] / 2.0:
        return False
    return not any(_ray_circle_blocked((sensor["x_m"], sensor["y_m"]), point, c)
                   for c in occluders)


def simulate_scenario(
    scenario: str,
    radius_m: float = DEFAULT_RADIUS_M,
    radial_steps: int = 8,
    angular_steps: int = 36,
    coverage_threshold: float = 0.95,
) -> dict[str, Any]:
    """Compute deterministic sector coverage and geometry-only hazard truth."""
    if not math.isfinite(radius_m) or radius_m <= 0:
        raise ValueError("radius_m must be finite and > 0")
    if not 1 <= radial_steps <= 100 or not 4 <= angular_steps <= 360:
        raise ValueError("radial_steps must be 1..100 and angular_steps 4..360")
    if not 0.0 < coverage_threshold <= 1.0:
        raise ValueError("coverage_threshold must be in (0, 1]")
    scene = build_scenario(scenario)
    available = [s for s in scene["sensors"] if _sensor_available(s, scene["privacy_state"])]
    sectors: dict[str, Any] = {}
    for sector in SECTORS:
        points = list(_sample_sector(sector, radius_m, radial_steps, angular_steps))
        covered = 0
        overlap_samples = 0
        contributors: set[str] = set()
        per_sensor_counts = {sensor["sensor_id"]: 0 for sensor in available}
        for point in points:
            covering = [s for s in available if _covers(s, point, scene["occluders"])]
            if covering:
                covered += 1
                if len(covering) > 1:
                    overlap_samples += 1
                for sensor in covering:
                    sensor_id = sensor["sensor_id"]
                    per_sensor_counts[sensor_id] += 1
                    contributors.add(sensor_id)
        fraction = covered / len(points)
        per_sensor_coverage = {
            sensor_id: {
                "covered_sample_count": count,
                "coverage_fraction": round(count / len(points), 6),
            }
            for sensor_id, count in sorted(per_sensor_counts.items())
        }
        if fraction >= coverage_threshold:
            state = "OBSERVABLE"
        elif fraction > 0.0:
            state = "PARTIALLY_OBSERVABLE"
        else:
            state = "NOT_OBSERVABLE"
        hazard_ids = []
        for hazard in scene["hazards"]:
            angle = math.degrees(math.atan2(hazard["y_m"], hazard["x_m"])) % 360.0
            lo, hi = SECTORS[sector]
            in_sector = lo <= angle < hi
            if in_sector and _distance((0.0, 0.0), (hazard["x_m"], hazard["y_m"])) <= radius_m:
                hazard_ids.append(hazard["object_id"])
        # This geometry-only fixture has no perception model. Never infer a model decision.
        sectors[sector] = {
            "observability": state,
            "coverage_fraction": round(fraction, 6),
            "sample_count": len(points),
            "covered_sample_count": covered,
            "uncovered_sample_count": len(points) - covered,
            "overlap_sample_count": overlap_samples,
            "contributing_sensor_ids": sorted(contributors),
            "per_sensor_coverage": per_sensor_coverage,
            "hazard_ground_truth": {
                "source": "deterministic_scene_geometry",
                "present": bool(hazard_ids),
                "object_ids": hazard_ids,
            },
            "hazard_decision": "UNKNOWN",
            "decision_reason": "NO_PERCEPTION_MODEL_EVALUATED",
        }
    result = {
        "schema_version": SCHEMA_VERSION,
        "data_class": "SYNTHETIC",
        "scenario_id": scenario,
        "radius_m": radius_m,
        "coverage_threshold": coverage_threshold,
        "privacy_state": scene["privacy_state"],
        "sensor_states": [
            {**s, "available": _sensor_available(s, scene["privacy_state"])}
            for s in scene["sensors"]
        ],
        "sectors": sectors,
        "ground_truth_policy": {
            "source": "deterministic_geometry_and_declared_sensor_configuration",
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_labels": False,
            "ai_predictions_used_as_ground_truth": False,
            "hazard_decisions_generated_by_ai": False,
        },
        "limitations": [
            "2D geometric sampling only; not a physical sensor model.",
            "Coverage means modeled observation opportunity, not detection probability or safety.",
            "Proximity ring is idealized as a 360-degree disk with a hard range cutoff.",
            "Camera FOV/range and mounting are illustrative assumptions, not measured hardware specifications.",
            "Hazard decisions remain UNKNOWN because no perception model is evaluated.",
        ],
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    result["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result



def _sector_for_bearing(bearing_deg: float) -> str:
    """Map clockwise-normalized bearing to the wearer's four cardinal sectors."""
    angle = bearing_deg % 360.0
    if angle >= 315.0 or angle < 45.0:
        return "FRONT"
    if angle < 135.0:
        return "LEFT"
    if angle < 225.0:
        return "REAR"
    return "RIGHT"


def simulate_motion_scenario(
    scenario: str,
    duration_s: float = 4.0,
    time_step_s: float = 0.5,
    radius_m: float = DEFAULT_RADIUS_M,
) -> dict[str, Any]:
    """Generate deterministic moving-object geometry; this does not simulate detection."""
    if scenario not in MOTION_PRESETS:
        raise ValueError(f"unknown motion scenario {scenario!r}; choose from {', '.join(MOTION_SCENARIOS)}")
    if not math.isfinite(duration_s) or duration_s <= 0:
        raise ValueError("duration_s must be finite and > 0")
    if not math.isfinite(time_step_s) or time_step_s <= 0 or time_step_s > duration_s:
        raise ValueError("time_step_s must be finite, > 0, and <= duration_s")
    if not math.isfinite(radius_m) or radius_m <= 0:
        raise ValueError("radius_m must be finite and > 0")
    preset = MOTION_PRESETS[scenario]
    steps = int(math.floor(duration_s / time_step_s + 1e-9))
    times = [round(i * time_step_s, 9) for i in range(steps + 1)]
    if times[-1] < duration_s - 1e-9:
        times.append(round(duration_s, 9))
    frames = []
    previous_sector = None
    transitions = []
    for t in times:
        x = preset["x_m"] + preset["vx_mps"] * t
        y = preset["y_m"] + preset["vy_mps"] * t
        distance = math.hypot(x, y)
        bearing = math.degrees(math.atan2(y, x)) % 360.0
        sector = _sector_for_bearing(bearing)
        radial_velocity = ((x * preset["vx_mps"] + y * preset["vy_mps"]) / distance
                           if distance > 1e-12 else None)
        inside_radius = distance <= radius_m
        if previous_sector is not None and sector != previous_sector:
            transitions.append({"time_s": t, "from_sector": previous_sector, "to_sector": sector})
        previous_sector = sector
        frames.append({
            "time_s": t,
            "object": {
                "object_id": preset["object_id"],
                "position_m": [round(x, 6), round(y, 6)],
                "velocity_mps": [preset["vx_mps"], preset["vy_mps"]],
                "distance_m": round(distance, 6),
                "bearing_deg": round(bearing, 6),
                "wearer_relative_sector": sector,
                "radial_velocity_mps": round(radial_velocity, 6) if radial_velocity is not None else None,
                "approaching": radial_velocity is not None and radial_velocity < -1e-9,
                "inside_analysis_radius": inside_radius,
                "geometry_ground_truth": "PRESENT" if inside_radius else "OUTSIDE_ANALYSIS_RADIUS",
            },
            "detection_decision": "UNKNOWN",
            "decision_reason": "NO_PERCEPTION_MODEL_EVALUATED",
        })
    result = {
        "schema_version": SCHEMA_VERSION,
        "data_class": "SYNTHETIC",
        "scenario_id": scenario,
        "coordinate_frame": "wearer_relative_x_forward_y_left",
        "duration_s": duration_s,
        "time_step_s": time_step_s,
        "radius_m": radius_m,
        "frames": frames,
        "sector_transitions": transitions,
        "ground_truth_policy": {
            "source": "deterministic_initial_position_and_constant_velocity",
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_labels": False,
            "ai_predictions_used_as_ground_truth": False,
        },
        "limitations": [
            "Constant-velocity point-object kinematics only; no acceleration, body shape, collision physics, or sensor sampling.",
            "Sector assignment is geometric ground truth, not evidence that a sensor detected the object.",
            "Detection decisions remain UNKNOWN; no perception model is evaluated.",
            "Synthetic records are not automatically approved for model training or Q1 novelty.",
        ],
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    result["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result


def generate_motion_dataset(
    out_dir: str | Path,
    scenarios: tuple[str, ...] = MOTION_SCENARIOS,
    duration_s: float = 4.0,
    time_step_s: float = 0.5,
    radius_m: float = DEFAULT_RADIUS_M,
) -> dict[str, Any]:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rows = [simulate_motion_scenario(name, duration_s, time_step_s, radius_m) for name in scenarios]
    payload = "".join(json.dumps(row, sort_keys=True, allow_nan=False) + "\n" for row in rows).encode()
    data_path = out / "nomad_n02_motion_geometry.jsonl"
    data_path.write_bytes(payload)
    manifest = {
        "manifest_version": 1,
        "generator": "pui89_core.nomad_geometry.simulate_motion_scenario",
        "scenario_ids": list(scenarios),
        "record_count": len(rows),
        "duration_s": duration_s,
        "time_step_s": time_step_s,
        "radius_m": radius_m,
        "data_file": data_path.name,
        "data_sha256": hashlib.sha256(payload).hexdigest(),
        "data_bytes": len(payload),
        "data_class": "SYNTHETIC",
        "training_authorized": False,
        "physical_validation": False,
    }
    manifest_bytes = (json.dumps(manifest, sort_keys=True, indent=2) + "\n").encode()
    (out / "motion_manifest.json").write_bytes(manifest_bytes)
    return {**manifest, "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
            "output_dir": str(out)}


def _time_to_circular_contact(x_m: float, y_m: float, vx_mps: float, vy_mps: float,
                              contact_radius_m: float, horizon_s: float) -> float | None:
    """Solve constant-velocity circle-contact time within the prediction horizon."""
    c = x_m*x_m + y_m*y_m - contact_radius_m*contact_radius_m
    if c <= 0:
        return 0.0
    a = vx_mps*vx_mps + vy_mps*vy_mps
    if a <= 1e-15:
        return None
    b = 2*(x_m*vx_mps + y_m*vy_mps)
    disc = b*b - 4*a*c
    if disc < 0:
        return None
    root = math.sqrt(disc)
    candidates = [t for t in ((-b-root)/(2*a),(-b+root)/(2*a)) if t >= 0]
    if not candidates:
        return None
    ttc = min(candidates)
    return ttc if ttc <= horizon_s else None



def _point_sensor_geometry(sensor: dict[str, Any], point: tuple[float, float],
                           privacy: dict[str, str], occluders: list[dict[str, float]]) -> str:
    """Explain whether one configured sensor geometrically covers one point."""
    if not _sensor_available(sensor, privacy):
        return "SENSOR_UNAVAILABLE"
    dx, dy = point[0] - sensor["x_m"], point[1] - sensor["y_m"]
    distance = math.hypot(dx, dy)
    if distance > sensor["range_m"] or distance <= 1e-12:
        return "OUT_OF_RANGE"
    bearing = math.degrees(math.atan2(dy, dx)) % 360.0
    delta = abs(_angle_delta(bearing, sensor["bearing_deg"] % 360.0))
    if delta > sensor["fov_deg"] / 2.0:
        return "OUTSIDE_FOV"
    if any(_ray_circle_blocked((sensor["x_m"], sensor["y_m"]), point, c)
           for c in occluders):
        return "OCCLUDED"
    return "GEOMETRICALLY_COVERS_POINT"


def _dynamic_point_observability(point: tuple[float, float], sensors: list[dict[str, Any]],
                                 privacy: dict[str, str],
                                 occluders: list[dict[str, float]]) -> dict[str, Any]:
    """Evaluate configured range/FOV/2D occlusion at one object position."""
    per_sensor = {
        sensor["sensor_id"]: _point_sensor_geometry(sensor, point, privacy, occluders)
        for sensor in sensors
    }
    contributors = sorted(
        sensor_id for sensor_id, state in per_sensor.items()
        if state == "GEOMETRICALLY_COVERS_POINT"
    )
    state = "GEOMETRICALLY_COVERED" if contributors else "NOT_GEOMETRICALLY_COVERED"
    if not any(_sensor_available(sensor, privacy) for sensor in sensors):
        state = "NO_AVAILABLE_SENSOR"
    return {
        "state": state,
        "contributing_sensor_ids": contributors,
        "per_sensor_geometry": per_sensor,
        "interpretation": "GEOMETRIC_OPPORTUNITY_ONLY_NOT_DETECTION",
    }

def simulate_multi_object_scenario(scenario: str = "mixed_multi_object",
                                   duration_s: float = 4.0, time_step_s: float = 0.5,
                                   contact_radius_m: float = 0.55,
                                   sensor_mode: str = "healthy") -> dict[str, Any]:
    """Simulate several moving points and geometric contact proxies; never infer real-world risk."""
    if scenario not in MULTI_OBJECT_PRESETS:
        raise ValueError(f"unknown multi-object scenario {scenario!r}; choose from {', '.join(MULTI_OBJECT_SCENARIOS)}")
    if sensor_mode not in SCENARIOS:
        raise ValueError(f"unknown sensor_mode {sensor_mode!r}; choose from {', '.join(SCENARIOS)}")
    if not math.isfinite(duration_s) or duration_s <= 0:
        raise ValueError("duration_s must be finite and > 0")
    if not math.isfinite(time_step_s) or time_step_s <= 0 or time_step_s > duration_s:
        raise ValueError("time_step_s must be finite, > 0, and <= duration_s")
    if not math.isfinite(contact_radius_m) or contact_radius_m <= 0:
        raise ValueError("contact_radius_m must be finite and > 0")
    steps = int(math.floor(duration_s/time_step_s + 1e-9))
    times = [round(i*time_step_s, 9) for i in range(steps+1)]
    if times[-1] < duration_s-1e-9:
        times.append(round(duration_s, 9))
    sensor_scene = build_scenario(sensor_mode)
    sensor_geometry = simulate_scenario(sensor_mode)
    sector_observability = {
        name: {
            "state": values["observability"],
            "coverage_fraction": values["coverage_fraction"],
            "contributing_sensor_ids": values["contributing_sensor_ids"],
        }
        for name, values in sensor_geometry["sectors"].items()
    }
    frames = []
    for t in times:
        objects = []
        counts = {sector: 0 for sector in SECTORS}
        for obj in MULTI_OBJECT_PRESETS[scenario]:
            x = obj["x_m"] + obj["vx_mps"]*t
            y = obj["y_m"] + obj["vy_mps"]*t
            distance = math.hypot(x,y)
            bearing = math.degrees(math.atan2(y,x)) % 360
            sector = _sector_for_bearing(bearing)
            radial = ((x*obj["vx_mps"]+y*obj["vy_mps"])/distance if distance > 1e-12 else None)
            speed2 = obj["vx_mps"]**2 + obj["vy_mps"]**2
            cpa_t = (-(x*obj["vx_mps"]+y*obj["vy_mps"])/speed2 if speed2 > 1e-15 else 0.0)
            cpa_t = min(max(cpa_t,0.0),duration_s-t)
            cpa_d = math.hypot(x+obj["vx_mps"]*cpa_t,y+obj["vy_mps"]*cpa_t)
            combined = contact_radius_m + obj["radius_m"]
            ttc = _time_to_circular_contact(x,y,obj["vx_mps"],obj["vy_mps"],combined,duration_s-t)
            point_observability = _dynamic_point_observability(
                (x, y), sensor_scene["sensors"], sensor_scene["privacy_state"], sensor_scene["occluders"]
            )
            counts[sector] += 1
            objects.append({
                "object_id":obj["object_id"],"position_m":[round(x,6),round(y,6)],
                "velocity_mps":[obj["vx_mps"],obj["vy_mps"]],"object_radius_m":obj["radius_m"],
                "distance_m":round(distance,6),"bearing_deg":round(bearing,6),
                "wearer_relative_sector":sector,
                "sector_observability":sector_observability[sector]["state"],
                "point_observability":point_observability,
                "radial_velocity_mps":round(radial,6) if radial is not None else None,
                "approaching":radial is not None and radial < -1e-9,
                "closest_approach_within_horizon":{"time_from_frame_s":round(cpa_t,6),"separation_m":round(cpa_d,6)},
                "geometric_contact_proxy":{
                    "assumed_combined_radius_m":round(combined,6),
                    "time_to_contact_s":round(ttc,6) if ttc is not None else None,
                    "state":"CONTACT_PREDICTED_WITHIN_HORIZON" if ttc is not None else "NO_CONTACT_PREDICTED_WITHIN_HORIZON"},
                "risk_assessment":"UNKNOWN","detection_decision":"UNKNOWN"})
        ordered=sorted(objects,key=lambda o:(
            o["geometric_contact_proxy"]["time_to_contact_s"] is None,
            o["geometric_contact_proxy"]["time_to_contact_s"] if o["geometric_contact_proxy"]["time_to_contact_s"] is not None else math.inf,
            o["distance_m"],o["object_id"]))
        for rank,obj in enumerate(ordered,1): obj["kinematic_review_order"]=rank
        frames.append({"time_s":t,"objects":sorted(objects,key=lambda o:o["object_id"]),
                       "sector_observability":sector_observability,
                       "sector_object_counts":counts,
                       "review_order_object_ids":[o["object_id"] for o in ordered],
                       "scene_risk_assessment":"UNKNOWN",
                       "decision_reason":"NO_PERCEPTION_MODEL_OR_VALIDATED_RISK_THRESHOLDS"})
    result={"schema_version":SCHEMA_VERSION,"data_class":"SYNTHETIC","scenario_id":scenario,
            "sensor_mode":sensor_mode,"privacy_state":sensor_geometry["privacy_state"],
            "sensor_states":sensor_geometry["sensor_states"],
            "sector_observability":sector_observability,
            "coordinate_frame":"wearer_relative_x_forward_y_left","duration_s":duration_s,
            "time_step_s":time_step_s,"assumed_wearer_contact_radius_m":contact_radius_m,
            "frames":frames,
            "ground_truth_policy":{"source":"deterministic_initial_positions_constant_velocities_and_declared_radii",
                "human_annotation":False,"manual_label_correction":False,"pseudo_labels":False,
                "ai_predictions_used_as_ground_truth":False},
            "limitations":[
                "2D constant-velocity point-object kinematics only; no acceleration, articulated body shape, or collision physics.",
                "Combined contact radius is illustrative, not a validated human injury or safety threshold.",
                "Kinematic review order is not a calibrated risk score and must not be displayed as safe/unsafe.",
                "Per-object point observability is a 2D geometric range/FOV/occlusion check at each timestamp, not sensor-return simulation or detection probability.",
                "Sector observability remains a static sampled-area summary; it is not equivalent to per-object point observability.",
                "No detection probability or physical calibration is modeled.",
                "All detection and risk assessments remain UNKNOWN; no perception model is evaluated."]}
    canonical=json.dumps(result,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    result["scenario_sha256"]=hashlib.sha256(canonical).hexdigest()
    return result


def generate_multi_object_dataset(out_dir: str | Path, scenarios: tuple[str,...]=MULTI_OBJECT_SCENARIOS,
                                  duration_s: float=4.0,time_step_s: float=0.5,
                                  contact_radius_m: float=0.55,
                                  sensor_mode: str="healthy") -> dict[str,Any]:
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    rows=[simulate_multi_object_scenario(n,duration_s,time_step_s,contact_radius_m,sensor_mode) for n in scenarios]
    payload="".join(json.dumps(row,sort_keys=True,allow_nan=False)+"\n" for row in rows).encode()
    data_path=out/"nomad_n02_multi_object_geometry.jsonl"; data_path.write_bytes(payload)
    manifest={"manifest_version":1,"generator":"pui89_core.nomad_geometry.simulate_multi_object_scenario",
        "scenario_ids":list(scenarios),"record_count":len(rows),"duration_s":duration_s,
        "time_step_s":time_step_s,"assumed_wearer_contact_radius_m":contact_radius_m,
        "sensor_mode":sensor_mode,
        "data_file":data_path.name,"data_sha256":hashlib.sha256(payload).hexdigest(),
        "data_bytes":len(payload),"data_class":"SYNTHETIC","training_authorized":False,
        "physical_validation":False}
    raw=(json.dumps(manifest,sort_keys=True,indent=2)+"\n").encode()
    (out/"multi_object_manifest.json").write_bytes(raw)
    return {**manifest,"manifest_sha256":hashlib.sha256(raw).hexdigest(),"output_dir":str(out)}

def generate_dataset(
    out_dir: str | Path,
    scenarios: tuple[str, ...] = SCENARIOS,
    radius_m: float = DEFAULT_RADIUS_M,
) -> dict[str, Any]:
    """Write JSONL records and a manifest with content hashes."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rows = [simulate_scenario(name, radius_m=radius_m) for name in scenarios]
    payload = "".join(json.dumps(row, sort_keys=True, allow_nan=False) + "\n" for row in rows).encode()
    data_path = out / "nomad_n02_geometry.jsonl"
    data_path.write_bytes(payload)
    manifest = {
        "manifest_version": 1,
        "generator": "pui89_core.nomad_geometry",
        "schema_version": SCHEMA_VERSION,
        "scenario_ids": list(scenarios),
        "record_count": len(rows),
        "radius_m": radius_m,
        "data_file": data_path.name,
        "data_sha256": hashlib.sha256(payload).hexdigest(),
        "data_bytes": len(payload),
        "data_class": "SYNTHETIC",
        "training_authorized": False,
        "model_approved": False,
        "physical_validation": False,
        "evidence_status": "IMPLEMENTED_SYNTHETIC_FIXTURE_NOT_PHYSICALLY_VALIDATED",
    }
    manifest_bytes = (json.dumps(manifest, sort_keys=True, indent=2) + "\n").encode()
    (out / "manifest.json").write_bytes(manifest_bytes)
    return {**manifest, "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
            "output_dir": str(out)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/nomad_n02_geometry")
    parser.add_argument("--radius-m", type=float, default=DEFAULT_RADIUS_M)
    parser.add_argument("--scenario", choices=SCENARIOS, action="append")
    parser.add_argument("--motion-scenario", choices=MOTION_SCENARIOS, action="append")
    parser.add_argument("--motion-duration-s", type=float, default=4.0)
    parser.add_argument("--motion-time-step-s", type=float, default=0.5)
    parser.add_argument("--multi-object-scenario", choices=MULTI_OBJECT_SCENARIOS, action="append")
    parser.add_argument("--multi-object-contact-radius-m", type=float, default=0.55)
    parser.add_argument("--multi-object-sensor-mode", choices=SCENARIOS, default="healthy")
    args = parser.parse_args()
    result = generate_dataset(args.out, tuple(args.scenario or SCENARIOS), args.radius_m)
    if args.motion_scenario:
        result["motion"] = generate_motion_dataset(
            args.out, tuple(args.motion_scenario), args.motion_duration_s, args.motion_time_step_s, args.radius_m
        )
    if args.multi_object_scenario:
        result["multi_object"] = generate_multi_object_dataset(args.out, tuple(args.multi_object_scenario), args.motion_duration_s, args.motion_time_step_s, args.multi_object_contact_radius_m, args.multi_object_sensor_mode)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
