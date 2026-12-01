import json
import os
import glob
import sys
import asyncio

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import AsyncSessionLocal
from app.models.models import Subject, Topic, Concept, ReferenceExplanation, Misconception, QuestionBank, PracticalChallenge

async def import_knowledge_async(dry_run: bool = False):
    topic_files = glob.glob("knowledge_base/subjects/**/*.json", recursive=True)
    print(f"Found {len(topic_files)} topic files to import. Dry-run: {dry_run}")

    subjects_data = {
        "python": {"title": "Python Programming", "subject_key": "python"},
        "sql": {"title": "Structured Query Language", "subject_key": "sql"},
        "machine_learning": {"title": "Machine Learning", "subject_key": "machine_learning"}
    }

    if dry_run:
        print("Dry run completed successfully. No changes made.")
        return

    async with AsyncSessionLocal() as session:
        async with session.begin():
            subject_objs = {}
            for s_key, s_info in subjects_data.items():
                from sqlalchemy import select
                res = await session.execute(select(Subject).where(Subject.subject_key == s_key))
                subj = res.scalar_one_or_none()
                if not subj:
                    subj = Subject(subject_key=s_key, title=s_info["title"])
                    session.add(subj)
                    await session.flush()
                subject_objs[s_key] = subj

            for filepath in topic_files:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)

                subject_id_key = data["subject_id"]
                topic_id_key = data["topic_id"]
                subj = subject_objs.get(subject_id_key)
                if not subj:
                    continue

                from sqlalchemy import select
                res = await session.execute(select(Topic).where(Topic.topic_key == topic_id_key))
                topic = res.scalar_one_or_none()
                if not topic:
                    topic = Topic(
                        topic_key=topic_id_key,
                        subject_id=subj.subject_id,
                        title=data["title"],
                        rubric_version=data.get("rubric_version", "1.0.0")
                    )
                    session.add(topic)
                    await session.flush()
                else:
                    topic.title = data["title"]
                    topic.rubric_version = data.get("rubric_version", "1.0.0")

                for c_data in data.get("concepts", []):
                    c_key = c_data["concept_id"]
                    res = await session.execute(select(Concept).where(Concept.concept_key == c_key))
                    concept = res.scalar_one_or_none()
                    if not concept:
                        concept = Concept(
                            concept_key=c_key,
                            topic_id=topic.topic_id,
                            definition=c_data["definition"],
                            weight=float(c_data.get("weight", 1.0)),
                            is_required=c_data.get("required", True)
                        )
                        session.add(concept)
                        await session.flush()
                    else:
                        concept.definition = c_data["definition"]
                        concept.weight = float(c_data.get("weight", 1.0))
                        concept.is_required = c_data.get("required", True)

                    for ref_text in c_data.get("reference_explanations", []):
                        session.add(ReferenceExplanation(concept_id=concept.concept_id, explanation_text=ref_text))

                    for m_data in c_data.get("misconceptions", []):
                        m_key = m_data.get("misconception_id", f"{c_key}.misconception")
                        session.add(Misconception(
                            misconception_key=m_key,
                            concept_id=concept.concept_id,
                            example_text=m_data["example"],
                            correction_text=m_data["correction"]
                        ))

                for q_data in data.get("questions", []):
                    q_key = q_data["question_id"]
                    session.add(QuestionBank(
                        question_key=q_key,
                        topic_id=topic.topic_id,
                        kind=q_data.get("kind", "initial"),
                        prompt_text=q_data["prompt"]
                    ))

                for ch_data in data.get("challenges", []):
                    ch_key = ch_data["challenge_id"]
                    session.add(PracticalChallenge(
                        challenge_key=ch_key,
                        topic_id=topic.topic_id,
                        prompt_text=ch_data["prompt"],
                        expected_reasoning=ch_data["expected_reasoning"]
                    ))

        print("Knowledge base import successfully completed in DB transaction.")

def main():
    dry_run = "--dry-run" in sys.argv
    asyncio.run(import_knowledge_async(dry_run=dry_run))

if __name__ == "__main__":
    main()
