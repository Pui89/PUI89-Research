"""Independent analytical reference candidates for the canonical PUI89 12-topic portfolio.

These functions are deliberately separate from topic_generators.py and do not import
generator code. They provide deterministic computational cross-checks and analytic
limiting cases only. They are not physical ground truth, calibrated sensor references,
validated simulators, safety cases, or Q1 evidence.
"""
from __future__ import annotations

import math
from typing import Any, Iterable, Sequence

G = 9.80665
TOPIC_REFERENCE_FUNCTIONS = {
    "C01": "c01_appearance_group_reference",
    "C02": "c02_multiview_triangulation_reference",
    "S01": "s01_traversability_reference",
    "S02": "s02_vibration_source_reference",
    "H01": "h01_identity_free_occupancy_reference",
    "H02": "h02_hazard_evidence_reference",
    "N01": "n01_handling_impulse_reference",
    "N02": "n02_thermal_rc_reference",
    "V01": "v01_trajectory_water_hazard_reference",
    "V02": "v02_asynchronous_evidence_reference",
    "M01": "m01_camera_ray_water_depth_reference",
    "M02": "m02_two_wheel_dynamics_reference",
}


def _finite(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    return float(value)


def _sequence(values: Sequence[Any], name: str, minimum: int = 1) -> list[float]:
    if isinstance(values, (str, bytes)) or not isinstance(values, Sequence) or len(values) < minimum:
        raise ValueError(f"{name} must contain at least {minimum} numeric values")
    return [_finite(v, f"{name}[{i}]") for i, v in enumerate(values)]


def _solve3(a: list[list[float]], b: list[float]) -> list[float]:
    """Solve a 3x3 linear system with pivoting; raises on rank deficiency."""
    m = [list(map(float, a[i])) + [float(b[i])] for i in range(3)]
    for col in range(3):
        pivot = max(range(col, 3), key=lambda row: abs(m[row][col]))
        if abs(m[pivot][col]) < 1e-12:
            raise ValueError("geometry is degenerate or insufficiently conditioned")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        m[col] = [v / scale for v in m[col]]
        for row in range(3):
            if row == col:
                continue
            factor = m[row][col]
            m[row] = [m[row][k] - factor * m[col][k] for k in range(4)]
    return [m[i][3] for i in range(3)]


def _point_in_polygon(point: Sequence[float], polygon: Sequence[Sequence[float]]) -> bool:
    x, y = _finite(point[0], "point.x"), _finite(point[1], "point.y")
    inside = False
    j = len(polygon) - 1
    for i, vertex in enumerate(polygon):
        xi, yi = _finite(vertex[0], "polygon.x"), _finite(vertex[1], "polygon.y")
        xj, yj = _finite(polygon[j][0], "polygon.x"), _finite(polygon[j][1], "polygon.y")
        if (yi > y) != (yj > y):
            cross = (xj - xi) * (y - yi) / ((yj - yi) or 1e-300) + xi
            if x < cross:
                inside = not inside
        j = i
    return inside


def c01_appearance_group_reference(
    hue_deg: float, saturation: float, brightness: float, texture_index: float
) -> dict[str, Any]:
    """Recompute the frozen four-bin observable score without importing the generator."""
    h = _finite(hue_deg, "hue_deg") % 360.0
    s = _finite(saturation, "saturation")
    b = _finite(brightness, "brightness")
    t = _finite(texture_index, "texture_index")
    if not 0 <= s <= 1 or not 0 <= b <= 1 or not 0 <= t <= 1:
        raise ValueError("saturation, brightness and texture_index must be in [0, 1]")
    score = 0.45 * h / 360.0 + 0.30 * s + 0.15 * b + 0.10 * t
    nearest_boundary = min(abs(score - z) for z in (0.25, 0.50, 0.75))
    if nearest_boundary < 0.012:
        return {"status": "UNKNOWN", "value": None, "score": score, "boundary_distance": nearest_boundary}
    group = 1 + sum(score >= z for z in (0.25, 0.50, 0.75))
    return {"status": "KNOWN", "value": f"appearance_group_{group}", "score": score,
            "boundary_distance": nearest_boundary}


def c02_multiview_triangulation_reference(
    views: Sequence[dict[str, float]], *, fx_px: float, fy_px: float,
    cx_px: float, cy_px: float, max_rms_px: float = 2.0
) -> dict[str, Any]:
    """Triangulate a point by least-squares intersection of calibrated pinhole rays.

    Each view contains camera_center_m=[x,y,z], pixel_u_px and pixel_v_px.
    Camera axes are assumed parallel and aligned with the world frame.
    """
    if not isinstance(views, Sequence) or len(views) < 2:
        return {"status": "UNKNOWN", "reason": "at_least_two_views_required", "point_m": None}
    fx, fy = _finite(fx_px, "fx_px"), _finite(fy_px, "fy_px")
    cx, cy = _finite(cx_px, "cx_px"), _finite(cy_px, "cy_px")
    limit = _finite(max_rms_px, "max_rms_px")
    if fx <= 0 or fy <= 0 or limit < 0:
        raise ValueError("focal lengths must be positive and max_rms_px nonnegative")
    rays = []
    for i, view in enumerate(views):
        center = _sequence(view.get("camera_center_m", []), f"views[{i}].camera_center_m", 3)
        if len(center) != 3:
            raise ValueError("camera_center_m must have exactly 3 values")
        u, v = _finite(view["pixel_u_px"], "pixel_u_px"), _finite(view["pixel_v_px"], "pixel_v_px")
        direction = [(u - cx) / fx, (v - cy) / fy, 1.0]
        norm = math.sqrt(sum(q*q for q in direction))
        direction = [q / norm for q in direction]
        rays.append((center, direction))
    a = [[0.0] * 3 for _ in range(3)]
    b = [0.0] * 3
    for center, direction in rays:
        p = [[(1.0 if i == j else 0.0) - direction[i] * direction[j] for j in range(3)] for i in range(3)]
        for i in range(3):
            b[i] += sum(p[i][j] * center[j] for j in range(3))
            for j in range(3):
                a[i][j] += p[i][j]
    try:
        point = _solve3(a, b)
    except ValueError as exc:
        return {"status": "UNKNOWN", "reason": str(exc), "point_m": None}
    errors = []
    for center, direction in rays:
        along = sum((point[i] - center[i]) * direction[i] for i in range(3))
        closest = [center[i] + along * direction[i] for i in range(3)]
        errors.append(math.sqrt(sum((point[i] - closest[i]) ** 2 for i in range(3))))
    rms_m = math.sqrt(sum(e*e for e in errors) / len(errors))
    # Reprojection error is computed independently from the reconstructed point.
    pixel_errors = []
    for center, _ in rays:
        z = point[2] - center[2]
        if z <= 1e-12:
            return {"status": "UNKNOWN", "reason": "point_not_in_front_of_all_cameras", "point_m": None}
        pu = fx * (point[0] - center[0]) / z + cx
        pv = fy * (point[1] - center[1]) / z + cy
        view = views[len(pixel_errors)]
        pixel_errors.append(math.hypot(pu - float(view["pixel_u_px"]), pv - float(view["pixel_v_px"])))
    rms_px = math.sqrt(sum(e*e for e in pixel_errors) / len(pixel_errors))
    known = rms_px <= limit
    return {"status": "KNOWN" if known else "UNKNOWN", "point_m": point if known else None,
            "candidate_point_m": point, "ray_miss_rms_m": rms_m, "reprojection_rms_px": rms_px,
            "reason": None if known else "reprojection_error_exceeds_limit"}


def s01_traversability_reference(
    *, slope_deg: float, roughness_index: float, step_height_m: float,
    footprint_clearance_m: float, friction_coefficient: float,
    support_polygon_xy_m: Sequence[Sequence[float]] | None = None,
    projected_com_xy_m: Sequence[float] = (0.0, 0.0)
) -> dict[str, Any]:
    """Geometry/contact-envelope gate plus optional signed support-polygon margin."""
    slope = _finite(slope_deg, "slope_deg")
    rough = _finite(roughness_index, "roughness_index")
    step = _finite(step_height_m, "step_height_m")
    clearance = _finite(footprint_clearance_m, "footprint_clearance_m")
    friction = _finite(friction_coefficient, "friction_coefficient")
    if not 0 <= slope <= 90 or not 0 <= rough <= 1 or step < 0 or clearance < 0 or friction < 0:
        raise ValueError("terrain inputs are outside their physical domains")
    margin = None
    inside = None
    if support_polygon_xy_m is not None:
        poly = [(_finite(p[0], "support.x"), _finite(p[1], "support.y")) for p in support_polygon_xy_m]
        if len(poly) < 3:
            return {"status": "UNKNOWN", "traversable": None, "reason": "support_polygon_requires_three_vertices"}
        com = (_finite(projected_com_xy_m[0], "com.x"), _finite(projected_com_xy_m[1], "com.y"))
        signs, distances = [], []
        for i, p in enumerate(poly):
            q = poly[(i + 1) % len(poly)]
            cross = (q[0]-p[0])*(com[1]-p[1]) - (q[1]-p[1])*(com[0]-p[0])
            length = math.hypot(q[0]-p[0], q[1]-p[1])
            if length <= 1e-12:
                return {"status": "UNKNOWN", "traversable": None, "reason": "degenerate_support_edge"}
            signs.append(cross)
            distances.append(abs(cross) / length)
        inside = all(v >= -1e-9 for v in signs) or all(v <= 1e-9 for v in signs)
        margin = min(distances) * (1.0 if inside else -1.0)
    safe = slope <= 25 and rough <= 0.55 and step <= 0.18 and clearance >= 0.18 and friction >= 0.35
    if margin is not None:
        safe = safe and inside and margin > 0
    return {"status": "KNOWN", "traversable": bool(safe), "support_margin_m": margin,
            "com_inside_support_polygon": inside,
            "limitation": "declared geometric envelope only; not measured traction or physical traversal"}


def s02_vibration_source_reference(
    acceleration_mps2: Sequence[float], gait_phase_rad: Sequence[float],
    contact_indicator: Sequence[int], *, sample_rate_hz: float,
    residual_threshold_mps2: float = 0.03, contact_threshold: float = 0.002
) -> dict[str, Any]:
    """Fit gait harmonics by least squares, then attribute residual energy by contact timing."""
    y = _sequence(acceleration_mps2, "acceleration_mps2", 8)
    phase = _sequence(gait_phase_rad, "gait_phase_rad", 8)
    contact = list(contact_indicator)
    if len(y) != len(phase) or len(y) != len(contact):
        raise ValueError("acceleration, phase and contact arrays must have equal length")
    fs = _finite(sample_rate_hz, "sample_rate_hz")
    rt = _finite(residual_threshold_mps2, "residual_threshold_mps2")
    ct = _finite(contact_threshold, "contact_threshold")
    if fs <= 0 or rt < 0 or ct < 0 or any(v not in (0, 1, False, True) for v in contact):
        raise ValueError("invalid sample rate, thresholds or contact indicators")
    # Regress the declared nominal gait harmonics, contact-triggered damped
    # terrain responses, and two physically interpretable robot-anomaly families.
    # Contact windows are measured inputs; their centers are inferred without
    # reading simulator-only event indices or source components.
    sample_count = len(y)
    sample_indices = list(range(sample_count))
    contact_indices = [i for i, value in enumerate(contact) if bool(value)]
    event_centers: list[int] = []
    if contact_indices:
        groups: list[list[int]] = []
        for index in contact_indices:
            if not groups or index > groups[-1][-1] + 1:
                groups.append([index])
            else:
                groups[-1].append(index)
        event_centers = [int(round(sum(group) / len(group))) for group in groups]

    design: list[list[float]] = []
    for i, p in enumerate(phase):
        t = sample_indices[i] / fs
        row = [math.sin(p), math.cos(p), math.sin(2*p), math.cos(2*p), 1.0]
        for center in event_centers:
            elapsed = i - center
            row.append(
                math.exp(-elapsed / 11.0) * math.sin(2.0 * math.pi * 10.0 * elapsed / fs)
                if elapsed >= 0 else 0.0
            )
        # Actuator imbalance: narrow-band 14 Hz component with unknown phase.
        row.extend((math.sin(2.0 * math.pi * 14.0 * t), math.cos(2.0 * math.pi * 14.0 * t)))
        # Joint-friction increase: slowly ramped fundamental gait component.
        ramp = max(0.0, (t - 0.8) / max(sample_count / fs - 0.8, 0.1))
        row.extend((ramp * math.sin(phase[i]), ramp * math.cos(phase[i])))
        design.append(row)

    n = len(design[0])
    aug = [[sum(row[i] * row[j] for row in design) for j in range(n)] +
           [sum(design[k][i] * y[k] for k in range(sample_count))] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda rr: abs(aug[rr][col]))
        if abs(aug[pivot][col]) < 1e-10:
            return {"status": "UNKNOWN", "source_classes": [], "reason": "signal_design_rank_deficient"}
        aug[col], aug[pivot] = aug[pivot], aug[col]
        divisor = aug[col][col]
        aug[col] = [v / divisor for v in aug[col]]
        for rr in range(n):
            if rr == col:
                continue
            factor = aug[rr][col]
            aug[rr] = [aug[rr][k] - factor * aug[col][k] for k in range(n + 1)]
    beta = [aug[i][-1] for i in range(n)]
    fitted = [sum(design[k][j] * beta[j] for j in range(n)) for k in range(sample_count)]
    residual = [y[k] - fitted[k] for k in range(sample_count)]
    rms = lambda values: math.sqrt(sum(v*v for v in values) / len(values)) if values else 0.0
    contact_res = [residual[i] for i, value in enumerate(contact) if value]
    free_res = [residual[i] for i, value in enumerate(contact) if not value]
    terrain_start = 5
    terrain_end = terrain_start + len(event_centers)
    terrain_component = [
        sum(design[i][j] * beta[j] for j in range(terrain_start, terrain_end))
        for i in range(sample_count)
    ] if event_centers else [0.0] * sample_count
    robot_start = terrain_end
    robot_component = [
        sum(design[i][j] * beta[j] for j in range(robot_start, n))
        for i in range(sample_count)
    ]
    terrain_rms = rms(terrain_component)
    robot_rms = rms(robot_component)
    sources = ["gait"]
    if event_centers and terrain_rms >= ct:
        sources.append("terrain_excitation")
    if robot_rms >= rt:
        sources.append("robot_or_unmodelled_anomaly")
    return {"status": "KNOWN", "source_classes": sources, "gait_coefficients": beta[:5],
            "contact_event_count": len(event_centers), "terrain_component_rms_mps2": terrain_rms,
            "robot_component_rms_mps2": robot_rms, "contact_residual_rms_mps2": rms(contact_res),
            "noncontact_residual_rms_mps2": rms(free_res),
            "limitation": "synthetic signal-family decomposition candidate; thresholds and dynamics require independent physical calibration"}


def h01_identity_free_occupancy_reference(
    room_polygon_xy_m: Sequence[Sequence[float]],
    anonymous_agent_positions_xy_m: Sequence[Sequence[float]],
    *, minimum_presence_confidence: float = 1.0
) -> dict[str, Any]:
    """Count anonymous points inside a room polygon; no identities or persistent IDs."""
    if len(room_polygon_xy_m) < 3:
        return {"status": "UNKNOWN", "occupancy_count": None, "reason": "room_polygon_invalid"}
    threshold = _finite(minimum_presence_confidence, "minimum_presence_confidence")
    if not 0 <= threshold <= 1:
        raise ValueError("minimum_presence_confidence must be in [0, 1]")
    count = 0
    for p in anonymous_agent_positions_xy_m:
        if len(p) < 2:
            raise ValueError("agent positions must contain x and y")
        if _point_in_polygon(p, room_polygon_xy_m):
            count += 1
    return {"status": "KNOWN", "occupancy_count": count, "occupied": count > 0,
            "identity_fields_used": False, "persistent_tracking_used": False,
            "limitation": "simulator scene-state oracle only; not proof of privacy against side channels"}


def h02_hazard_evidence_reference(
    observations: dict[str, float], sensor_faults: dict[str, bool],
    sensor_age_ms: dict[str, float], *, max_age_ms: float = 1000.0,
    minimum_usable_modalities: int = 3
) -> dict[str, Any]:
    """Independent hazard threshold/fault/age evidence gate with three-state output."""
    thresholds = {"water": 0.5, "smoke": 0.25, "temperature": 55.0,
                  "electrical": 18.0, "humidity": 85.0}
    max_age = _finite(max_age_ms, "max_age_ms")
    if max_age < 0 or minimum_usable_modalities < 1:
        raise ValueError("invalid evidence gate configuration")
    usable, positives = [], []
    for name, value in observations.items():
        if name not in thresholds:
            continue
        if name not in sensor_age_ms:
            continue
        age = _finite(sensor_age_ms[name], f"{name}.age")
        if age < 0:
            continue
        if sensor_faults.get(name, False) or age > max_age:
            continue
        x = (1.0 if value else 0.0) if isinstance(value, bool) else _finite(value, f"{name}.value")
        usable.append(name)
        positives.append(name) if (x >= thresholds[name] if not isinstance(value, bool) else bool(value)) else None
    if len(usable) < minimum_usable_modalities:
        state = "UNKNOWN"
    else:
        state = "HAZARD_SUPPORTED" if positives else "NO_HAZARD_SUPPORTED"
    return {"status": state, "usable_modalities": sorted(usable),
            "positive_modalities": sorted(positives), "usable_count": len(usable),
            "unknown_is_safe": False}


def n01_handling_impulse_reference(
    time_s: Sequence[float], contact_force_n: Sequence[float],
    *, event_threshold_n: float = 2.0, max_gap_s: float = 0.03
) -> dict[str, Any]:
    """Detect force episodes and integrate contact impulse with trapezoidal quadrature."""
    t = _sequence(time_s, "time_s", 2)
    f = _sequence(contact_force_n, "contact_force_n", 2)
    if len(t) != len(f) or any(t[i] <= t[i-1] for i in range(1, len(t))):
        raise ValueError("time and force arrays must match and time must strictly increase")
    threshold, gap = _finite(event_threshold_n, "event_threshold_n"), _finite(max_gap_s, "max_gap_s")
    if threshold < 0 or gap < 0 or any(v < 0 for v in f):
        raise ValueError("force, threshold and gap must be nonnegative")
    active = [i for i, value in enumerate(f) if value >= threshold]
    groups = []
    for index in active:
        if not groups or t[index] - t[groups[-1][-1]] > gap:
            groups.append([index])
        else:
            groups[-1].append(index)
    events = []
    for group in groups:
        start, end = group[0], group[-1]
        impulse = 0.0
        for i in range(start, end):
            impulse += 0.5 * (f[i] + f[i+1]) * (t[i+1] - t[i])
        events.append({"start_s": t[start], "end_s": t[end], "peak_force_n": max(f[i] for i in group),
                       "contact_impulse_ns": impulse})
    return {"status": "KNOWN", "events": events, "event_count": len(events),
            "total_contact_impulse_ns": sum(e["contact_impulse_ns"] for e in events),
            "limitation": "force-time reconstruction only; does not infer damage or handling intent"}


def n02_thermal_rc_reference(
    time_s: Sequence[float], heat_input_w: Sequence[float], *,
    ambient_c: float, resistance_k_per_w: float, capacitance_j_per_k: float,
    observed_temperature_c: Sequence[float] | None = None,
    residual_fault_threshold_c: float = 3.0
) -> dict[str, Any]:
    """Exact first-order lumped RC response for piecewise-constant heat input."""
    t = _sequence(time_s, "time_s", 2)
    q = _sequence(heat_input_w, "heat_input_w", 2)
    if len(t) != len(q) or any(t[i] <= t[i-1] for i in range(1, len(t))):
        raise ValueError("time and heat arrays must match and time must strictly increase")
    ambient = _finite(ambient_c, "ambient_c")
    r = _finite(resistance_k_per_w, "resistance_k_per_w")
    c = _finite(capacitance_j_per_k, "capacitance_j_per_k")
    limit = _finite(residual_fault_threshold_c, "residual_fault_threshold_c")
    if r <= 0 or c <= 0 or limit < 0:
        raise ValueError("R and C must be positive and residual threshold nonnegative")
    temp = ambient
    predicted = [temp]
    for i in range(1, len(t)):
        dt = t[i] - t[i-1]
        equilibrium = ambient + q[i-1] * r
        temp = equilibrium + (temp - equilibrium) * math.exp(-dt / (r*c))
        predicted.append(temp)
    residuals = None
    fault = None
    if observed_temperature_c is not None:
        obs = _sequence(observed_temperature_c, "observed_temperature_c", 2)
        if len(obs) != len(predicted):
            raise ValueError("observed temperatures must match time grid")
        residuals = [obs[i] - predicted[i] for i in range(len(obs))]
        fault = any(abs(v) >= limit for v in residuals)
    return {"status": "KNOWN", "predicted_temperature_c": predicted,
            "residual_c": residuals, "cooling_degradation_candidate": fault,
            "steady_state_temperature_c": ambient + q[-1] * r,
            "limitation": "single-node ideal RC reference; parameters require independent measurement"}


def v01_trajectory_water_hazard_reference(
    *, relative_position_m: Sequence[float], relative_velocity_mps: Sequence[float],
    water_depth_m: float, max_water_depth_m: float,
    warning_ttc_s: float = 4.0, usable_modalities: int = 2,
    friction_coefficient: float | None = None, minimum_friction: float = 0.25
) -> dict[str, Any]:
    """Analytic constant-relative-velocity TTC plus explicit water-depth gate."""
    p = _sequence(relative_position_m, "relative_position_m", 2)
    v = _sequence(relative_velocity_mps, "relative_velocity_mps", 2)
    if len(p) != 2 or len(v) != 2:
        raise ValueError("relative position and velocity must be 2D")
    depth, depth_limit, ttc_limit = (_finite(water_depth_m, "water_depth_m"),
        _finite(max_water_depth_m, "max_water_depth_m"), _finite(warning_ttc_s, "warning_ttc_s"))
    mu = None if friction_coefficient is None else _finite(friction_coefficient, "friction_coefficient")
    mu_limit = _finite(minimum_friction, "minimum_friction")
    if depth < 0 or depth_limit < 0 or ttc_limit < 0 or mu_limit < 0 or (mu is not None and mu < 0):
        raise ValueError("water depths, friction and TTC threshold must be nonnegative")
    if usable_modalities < 2:
        return {"status": "UNKNOWN", "time_to_collision_s": None, "hazard_supported": None,
                "reason": "insufficient_sensor_modalities"}
    distance = math.hypot(*p)
    closing = -(p[0]*v[0] + p[1]*v[1]) / max(distance, 1e-12)
    ttc = distance / closing if closing > 1e-12 else math.inf
    obstacle = ttc <= ttc_limit
    water = depth > depth_limit
    low_friction = mu is not None and mu < mu_limit
    return {"status": "KNOWN", "time_to_collision_s": ttc if math.isfinite(ttc) else None,
            "closing_speed_mps": max(0.0, closing), "obstacle_hazard": obstacle,
            "water_depth_hazard": water, "low_friction_hazard": low_friction,
            "hazard_supported": obstacle or water or low_friction,
            "limitation": "constant-velocity 2D screening model; not a vehicle dynamics or wading certification"}


def v02_asynchronous_evidence_reference(
    streams: dict[str, Sequence[dict[str, float]]], *, query_time_s: float,
    max_skew_s: float = 0.05, max_age_s: float = 0.25,
    minimum_streams: int = 2, contradiction_range: float = 0.6,
    risk_threshold: float = 0.5
) -> dict[str, Any]:
    """Nearest-timestamp alignment with health/age gates and contradiction abstention."""
    now, skew, age = _finite(query_time_s, "query_time_s"), _finite(max_skew_s, "max_skew_s"), _finite(max_age_s, "max_age_s")
    contradiction, threshold = _finite(contradiction_range, "contradiction_range"), _finite(risk_threshold, "risk_threshold")
    if min(skew, age, contradiction) < 0 or minimum_streams < 1 or not 0 <= threshold <= 1:
        raise ValueError("invalid asynchronous evidence configuration")
    selected = {}
    for name, samples in streams.items():
        valid = []
        for sample in samples:
            ts = _finite(sample["timestamp_s"], f"{name}.timestamp")
            value = _finite(sample["risk_score"], f"{name}.risk_score")
            if not 0 <= value <= 1 or sample.get("healthy", True) is not True:
                continue
            if abs(ts-now) <= skew and now-ts <= age:
                valid.append((abs(ts-now), ts, value))
        if valid:
            _, ts, value = min(valid)
            selected[name] = {"timestamp_s": ts, "risk_score": value, "skew_s": abs(ts-now)}
    scores = [v["risk_score"] for v in selected.values()]
    if len(scores) < minimum_streams:
        state, risk = "UNKNOWN", None
    elif max(scores)-min(scores) > contradiction:
        state, risk = "UNKNOWN", None
    else:
        risk = sum(scores)/len(scores)
        state = "RISK_SUPPORTED" if risk >= threshold else "NO_RISK_SUPPORTED"
    return {"status": state, "aligned_streams": selected, "risk_score": risk,
            "unknown_is_safe": False}


def _plane_z(plane: Sequence[float], x: float, y: float) -> float:
    a, b, c = _sequence(plane, "plane", 3)
    if len(plane) != 3:
        raise ValueError("plane must be [a,b,c] for z=a*x+b*y+c")
    return a*x + b*y + c


def m01_camera_ray_water_depth_reference(
    *, camera_origin_m: Sequence[float], ray_direction: Sequence[float],
    road_plane_abc: Sequence[float], water_plane_abc: Sequence[float],
    minimum_ray_z: float = 1e-8
) -> dict[str, Any]:
    """Intersect one calibrated world ray with road and water planes at shared x,y."""
    origin = _sequence(camera_origin_m, "camera_origin_m", 3)
    direction = _sequence(ray_direction, "ray_direction", 3)
    if len(origin) != 3 or len(direction) != 3:
        raise ValueError("camera origin and ray direction must be 3D")
    if abs(direction[2]) <= _finite(minimum_ray_z, "minimum_ray_z"):
        return {"status": "UNKNOWN", "water_depth_m": None, "reason": "ray_parallel_to_horizontal_datum"}
    road = _sequence(road_plane_abc, "road_plane_abc", 3)
    water = _sequence(water_plane_abc, "water_plane_abc", 3)
    # Solve ray z(t) = a*x(t)+b*y(t)+c independently for each surface.
    def intersect(plane):
        denom = direction[2] - plane[0]*direction[0] - plane[1]*direction[1]
        if abs(denom) <= 1e-12:
            return None
        t = (plane[0]*origin[0] + plane[1]*origin[1] + plane[2] - origin[2]) / denom
        if t <= 0:
            return None
        x, y = origin[0]+t*direction[0], origin[1]+t*direction[1]
        return x, y, origin[2]+t*direction[2]
    rp, wp = intersect(road), intersect(water)
    if rp is None or wp is None:
        return {"status": "UNKNOWN", "water_depth_m": None, "reason": "surface_not_intersected_in_front_of_camera"}
    # Compare both surfaces at the road intersection's shared world x,y datum.
    depth = _plane_z(water, rp[0], rp[1]) - rp[2]
    return {"status": "KNOWN" if depth >= 0 else "UNKNOWN",
            "water_depth_m": max(0.0, depth) if depth >= 0 else None,
            "road_intersection_m": rp, "water_ray_intersection_m": wp,
            "limitation": "requires calibrated camera ray and co-registered planar surfaces"}


def m02_two_wheel_dynamics_reference(
    *, speed_mps: float, path_curvature_per_m: float, friction_coefficient: float,
    maximum_lean_deg: float = 35.0, measured_lean_deg: float | None = None,
    sensor_healthy: bool = True
) -> dict[str, Any]:
    """Steady-state lean/friction demand for a constant-speed two-wheel turn."""
    speed = _finite(speed_mps, "speed_mps")
    curvature = _finite(path_curvature_per_m, "path_curvature_per_m")
    mu = _finite(friction_coefficient, "friction_coefficient")
    max_lean = _finite(maximum_lean_deg, "maximum_lean_deg")
    if speed < 0 or mu <= 0 or max_lean <= 0:
        raise ValueError("speed must be nonnegative, friction and lean limit positive")
    lateral_accel = speed*speed*abs(curvature)
    lean = math.degrees(math.atan2(lateral_accel, G))
    demand = lateral_accel / (mu*G)
    if not sensor_healthy:
        return {"status": "UNKNOWN", "predicted_lean_deg": lean, "friction_utilization": demand,
                "stable": None, "reason": "sensor_health_gate"}
    stable = lean <= max_lean and demand <= 1.0
    measured_error = None if measured_lean_deg is None else abs(_finite(measured_lean_deg, "measured_lean_deg") - lean)
    return {"status": "KNOWN", "predicted_lean_deg": lean, "lateral_acceleration_mps2": lateral_accel,
            "friction_utilization": demand, "stable": stable, "measured_lean_error_deg": measured_error,
            "limitation": "steady-state point-mass approximation; not a full rider/vehicle validation model"}


def h01_identity_free_sensor_reference(
    motion_energy_index: float, thermal_presence_index: float, door_event: bool,
    *, motion_threshold: float = 0.5, thermal_threshold: float = 0.5
) -> dict[str, Any]:
    """Identity-free sensor-only occupancy evidence rule; no tracking or biometrics."""
    motion = _finite(motion_energy_index, "motion_energy_index")
    thermal = _finite(thermal_presence_index, "thermal_presence_index")
    mt, tt = _finite(motion_threshold, "motion_threshold"), _finite(thermal_threshold, "thermal_threshold")
    if not 0 <= motion <= 1 or not 0 <= thermal <= 1 or not 0 <= mt <= 1 or not 0 <= tt <= 1:
        raise ValueError("presence indices and thresholds must be in [0, 1]")
    occupied = motion >= mt or thermal >= tt or bool(door_event)
    return {"status": "KNOWN", "occupancy_state": "occupied" if occupied else "unoccupied",
            "identity_fields_used": False, "persistent_tracking_used": False,
            "limitation": "simple identity-free sensor rule; not a privacy threat-model audit"}


def n01_handling_event_reference(
    *, orientation_pitch_deg: float, imu_accel_xyz_mps2: Sequence[float],
    imu_angular_speed_rad_s: float, contact_event: bool,
    contact_impulse_ns: float, payload_mass_kg: float
) -> dict[str, Any]:
    """Single-episode event classifier and impact-exposure recomputation."""
    pitch = _finite(orientation_pitch_deg, "orientation_pitch_deg")
    accel = _sequence(imu_accel_xyz_mps2, "imu_accel_xyz_mps2", 3)
    if len(accel) != 3:
        raise ValueError("imu_accel_xyz_mps2 must have exactly 3 values")
    omega = _finite(imu_angular_speed_rad_s, "imu_angular_speed_rad_s")
    impulse = _finite(contact_impulse_ns, "contact_impulse_ns")
    payload = _finite(payload_mass_kg, "payload_mass_kg")
    if omega < 0 or impulse < 0 or payload <= 0:
        raise ValueError("angular speed/impulse must be nonnegative and payload positive")
    horizontal_acceleration = abs(accel[0]) + abs(accel[1])
    if contact_event:
        event = "impact" if horizontal_acceleration > 0.05 else "set_down"
    elif pitch <= -20.0 and accel[2] > 0.5:
        event = "pickup"
    elif abs(pitch) >= 25.0 and omega >= 1.0:
        event = "tilt"
    elif omega > 0.08 or math.sqrt(accel[0]**2 + accel[1]**2) > 0.2:
        event = "rolling"
    else:
        event = "stationary"
    peak = math.sqrt(sum(v*v for v in accel)) + impulse / max(payload, 1.0)
    return {"status": "KNOWN", "event_type": event, "impact_event": bool(contact_event),
            "impact_exposure_index": peak,
            "limitation": "single-episode heuristic; temporal reconstruction requires synchronized time series"}


def n02_thermal_residual_reference(
    *, observed_temperature_c: float | None, healthy_reference_temperature_c: float,
    sensor_fault: bool, sensor_stale: bool, residual_threshold_c: float = 1.0
) -> dict[str, Any]:
    """Independent residual threshold against a separately supplied healthy RC trajectory."""
    if sensor_fault or sensor_stale or observed_temperature_c is None:
        return {"status": "UNKNOWN", "residual_c": None, "degradation_detectable": None}
    observed = _finite(observed_temperature_c, "observed_temperature_c")
    healthy = _finite(healthy_reference_temperature_c, "healthy_reference_temperature_c")
    threshold = _finite(residual_threshold_c, "residual_threshold_c")
    if threshold < 0:
        raise ValueError("residual_threshold_c must be nonnegative")
    residual = observed - healthy
    return {"status": "KNOWN", "residual_c": residual,
            "degradation_detectable": residual > threshold,
            "limitation": "residual screening only; the healthy trajectory and thermal parameters require independent calibration"}


def m01_rider_view_hazard_reference(
    *, water_depth_estimate_mm: float, water_current_estimate_mps: float,
    surface_visibility_estimate: float, camera_quality: float,
    water_surface_reference_known: bool
) -> dict[str, Any]:
    """Rider-view flood-hazard screening with explicit camera/reference abstention."""
    quality = _finite(camera_quality, "camera_quality")
    depth = _finite(water_depth_estimate_mm, "water_depth_estimate_mm")
    current = _finite(water_current_estimate_mps, "water_current_estimate_mps")
    visibility = _finite(surface_visibility_estimate, "surface_visibility_estimate")
    if not 0 <= quality <= 1 or depth < 0 or current < 0 or not 0 <= visibility <= 1:
        raise ValueError("invalid rider-view hazard inputs")
    if quality < 0.25 or not water_surface_reference_known:
        return {"status": "UNKNOWN", "hazard_state": None, "riding_authorized": False}
    hazard = depth > 100.0 or current > 0.7 or visibility < 0.25
    return {"status": "KNOWN", "hazard_state": "hazard" if hazard else "no_declared_hazard",
            "riding_authorized": False,
            "limitation": "synthetic screening threshold only; never authorizes riding or flood crossing"}


def m02_yaw_residual_reference(
    *, speed_mps: float, steering_fraction: float, friction_estimate: float,
    imu_yaw_rate_rad_s: float | None, imu_valid: bool, wheel_speed_valid: bool,
    residual_threshold_rad_s: float = 0.25
) -> dict[str, Any]:
    """Recompute two-wheel yaw reference and fault-aware residual from declared model."""
    speed = _finite(speed_mps, "speed_mps")
    steering = _finite(steering_fraction, "steering_fraction")
    friction = _finite(friction_estimate, "friction_estimate")
    threshold = _finite(residual_threshold_rad_s, "residual_threshold_rad_s")
    if speed < 0 or friction < 0 or threshold < 0:
        raise ValueError("speed, friction and threshold must be nonnegative")
    reference = speed * steering * max(friction, 0.05) / 0.32
    if not imu_valid or not wheel_speed_valid or imu_yaw_rate_rad_s is None:
        return {"status": "UNKNOWN", "reference_yaw_rate_rad_s": reference,
                "yaw_residual_rad_s": None, "anomaly": None}
    measured = _finite(imu_yaw_rate_rad_s, "imu_yaw_rate_rad_s")
    residual = abs(measured - reference)
    return {"status": "KNOWN", "reference_yaw_rate_rad_s": reference,
            "yaw_residual_rad_s": residual, "anomaly": residual > threshold,
            "limitation": "declared simplified yaw equation; not a full two-wheel dynamics or safety model"}


def audit_synthetic_record(topic_id: str, record: dict[str, Any]) -> dict[str, Any]:
    """Run a topic-mapped analytical candidate against one synthetic record.

    The generator's label is used only as a comparison target in this audit; it is
    never fed into the reference calculation. The result is synthetic consistency
    evidence, not independent physical truth.
    """
    inputs = record.get("inputs", {})
    gt = record.get("ground_truth", {})
    gt_status = gt.get("status", "UNKNOWN")
    gt_value = gt.get("value")
    result: dict[str, Any]
    if topic_id == "C01":
        result = c01_appearance_group_reference(inputs["visible_hue_deg"], inputs["saturation"],
            inputs["brightness"], inputs["surface_texture_index"])
        predicted = result.get("value")
    elif topic_id == "C02":
        intr = inputs["camera_intrinsics"]
        offsets = inputs["camera_lateral_offsets_m"]
        views = [{"camera_center_m": [offsets[v["view_id"]], 0.0, 0.0],
                  "pixel_u_px": v["u_px"], "pixel_v_px": v["v_px"]}
                 for v in inputs["projected_pixels"]]
        result = c02_multiview_triangulation_reference(views, fx_px=intr["fx_px"], fy_px=intr["fy_px"],
            cx_px=intr["cx_px"], cy_px=intr["cy_px"], max_rms_px=1.0)
        predicted = result.get("status") == "KNOWN"

        candidate_point = result.get("candidate_point_m")
        if candidate_point is not None and isinstance(gt.get("simulator_state"), dict):
            target = gt["simulator_state"].get("center_camera_m")
            if target:
                result["position_error_m"] = math.sqrt(sum((candidate_point[i]-target[i])**2 for i in range(3)))
                result["localization_valid_candidate"] = predicted
    elif topic_id == "S01":
        if not inputs.get("geometry_known", False):
            result = {"status": "UNKNOWN", "traversable": None}
        else:
            result = s01_traversability_reference(slope_deg=inputs["slope_deg"],
                roughness_index=inputs["roughness_index"], step_height_m=inputs["step_height_m"],
                footprint_clearance_m=inputs["footprint_clearance_m"],
                friction_coefficient=inputs["friction_coefficient"])
        predicted = ("traversable" if result.get("traversable") else "non_traversable") if result.get("traversable") is not None else None
    elif topic_id == "S02":
        if inputs.get("sensor_quality_indicator") != "NOMINAL":
            result = {"status": "UNKNOWN", "source_classes": []}
        else:
            result = s02_vibration_source_reference(inputs["measured_base_vertical_acceleration_mps2"],
                inputs["gait_phase_rad"], inputs["foot_contact_indicator"],
                sample_rate_hz=float(record.get("sample_rate_hz", 100.0)),
                residual_threshold_mps2=0.03, contact_threshold=0.002)
        predicted = result.get("source_classes")
    elif topic_id == "H01":
        result = h01_identity_free_sensor_reference(inputs["motion_energy_index"],
            inputs["thermal_presence_index"], inputs.get("door_event", False))
        predicted = result.get("occupancy_state")
    elif topic_id == "H02":
        flags = {k: bool(v) for k, v in inputs["observed_hazard_flags"].items()}
        result = h02_hazard_evidence_reference(flags, inputs["sensor_fault"], inputs["sensor_age_ms"],
            max_age_ms=1000.0, minimum_usable_modalities=3)
        predicted = {"HAZARD_SUPPORTED": "hazard_supported",
                     "NO_HAZARD_SUPPORTED": "no_hazard_supported"}.get(result.get("status"))
    elif topic_id == "N01":
        result = n01_handling_event_reference(orientation_pitch_deg=inputs["orientation_pitch_deg"],
            imu_accel_xyz_mps2=inputs["imu_accel_xyz_mps2"],
            imu_angular_speed_rad_s=inputs["imu_angular_speed_rad_s"],
            contact_event=inputs["contact_event"], contact_impulse_ns=inputs["contact_impulse_ns"],
            payload_mass_kg=inputs["payload_mass_kg"])
        predicted = result.get("event_type")
    elif topic_id == "N02":
        result = n02_thermal_residual_reference(
            observed_temperature_c=inputs.get("temperature_telemetry_c"),
            healthy_reference_temperature_c=inputs["healthy_reference_temperature_c"],
            sensor_fault=inputs["temperature_sensor_fault"],
            sensor_stale=inputs["temperature_sensor_stale"])
        predicted = result.get("degradation_detectable")
    elif topic_id == "V01":
        # Compare noisy sensor observations only when their uncertainty interval
        # lies wholly on one side of each latent-scene decision boundary.
        speed = max(float(inputs["ego_speed_measurement_mps"]), 0.1)
        distance = float(inputs["hazard_distance_measurement_m"])
        depth_mm = float(inputs["water_depth_measurement_mm"])
        friction = float(inputs["road_friction_estimate"])
        sigma_distance = 0.25 + 0.02 * distance
        sigma_speed = 0.15
        ttc = distance / speed
        sigma_ttc = math.sqrt((sigma_distance / speed) ** 2 +
                              (distance * sigma_speed / (speed * speed)) ** 2)
        ttc_state = ("hazard" if ttc < 3.0 - 3.0 * sigma_ttc else
                     "clear" if ttc > 3.0 + 2.0 * sigma_ttc else "uncertain")
        water_state = ("hazard" if depth_mm > 300.0 + 36.0 else
                       "clear" if depth_mm < 300.0 - 36.0 else "uncertain")
        friction_state = ("hazard" if friction < 0.25 - 0.075 else
                          "clear" if friction > 0.25 + 0.075 else "uncertain")
        base = v01_trajectory_water_hazard_reference(
            relative_position_m=[distance, 0.0], relative_velocity_mps=[-speed, 0.0],
            water_depth_m=depth_mm/1000.0, max_water_depth_m=0.3,
            warning_ttc_s=3.0, usable_modalities=int(inputs["usable_modality_count"]),
            friction_coefficient=friction, minimum_friction=0.25)
        definite_hazard = "hazard" in (ttc_state, water_state, friction_state)
        all_clear = all(state == "clear" for state in (ttc_state, water_state, friction_state))
        if base.get("status") != "KNOWN" or not (definite_hazard or all_clear):
            result = {**base, "status": "UNKNOWN", "hazard_supported": None,
                      "uncertainty_states": {"ttc": ttc_state, "water": water_state,
                                             "friction": friction_state},
                      "reason": "measurement_uncertainty_overlaps_decision_boundary"}
            predicted = None
        else:
            result = {**base, "uncertainty_states": {"ttc": ttc_state, "water": water_state,
                                                      "friction": friction_state}}
            predicted = "hazard" if definite_hazard else "no_declared_hazard"
    elif topic_id == "V02":
        quality, ages, estimates = inputs["modality_quality"], inputs["sensor_timestamp_age_s"], inputs["normalized_hazard_estimates"]
        streams = {name: [{"timestamp_s": -float(ages[name]), "risk_score": float(estimates[name]),
                           "healthy": float(quality[name]) >= 0.5}] for name in estimates}
        result = v02_asynchronous_evidence_reference(streams, query_time_s=0.0,
            max_skew_s=0.2, max_age_s=0.2, minimum_streams=3,
            contradiction_range=0.2, risk_threshold=0.5)
        predicted = ("hazard" if result.get("risk_score", 0.0) >= 0.5 else "no_declared_hazard") if result.get("status") in {"RISK_SUPPORTED","NO_RISK_SUPPORTED"} else None
    elif topic_id == "M01":
        depth = float(inputs["rider_view_water_depth_estimate_mm"])
        current = float(inputs["water_current_estimate_mps"])
        visibility = float(inputs["surface_visibility_estimate"])
        base = m01_rider_view_hazard_reference(
            water_depth_estimate_mm=depth,
            water_current_estimate_mps=current,
            surface_visibility_estimate=visibility,
            camera_quality=inputs["camera_quality"],
            water_surface_reference_known=inputs["water_surface_reference_known"])
        sigma_depth = float(inputs.get("depth_measurement_noise_sigma_mm", 8.0 + (1.0 - visibility) * 35.0))
        # Generator declares 8 mm + (1-visibility)*35 mm depth noise,
        # 0.08 m/s current noise and 0.04 visibility noise.
        depth_state = ("hazard" if depth > 100.0 + 3.0*sigma_depth else
                       "clear" if depth < 100.0 - 3.0*sigma_depth else "uncertain")
        current_state = ("hazard" if current > 0.7 + 0.24 else
                         "clear" if current < 0.7 - 0.24 else "uncertain")
        visibility_state = ("hazard" if visibility < 0.25 - 0.12 else
                            "clear" if visibility > 0.25 + 0.12 else "uncertain")
        states = (depth_state, current_state, visibility_state)
        definite_hazard = "hazard" in states
        all_clear = all(state == "clear" for state in states)
        if base.get("status") != "KNOWN" or not (definite_hazard or all_clear):
            result = {**base, "status": "UNKNOWN", "hazard_state": None,
                      "uncertainty_states": {"depth": depth_state, "current": current_state,
                                             "visibility": visibility_state},
                      "reason": "measurement_uncertainty_overlaps_decision_boundary"}
            predicted = None
        else:
            result = {**base, "uncertainty_states": {"depth": depth_state, "current": current_state,
                                                      "visibility": visibility_state}}
            predicted = "hazard" if definite_hazard else "no_declared_hazard"
    elif topic_id == "M02":
        result = m02_yaw_residual_reference(speed_mps=inputs["speed_mps"],
            steering_fraction=inputs["steering_fraction"], friction_estimate=inputs["surface_friction_estimate"],
            imu_yaw_rate_rad_s=inputs.get("imu_yaw_rate_rad_s"), imu_valid=inputs["imu_valid"],
            wheel_speed_valid=inputs["wheel_speed_valid"])
        predicted = ("detected" if result.get("anomaly") else "not_detected") if result.get("status") == "KNOWN" else None
    else:
        raise ValueError(f"unsupported topic_id: {topic_id}")

    ref_status = result.get("status", "UNKNOWN")
    if topic_id in {"H02", "V02"} and ref_status in {"HAZARD_SUPPORTED", "NO_HAZARD_SUPPORTED", "RISK_SUPPORTED", "NO_RISK_SUPPORTED"}:
        ref_status = "KNOWN"
    comparable = ref_status == "KNOWN" and gt_status == "KNOWN" and predicted is not None
    agreement = None
    if comparable:
        if topic_id == "S02":
            truth = set((gt_value or {}).get("source_classes_present", []))
            predicted_set = {"gait"}
            for source in (predicted or []):
                if source == "terrain_excitation":
                    predicted_set.add("terrain_excitation")
                elif source == "robot_or_unmodelled_anomaly":
                    predicted_set.add("robot_anomaly")
                elif source == "gait_or_nominal_residual":
                    predicted_set.add("gait")
            agreement = truth == predicted_set
            result["source_set_jaccard"] = (len(truth & predicted_set) / len(truth | predicted_set)) if truth | predicted_set else 1.0
        elif topic_id == "C02":
            agreement = predicted is (gt_value or {}).get("localization_valid")
        elif topic_id == "N01":
            agreement = predicted == (gt_value or {}).get("event_type")
        elif topic_id in {"M01", "V01"}:
            agreement = predicted == (gt_value or {}).get("hazard_state")
        elif topic_id == "V02":
            agreement = predicted == (gt_value or {}).get("risk_state")
        elif topic_id == "N02":
            truth = (gt_value or {}).get("degradation_detectable_from_telemetry")
            agreement = predicted is truth
        elif topic_id == "M02":
            truth = (gt_value or {}).get("anomaly")
            agreement = predicted == truth
        else:
            agreement = predicted == gt_value
    return {"topic_id": topic_id, "reference_status": ref_status, "ground_truth_status": gt_status,
            "evaluable": comparable, "agreement": agreement, "prediction": predicted,
            "reference_result": result}


