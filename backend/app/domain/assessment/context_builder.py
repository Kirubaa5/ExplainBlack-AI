from typing import List, Dict

def build_reference_context(concept_definitions: Dict[str, Dict]) -> str:
    lines = []
    for cid, cdata in concept_definitions.items():
        lines.append(f"- Concept ID: {cid}")
        lines.append(f"  Definition: {cdata.get('definition', '')}")
        for ref in cdata.get('reference_explanations', []):
            lines.append(f"  Reference Explanation: {ref}")
        for m in cdata.get('misconceptions', []):
            lines.append(f"  Known Misconception: {m.get('example')} -> Correction: {m.get('correction')}")
    return "\n".join(lines)
