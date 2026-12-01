from typing import List, Dict, Optional

def generate_feedback(evaluations: List[Dict], coverage_score: Optional[float], accuracy_score: Optional[float]) -> str:
    demonstrated = [ev["concept_id"] for ev in evaluations if ev["label"] == "DEMONSTRATED"]
    contradicted = [ev["concept_id"] for ev in evaluations if ev["label"] == "CONTRADICTED"]
    not_demo = [ev["concept_id"] for ev in evaluations if ev["label"] in ("NOT_DEMONSTRATED", "UNCERTAIN")]

    parts = []
    if coverage_score is not None:
        parts.append(f"Coverage Score: {coverage_score}%.")
    if accuracy_score is not None:
        parts.append(f"Accuracy Score: {accuracy_score}%.")

    if demonstrated:
        parts.append(f"Great job demonstrating clear understanding of: {', '.join(demonstrated)}.")
    if contradicted:
        parts.append(f"Pay closer attention to corrected principles for: {', '.join(contradicted)}.")
    if not_demo:
        parts.append(f"Further explanation is needed for: {', '.join(not_demo)}.")

    return " ".join(parts) if parts else "Thank you for your explanation. Review the core concepts and try again."
