#!/usr/bin/env python3
"""Leakage-aware classical baseline for the integrated PUI89 synthetic schema.

UNKNOWN labels are excluded from supervised scoring and coverage is reported.
Simulator/latent/true-state fields are excluded from model inputs. Model fitting
requires an explicit SYNTHETIC_ONLY acknowledgement.
"""
from __future__ import annotations
import argparse, hashlib, json, math, time, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from research_tools.statistical_evaluation import bootstrap_mean_ci, confusion_matrix

TARGET_FIELDS = {
    "C01": None, "C02": "localization_valid", "S01": None,
    "S02": "robot_anomaly", "H01": None, "H02": None,
    "N01": "event_type", "N02": "degradation_state", "V01": "hazard_state",
    "V02": "risk_state", "M01": "hazard_state", "M02": "anomaly",
}
FORBIDDEN_FEATURE_TOKENS = (
    "simulator", "latent", "ground_truth", "true_", "target_center",
    "target_geometry", "cooling_degradation_injected", "event_state",
    "event_timestamp", "scene_water_depth", "scene_friction",
    "scene_current", "scene_visibility", "robot_component_simulator",