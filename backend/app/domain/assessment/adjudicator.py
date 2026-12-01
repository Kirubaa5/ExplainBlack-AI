from typing import Dict, List

def adjudicate_evaluations(primary_evals: List[Dict], secondary_evals: List[Dict]) -> List[Dict]:
    """
    Adjudicates primary and secondary provider evaluations.
    """
    secondary_map = {ev["concept_id"]: ev for ev in secondary_evals}
    final_evals = []

    for p_ev in primary_evals:
        cid = p_ev["concept_id"]
        s_ev = secondary_map.get(cid)

        if not s_ev:
            final_evals.append(p_ev)
            continue

        # If both agree on label
        if p_ev["label"] == s_ev["label"]:
            final_evals.append(p_ev)
            continue

        # If primary claims demonstrated/contradicted but evidence validation failed
        if p_ev.get("evidence_valid") is False:
            p_ev["label"] = "UNCERTAIN"
            final_evals.append(p_ev)
            continue

        # Unresolved semantic disagreement -> mark uncertain
        if p_ev["label"] != s_ev["label"]:
            p_ev["label"] = "UNCERTAIN"
            p_ev["explanation"] += f" (Adjudicated uncertain due to primary/secondary disagreement: primary={p_ev['label']}, secondary={s_ev['label']})"
            final_evals.append(p_ev)
            continue

        final_evals.append(p_ev)

    return final_evals
