from typing import Optional, List, Dict

def calculate_scores(evaluations: List[Dict], concept_weights: Dict[str, float], required_concept_ids: List[str]) -> tuple[Optional[float], Optional[float]]:
    """
    coverage = 100 * demonstrated_weight / required_weight
    accuracy = 100 * demonstrated_weight / (demonstrated_weight + contradicted_weight)
    Returns (coverage_score, accuracy_score)
    """
    required_weight = sum(concept_weights.get(cid, 1.0) for cid in required_concept_ids)

    demonstrated_weight = 0.0
    contradicted_weight = 0.0

    for eval_item in evaluations:
        cid = eval_item.get("concept_id")
        label = eval_item.get("label")
        weight = concept_weights.get(cid, 1.0)

        if label == "DEMONSTRATED":
            demonstrated_weight += weight
        elif label == "CONTRADICTED":
            contradicted_weight += weight

    coverage_score = None
    if required_weight > 0:
        coverage_score = round(100.0 * demonstrated_weight / required_weight, 2)

    accuracy_denominator = demonstrated_weight + contradicted_weight
    accuracy_score = None
    if accuracy_denominator > 0:
        accuracy_score = round(100.0 * demonstrated_weight / accuracy_denominator, 2)

    return coverage_score, accuracy_score
