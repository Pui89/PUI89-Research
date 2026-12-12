"""Small pure-Python CPU MLP backend; no external framework or pretrained weights."""
from __future__ import annotations
from math import exp, sqrt
from .backend_registry import BackendDescriptor, BackendRegistry
from .pipeline_contracts import PipelineBlocked

def _tanh(x):
    x=max(-30.0,min(30.0,x))
    return (exp(2*x)-1)/(exp(2*x)+1)

def _softmax(values):
    m=max(values); ex=[exp(max(-60.0,v-m)) for v in values]; s=sum(ex)
    return [v/s for v in ex]

class CpuMlpAdapter:
    """One-hidden-layer MLP trained with deterministic SGD/backprop on CPU."""
    def __init__(self,family):
        self.family=family
        self.regression=(family=="depth")
        self.descriptor=BackendDescriptor(
            backend_id=f"pui89.dnn.{family}.mlp.v1",family=family,
            task_types=("regression",) if self.regression else ("classification",),
            framework="PUI89 pure-Python MLP",model_revision="mlp-tanh-sgd-v1",
            model_license="PUI89-INTERNAL-BASELINE",commercial_use_verified=True,
            origin_control_verified=True,runtime_profile="CPU_ONLY_NO_NETWORK_NO_EXTERNAL_WEIGHTS")
    def _rows(self,records):
        if self.family in ("video","segmentation","temporal"):
            from .cpu_baseline_adapters import _examples
            return _examples(self.family,records)
        from .extended_cpu_adapters import _features
        rows=[]
        for r in records:
            y=r.get("target") if self.regression else r.get("label")
            if y is None: raise PipelineBlocked(f"{self.family}:target_required")
            rows.append((_features(self.family,r),float(y) if self.regression else y))
        return rows
    def _forward(self,x,model):
        h=[_tanh(model["b1"][j]+sum(x[i]*model["w1"][i][j] for i in range(len(x))))
           for j in range(model["hidden_size"])]
        z=[model["b2"][k]+sum(h[j]*model["w2"][j][k] for j in range(len(h)))
           for k in range(model["output_size"])]
        return h,([z[0]] if self.regression else _softmax(z))
    def train(self,train_records,validation_records,config):
        rows=self._rows(train_records)
        if not rows: raise PipelineBlocked(f"{self.family}:nonempty_training_split_required")
        dims={len(x) for x,_ in rows}
        if len(dims)!=1: raise PipelineBlocked("mlp_feature_dimension_mismatch")
        labels=[] if self.regression else sorted({y for _,y in rows},key=str)
        if not self.regression and len(labels)<2: raise PipelineBlocked("mlp_requires_two_classes")
        hidden=max(2,min(int((config or {}).get("hidden_size",8)),64))
        output=1 if self.regression else len(labels)
        n=len(rows[0][0])
        w1=[[(((i+1)*(j+3)*7)%17-8)*0.015 for j in range(hidden)] for i in range(n)]
        w2=[[(((j+2)*(k+5)*11)%19-9)*0.015 for k in range(output)] for j in range(hidden)]
        model={"backend_id":self.descriptor.backend_id,"family":self.family,"regression":self.regression,
               "feature_dimension":n,"hidden_size":hidden,"output_size":output,"labels":labels,
               "w1":w1,"b1":[0.0]*hidden,"w2":w2,"b2":[0.0]*output}
        lr=float((config or {}).get("learning_rate",0.02)); epochs=max(1,min(int((config or {}).get("epochs",40)),500))
        if lr<=0 or lr>1: raise PipelineBlocked("mlp_learning_rate_out_of_range")
        for _ in range(epochs):
            for x,y in rows:
                h,p=self._forward(x,model)
                target=[float(y)] if self.regression else [1.0 if y==label else 0.0 for label in labels]
                delta=[p[k]-target[k] for k in range(output)]
                old_w2=[row[:] for row in model["w2"]]
                for j in range(hidden):
                    for k in range(output): model["w2"][j][k]-=lr*delta[k]*h[j]
                for k in range(output): model["b2"][k]-=lr*delta[k]
                for j in range(hidden):
                    dh=sum(delta[k]*old_w2[j][k] for k in range(output))*(1-h[j]*h[j])
                    for i in range(n): model["w1"][i][j]-=lr*dh*x[i]
                    model["b1"][j]-=lr*dh
        model["training"]={"sample_count":len(rows),"epochs":epochs,"learning_rate":lr}
        val=self._rows(validation_records)
        if val: model["validation"]=self._metrics(model,val)
        return model
    def _predict(self,model,x):
        if len(x)!=model["feature_dimension"]: raise PipelineBlocked("mlp_inference_dimension_mismatch")
        _,p=self._forward(x,model)
        return p[0] if self.regression else model["labels"][max(range(len(p)),key=lambda i:p[i])]
    def _metrics(self,model,rows):
        pred=[self._predict(model,x) for x,_ in rows]; truth=[y for _,y in rows]
        if self.regression:
            err=[p-y for p,y in zip(pred,truth)]
            return {"mae":sum(abs(e) for e in err)/len(err),"rmse":sqrt(sum(e*e for e in err)/len(err))}
        return {"accuracy":sum(p==y for p,y in zip(pred,truth))/len(truth),"sample_count":len(truth)}
    def evaluate(self,model_artifact,test_records,metrics):
        rows=self._rows(test_records)
        if not rows: raise PipelineBlocked(f"{self.family}:nonempty_test_split_required")
        result=self._metrics(model_artifact,rows); result["sample_count"]=len(rows)
        return result

def register_mlp_backends(registry):
    for family in ("video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion"):
        registry.register(CpuMlpAdapter(family))
    return registry
