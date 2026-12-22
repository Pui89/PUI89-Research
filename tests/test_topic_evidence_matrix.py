import importlib.util
from pathlib import Path
MODULE = Path(__file__).parents[1] / "tools" / "data_intake" / "build_topic_evidence_matrix.py"
spec = importlib.util.spec_from_file_location("topic_matrix", MODULE)
matrix = importlib.util.module_from_spec(spec); spec.loader.exec_module(matrix)

def test_full_portfolio_matrix_has_72_rows():
    assert len(matrix.PRODUCT_TOPICS) == 6
    assert sum(len(v) for v in matrix.PRODUCT_TOPICS.values()) == 12

def test_candidate_is_not_automatically_enough(tmp_path):
    p = tmp_path / "candidates.csv"
    p.write_text("candidate_id,product,topics,candidate,preliminary_status,commercial_rights,source\nX1,Coconut Harvest AI,P01,Example,HOLD,UNVERIFIED,https://example.org/data\n")
    report = matrix.build_matrix(p)
    row = next(x for x in report["matrix"] if x["topic"] == "P01")
    assert row["candidate_count"] == 1 and row["evidence_status"] == "NOT_ENOUGH"
    assert report["summary"]["training_approved"] == 0

def test_missing_candidate_remains_not_enough(tmp_path):
    p = tmp_path / "empty.csv"
    p.write_text("candidate_id,product,topics,candidate,preliminary_status,commercial_rights,source\n")
    report = matrix.build_matrix(p)
    assert all(x["evidence_status"] == "NOT_ENOUGH" for x in report["matrix"])
    assert all(x["candidate_count"] == 0 for x in report["matrix"])

def test_duplicate_candidate_id_is_reported(tmp_path):
    p = tmp_path / "dup.csv"
    p.write_text("candidate_id,product,topics,candidate,preliminary_status,commercial_rights,source\nX1,Coconut Harvest AI,P01,One,HOLD,UNVERIFIED,u1\nX1,Coconut Harvest AI,P02,Two,HOLD,UNVERIFIED,u2\n")
    assert matrix.build_matrix(p)["candidate_parse_errors"][0]["code"] == "MISSING_OR_DUPLICATE_CANDIDATE_ID"

def test_unknown_topic_is_reported(tmp_path):
    p = tmp_path / "bad.csv"
    p.write_text("candidate_id,product,topics,candidate,preliminary_status,commercial_rights,source\nX1,Coconut Harvest AI,P99,One,HOLD,UNVERIFIED,u1\n")
    assert any(x["code"] == "UNKNOWN_TOPIC" for x in matrix.build_matrix(p)["candidate_parse_errors"])
