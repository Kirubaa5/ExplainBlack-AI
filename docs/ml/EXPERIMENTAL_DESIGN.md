# Experimental Design

Date: 2026-12-01

## 1. Evaluation Metrics & Protocol
* **Imbalance Macro F1 per Label:** Evaluating performance across `demonstrated`, `contradicted`, `not_demonstrated`, and `uncertain` labels using macro-averaged F1 to handle class imbalance.
* **Evidence Validity & Accuracy/Coverage Errors:** Measuring whether extracted evidence spans correctly correspond to student transcript text, tracking coverage and accuracy error rates.
* **Calibration & Epistemic Uncertainty:** Calculating Expected Calibration Error (ECE) and Brier scores to ensure confidence metrics reflect true predictive reliability.
* **Latency and Cost Tracking:** Monitoring token usage, API round-trip latency, and estimated cost per student evaluation turn.

## 2. Integrity Constraints
* No superiority assumptions or invented datasets/results. All experiments report empirical findings against established benchmarks.
