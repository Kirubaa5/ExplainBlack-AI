from typing import Optional, Dict

class ConfidenceCalibrationService:
    @staticmethod
    def evaluate_calibration(confidence: float, performance: Optional[float]) -> Dict:
        if performance is None:
            return {
                "calibration_gap": None,
                "calibration_status": "INSUFFICIENT_EVIDENCE"
            }

        gap = round(confidence - performance, 2)
        if gap > 10.0:
            status = "OVERESTIMATED"
        elif gap < -10.0:
            status = "UNDERESTIMATED"
        else:
            status = "ALIGNED"

        return {
            "calibration_gap": gap,
            "calibration_status": status
        }
