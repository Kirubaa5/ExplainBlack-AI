"""Offline JSON Schema and semantic validation; no imports or provider calls."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def validate_content(root: Path = ROOT) -> tuple[int, int]:
    kb = root / "knowledge_base"
    schema = json.loads((kb / "schemas/topic.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    topics = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((kb / "subjects").glob("*/*.json"))]
    if not topics:
        raise ValueError("no content fixtures")
    seen: set[str] = set()
    concepts: dict[str, dict] = {}
    for topic in topics:
        validator.validate(topic)
        for key in [topic["topic_id"], *[c["concept_id"] for c in topic["concepts"]],
                    *[q["question_id"] for q in topic["questions"]],
                    *[c["challenge_id"] for c in topic["challenges"]],
                    *[m["misconception_id"] for c in topic["concepts"] for m in c["misconceptions"]]]:
            if key in seen:
                raise ValueError(f"duplicate content key: {key}")
            seen.add(key)
        local = {c["concept_id"] for c in topic["concepts"]}
        concepts.update({c["concept_id"]: c for c in topic["concepts"]})
        for item in topic["questions"] + topic["challenges"]:
            if not set(item["target_concept_ids"]).issubset(local):
                raise ValueError("question/challenge target not in topic")
    visited: set[str] = set()
    active: set[str] = set()

    def visit(key: str) -> None:
        if key not in concepts:
            raise ValueError(f"unknown prerequisite: {key}")
        if key in active:
            raise ValueError(f"prerequisite cycle: {key}")
        if key in visited:
            return
        active.add(key)
        for parent in concepts[key]["prerequisite_ids"]:
            visit(parent)
        active.remove(key)
        visited.add(key)

    for key in concepts:
        visit(key)
    manifest = json.loads((kb / "curriculum.json").read_text(encoding="utf-8"))
    planned = {t["topic_id"] for s in manifest["subjects"] for t in s["topics"]}
    if len(planned) != 30 or len(manifest["subjects"]) != 3:
        raise ValueError("initial curriculum must plan 3 subjects and 30 unique topics")
    if not {t["topic_id"] for t in topics}.issubset(planned):
        raise ValueError("fixture topic absent from curriculum")
    return len(topics), len(concepts)


if __name__ == "__main__":
    topics, concepts = validate_content()
    print(f"PASS: {topics} draft topic fixtures, {concepts} concepts; curriculum is planned, not complete.")
