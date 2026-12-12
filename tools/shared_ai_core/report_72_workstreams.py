#!/usr/bin/env python3
"""Generate honest readiness/evaluation coverage for six products × twelve topics."""
import argparse,csv,json
from pathlib import Path
PRODUCTS = [
("PR01","Coconut Harvest AI"),("PR02","PUI89 Sentinel"),("PR03","AI HOME"),
("PR04","AI NOMAD"),("PR05","PUI89 AI Global SUV"),("PR06","PUI89 AI Step-Through Scooter")]
TOPICS = [
("P01","Detection & recognition"),("P02","Segmentation & boundaries"),
("P03","Metric geometry & 3D"),("P04","Spatial reasoning & localization"),
("P05","Temporal perception & tracking"),("P06","Sensor fusion"),
("P07","Uncertainty, OOD & failure detection"),("P08","Adverse conditions & robustness"),
("P09","Physical interaction & action context"),("P10","Safety, privacy & human-aware operation"),
("P11","Generalisation, data integrity & provenance"),("P12","Decision quality & system-level outcomes")]
def build():
    rows=[]
    for pi,product in PRODUCTS:
        for topic,title in TOPICS:
            rows.append({"workstream_id":f"{pi}-{topic}","product_id":pi,"product":product,
             "topic_id":topic,"topic":title,"pipeline_families":"PF-01;PF-02;PF-03;PF-04;PF-05;PF-06",
             "sensor_fusion":"PF-07","data_gate":"D7_BLOCKED_NO_APPROVED_ASSETS",
             "training_status":"NOT_RUN","evaluation_status":"NOT_RUN",
             "synthetic_contract_tests":"AVAILABLE_NOT_PRODUCT_VALIDATION",
             "real_data_metrics":None,"product_validation":"NOT_VALIDATED"})
    return rows
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    rows=build();a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open("x",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print(json.dumps({"products":6,"topics":12,"workstreams":len(rows),
     "training":"NOT_RUN","real_data_metrics":"NONE","report":str(a.out)},indent=2))
if __name__=="__main__": main()
