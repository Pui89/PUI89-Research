import unittest
from research_tools.audit_h02_evidence_outcomes import audit_rows, COVERAGE, FAMILIES
from research_tools.integrated_synthetic_baseline import _label, _features

def make(latent, status, value, mode_by_sensor=None, estimate_by_sensor=None, conflict=False):
    modes = mode_by_sensor or {n:"none" for n in COVERAGE}
    estimates = estimate_by_sensor or {n:False for n in COVERAGE}
    truth = {n:(modes[n] != "none") for n in COVERAGE}
    scores = {n:(.2 if estimates[n] else .8) for n in COVERAGE}
    flags = {n:{family:False for family in COVERAGE[n]} for n in COVERAGE}
    if latent:
        for family in FAMILIES:
            observers=[n for n in COVERAGE if family in COVERAGE[n]]
            for n in observers: flags[n][family]=True
    if conflict:
        flags["water"]["water_leak"]=True
        flags["humidity"]["water_leak"]=False
    usable=[n for n in COVERAGE if not estimates[n]]
    by_family={f:sum(f in COVERAGE[n] for n in usable) for f in FAMILIES}
    conflict_map={f:False for f in FAMILIES}
    if conflict: conflict_map["water_leak"]=True
    return {"topic_code":"H02","data_class":"SYNTHETIC",
      "inputs":{"sensor_fault":estimates,"sensor_health_score":scores,"sensor_quality":{n:.9 for n in COVERAGE},
        "sensor_age_ms":{n:10 for n in COVERAGE},"sensor_coverage":{n:list(v) for n,v in COVERAGE.items()},
        "observed_hazard_flags":flags,"usable_sensor_count":len(usable),"usable_sensor_count_by_family":by_family,
        "cross_sensor_conflict":conflict,"cross_sensor_conflict_by_family":conflict_map},
      "ground_truth":{"status":status,"value":value,"evaluation_reference":{"latent_hazard_present":latent,
        "hazard_families":{f:latent for f in FAMILIES},
        "sensor_fault_mode":modes,"sensor_fault_truth":truth}}}

class H02EvidenceAuditTests(unittest.TestCase):
    def test_rule_and_latent_outcome_metrics(self):
        rows=[make(True,"KNOWN","hazard_supported"),make(False,"KNOWN","no_hazard_supported")]
        result=audit_rows(rows,7)
        self.assertEqual(result["deterministic_rule"]["all_record_state_accuracy"],1.0)
        self.assertEqual(result["known_confusion_vs_latent_hazard"]["tp"],1)
        self.assertEqual(result["known_confusion_vs_latent_hazard"]["tn"],1)
    def test_fault_diagnostic_misses_and_false_alarms_are_reported(self):
        modes={n:"none" for n in COVERAGE}; estimates={n:False for n in COVERAGE}
        modes["water"]="false_positive"; estimates["water"]=False
        modes["smoke"]="none"; estimates["smoke"]=True
        row=make(False,"UNKNOWN",None,modes,estimates)
        result=audit_rows([row],7)
        self.assertGreater(result["fault_diagnostic"]["fn"],0)
        self.assertGreater(result["fault_diagnostic"]["fp"],0)
    def test_conflict_is_not_allowed_to_be_known(self):
        row=make(True,"KNOWN","hazard_supported",conflict=True)
        with self.assertRaises(ValueError): audit_rows([row],7)
    def test_oracle_truth_input_is_rejected(self):
        row=make(True,"KNOWN","hazard_supported")
        row["inputs"]["sensor_fault_truth"]={n:False for n in COVERAGE}
        with self.assertRaises(ValueError): audit_rows([row],7)

    def test_supervised_hazard_target_uses_latent_truth_even_when_evidence_unknown(self):
        row=make(True,"UNKNOWN",None)
        self.assertEqual(_label(row,"H02"),"hazard_present")
        row=make(False,"UNKNOWN",None)
        self.assertEqual(_label(row,"H02"),"no_hazard")

    def test_latent_hazard_ground_truth_is_not_in_model_feature_vector(self):
        row=make(True,"UNKNOWN",None)
        features=_features(row)
        self.assertFalse(any("latent_hazard" in key or "evaluation_reference" in key for key in features))

if __name__=="__main__": unittest.main()
