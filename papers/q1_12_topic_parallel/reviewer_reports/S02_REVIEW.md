# Independent-style Reviewer Report — S02

**Manuscript:** Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies  
**Review outcome:** Major revision; novelty and source-separation claims on HOLD.

**Strengths.** The manuscript identifies terrain excitation and robot/system anomalies as distinct sources and acknowledges inverse-crime risk in synthetic signal generation.

**Major issues.** The current classifier is below majority in seven of ten seeds (approximately 63.6% accuracy and 62.2% macro-F1). Classification does not establish source reconstruction. The generator may leak source identity through shared latent variables. There is no independent physical vibration dataset.

**Evidence status.** Synthetic signal generator and weak classification baseline; no physical source-separation evidence.

**Required next work.** Independently generate components, mix after generation, use counterfactual source changes, test unseen transfer functions, report signal reconstruction metrics, and validate with synchronized instrumented robot signals.

**Recommendation.** Major revision. No diagnostic or physical fault-separation claim is established.
