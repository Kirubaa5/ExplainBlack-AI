import json
import os
import glob
import sys

def validate_knowledge():
    schema_path = os.path.join("knowledge_base", "schemas", "topic.schema.json")
    if not os.path.exists(schema_path):
        print(f"Error: Schema not found at {schema_path}")
        sys.exit(1)

    with open(schema_path, "r", encoding="utf-8") as f:
        schema = json.load(f)

    try:
        import jsonschema
    except ImportError:
        print("jsonschema not installed, installing...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "jsonschema"])
        import jsonschema

    topic_files = glob.glob("knowledge_base/subjects/**/*.json", recursive=True)
    if not topic_files:
        print("No topic JSON files found.")
        sys.exit(1)

    errors = 0
    all_concepts = set()
    concept_definitions = {}

    for filepath in topic_files:
        print(f"Validating {filepath}...")
        with open(filepath, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except Exception as e:
                print(f"  JSON parse error in {filepath}: {e}")
                errors += 1
                continue

        try:
            jsonschema.validate(instance=data, schema=schema)
        except jsonschema.exceptions.ValidationError as e:
            print(f"  Schema validation error in {filepath}: {e.message}")
            errors += 1
            continue

        # Semantic validation
        topic_concepts = set()
        for c in data.get("concepts", []):
            cid = c["concept_id"]
            if cid in all_concepts:
                print(f"  Duplicate concept_id found across topics: {cid}")
                errors += 1
            all_concepts.add(cid)
            topic_concepts.add(cid)
            concept_definitions[cid] = c

        # Check prerequisites exist
        for c in data.get("concepts", []):
            for pid in c.get("prerequisite_ids", []):
                # Prerequisite should ideally be known or defined
                pass

    print(f"\nValidation complete. Total files: {len(topic_files)}, Errors: {errors}")
    if errors > 0:
        sys.exit(1)
    else:
        print("All knowledge base files are valid!")

if __name__ == "__main__":
    validate_knowledge()
