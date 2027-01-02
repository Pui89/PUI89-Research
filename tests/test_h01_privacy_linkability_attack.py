from research_tools.h01_privacy_linkability_attack import make_schedule, session, linkability, HOUSEHOLDS
import random

def test_schedule_has_expected_shape():
    p=make_schedule(random.Random(1))
    assert len(p)==24 and all(0<=v<=1 for v in p)

def test_session_uses_no_identity_fields():
    s=session(random.Random(2),[.5]*24,0.1)
    assert set(s)=={'truth','motion','thermal','door','score','pred'}
    assert len(s['score'])==24

def test_linkability_random_baseline_is_one_over_households():
    refs={i:{'score':[float(i)]*24} for i in range(HOUSEHOLDS)}
    queries={i:[{'score':[float(i)]*24}] for i in range(HOUSEHOLDS)}
    m=linkability(refs,queries)
    assert m['top1_accuracy']==1.0 and m['random_top1']==0.01
