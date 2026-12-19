"""Deterministic two-node thermal source-separation feasibility probe.

Standard library only. This is a synthetic mathematical diagnostic, not a
calibrated sensor model or a product detector.
"""
import math

DT = 1.0
STEPS = 180


def simulate(event_amp=0.0, payload_heat=0.0, sensor_set="case+payload"):
    # Declared toy parameters; arbitrary normalized units, not physical specs.
    c_case, c_payload = 18.0, 55.0
    g_ambient, g_link = 0.16, 0.075
    t_case = t_payload = 0.0
    out = []
    for k in range(STEPS):
        # Same known 45-step pulse deliberately stresses source separation.
        pulse = 1.0 if 45 <= k < 90 else 0.0
        ambient = event_amp * pulse
        q_payload = payload_heat * pulse
        d_case = (g_ambient * (ambient - t_case) + g_link * (t_payload - t_case)) / c_case
        d_payload = (g_link * (t_case - t_payload) + q_payload) / c_payload
        t_case += DT * d_case
        t_payload += DT * d_payload
        if sensor_set in ("case", "case+payload"):
            out.append(t_case)
        if sensor_set == "case+payload":
            out.append(t_payload)
    return out


def sensitivity(sensor_set, eps=1e-4):
    base = simulate(sensor_set=sensor_set)
    cols = []
    for event_amp, payload_heat in ((eps, 0.0), (0.0, eps)):
        perturbed = simulate(event_amp, payload_heat, sensor_set)
        cols.append([(b-a)/eps for a, b in zip(base, perturbed)])
    return cols


def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(x*x for x in b))
    return abs(dot)/(na*nb) if na and nb else 1.0


def gram_schmidt_rank(cols, tol=1e-7):
    basis = []
    for col in cols:
        v = list(col)
        original = math.sqrt(sum(x*x for x in v))
        if original == 0:
            continue
        for q in basis:
            projection = sum(x*y for x, y in zip(v, q))
            v = [x-projection*y for x, y in zip(v, q)]
        norm = math.sqrt(sum(x*x for x in v))
        if norm > tol * original:
            basis.append([x/norm for x in v])
    return len(basis)


def assess(sensor_set):
    cols = sensitivity(sensor_set)
    rank = gram_schmidt_rank(cols)
    similarity = cosine(*cols) if all(cols) else 1.0
    condition = math.sqrt((1+similarity)/(1-similarity)) if similarity < 1 else "infinite"
    return {
        "sensor_configuration": sensor_set,
        "unknown_sources": ["environment_event_amplitude", "payload_heat_amplitude"],
        "sensitivity_rank": rank,
        "required_rank": 2,
        "absolute_column_cosine": round(similarity, 6),
        "normalized_sensitivity_condition_number": round(condition, 6) if isinstance(condition, float) else condition,
        "decision": "IDENTIFIABLE_IN_TOY_MODEL" if rank == 2 else "UNKNOWN_NON_IDENTIFIABLE",
    }


def run_cases():
    return [assess("case"), assess("case+payload"), assess("none")]


def main():
    cases = run_cases()
    for item in cases:
        print(item)
    print("LIMITATION: local finite-difference rank for a declared two-node toy model only; not physical calibration or proof of real-world identifiability.")
    if not (cases[0]["sensitivity_rank"] == 2 and cases[1]["sensitivity_rank"] == 2
            and cases[2]["decision"] == "UNKNOWN_NON_IDENTIFIABLE"):
        raise SystemExit("Unexpected rank pattern; inspect model assumptions before proceeding.")


if __name__ == "__main__":
    main()
