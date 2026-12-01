from typing import List, Dict

class VerificationPolicy:
    @staticmethod
    def should_verify(evaluations: List[Dict], misconceptions_detected: bool = False, sampling_rate: float = 0.1) -> bool:
        """
        Determines whether secondary provider verification is required.
        """
        # Trigger if any evaluation is uncertain, requires verification, or evidence validation failed
        for ev in evaluations:
            if ev.get("label") == "UNCERTAIN":
                return True
            if ev.get("requires_verification", False):
                return True
            if ev.get("evidence_valid") is False:
                return True

        if misconceptions_detected:
            return True

        return False
