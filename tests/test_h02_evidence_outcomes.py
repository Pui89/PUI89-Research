import unittest
from research_tools.audit_h02_evidence_outcomes import audit_rows

def make(latent, status, value):
    return {"topic_code":"H02","data_class":"SYNTHETIC",
      "inputs":{"sensor_fault":{"water":False},"sensor_quality":{"water":.9},"sensor_age_ms":{"water":10},"observed_hazard_flags":{"water":latent}},
      "ground_truth":{"status":status,"value":value,"evaluation_reference":{"latent_hazard_present":latent,"sensor_fault_mode":{"water":"none"}}}}

class H02EvidenceAuditTests(unittest.TestCase):
    def test_confusion_and_abstention(self):
        r=audit_rows([make(True,"KNOWN","hazard_supported"),make(False,"KNOWN","no_hazard_supported"),make(True,"UNKNOWN",None)],7)
        self.assertEqual(r["confusion_vs_latent_hazard"]["tp"],1)
        self.assertEqual(r["confusion_vs_latent_hazard"]["tn"],1)
        self.assertEqual(r["unknown_by_latent_state"]["hazard_present"],1)
    def test_oracle_input_leakage_rejected(self):
        r=make(True,"KNOWN","hazard_supported"); r["inputs"]["latent_hazard_present"]=True
        with self.assertRaises(ValueError): audit_rows([r],7)
    def test_conflict_known_rejected(self):
        r=make(True,"KNOWN","hazard_supported")
        r["inputs"].update({"sensor_fault":{"water":False,"smoke":False},"sensor_quality":{"water":.9,"smoke":.9},
          "sensor_age_ms":{"water":10,"smoke":10},"observed_hazard_flags":{"water":True,"smoke":False}})
        r["ground_truth"]["evaluation_reference"]["sensor_fault_mode"]={"water":"none","smoke":"none"}
        with self.assertRaises(ValueError): audit_rows([r],7)

if __name__=="__main__": unittest.main()
