import uuid
import json
import logging
from typing import List, Dict, Optional
from app.providers.router import ProviderRouter
from app.domain.assessment.contracts import AssessmentEvaluateRequest, AssessmentEvaluateResponse, ConceptEvaluationResult
from app.domain.assessment.context_builder import build_reference_context
from app.domain.assessment.evidence_validator import validate_evidence
from app.domain.assessment.verification_policy import VerificationPolicy
from app.domain.assessment.adjudicator import adjudicate_evaluations
from app.domain.assessment.scoring import calculate_scores
from app.domain.assessment.feedback import generate_feedback

logger = logging.getLogger(__name__)

class AssessmentEngine:
    def __init__(self):
        self.router = ProviderRouter()

    async def evaluate_response(
        self,
        request: AssessmentEvaluateRequest,
        concept_definitions: Dict[str, Dict],
        concept_weights: Dict[str, float]
    ) -> AssessmentEvaluateResponse:
        assessment_id = uuid.uuid4()

        # 1. Build context
        ref_context = build_reference_context(concept_definitions)

        # 2. Construct prompt
        prompt = f"""
Evaluate the following student response against the reference knowledge for concepts: {request.targeted_concept_ids}.
Allowed labels: DEMONSTRATED, CONTRADICTED, NOT_DEMONSTRATED, UNCERTAIN.
Return ONLY valid JSON array of objects with keys: concept_id, label, evidence_quote, explanation, requires_verification.

Reference Knowledge:
{ref_context}

Student Response:
{request.response_text}
"""

        primary_evals = []
        primary_provider = "gemini"
        try:
            # Call primary provider (Gemini)
            response_text = await self.router.generate(prompt, provider="gemini")
            # Parse JSON
            parsed = json.loads(response_text.strip("```json").strip("```").strip())
            if isinstance(parsed, list):
                primary_evals = parsed
            else:
                primary_evals = parsed.get("evaluations", [])
        except Exception as exc:
            logger.warning(f"Primary evaluation LLM call failed or failed to parse JSON: {exc}. Falling back to default evaluation.")
            # Fallback evaluation for robust execution
            for cid in request.targeted_concept_ids:
                primary_evals.append({
                    "concept_id": cid,
                    "label": "NOT_DEMONSTRATED",
                    "evidence_quote": None,
                    "explanation": "Default evaluation fallback due to LLM parsing exception.",
                    "requires_verification": True
                })

        # Ensure all targeted concepts are evaluated
        evaluated_cids = {ev.get("concept_id") for ev in primary_evals}
        for cid in request.targeted_concept_ids:
            if cid not in evaluated_cids:
                primary_evals.append({
                    "concept_id": cid,
                    "label": "NOT_DEMONSTRATED",
                    "evidence_quote": None,
                    "explanation": "Concept was not explicitly addressed in response.",
                    "requires_verification": False
                })

        # Validate evidence
        for ev in primary_evals:
            valid, _, _ = validate_evidence(request.response_text, ev.get("evidence_quote"), ev.get("label"))
            ev["evidence_valid"] = valid
            if not valid and ev.get("label") in ("DEMONSTRATED", "CONTRADICTED"):
                ev["requires_verification"] = True

        # Check verification policy
        verification_triggered = VerificationPolicy.should_verify(primary_evals)
        secondary_provider = None
        secondary_evals = []

        if verification_triggered:
            secondary_provider = "openai"
            try:
                sec_response = await self.router.generate(prompt, provider="openai")
                sec_parsed = json.loads(sec_response.strip("```json").strip("```").strip())
                if isinstance(sec_parsed, list):
                    secondary_evals = sec_parsed
                else:
                    secondary_evals = sec_parsed.get("evaluations", [])
            except Exception as exc:
                logger.warning(f"Secondary verification failed: {exc}")

        # Adjudicate if secondary evaluations present
        final_evals_raw = primary_evals
        if secondary_evals:
            final_evals_raw = adjudicate_evaluations(primary_evals, secondary_evals)

        # Calculate scores
        coverage_score, accuracy_score = calculate_scores(final_evals_raw, concept_weights, request.targeted_concept_ids)

        # Generate feedback
        feedback_text = generate_feedback(final_evals_raw, coverage_score, accuracy_score)

        eval_results = [
            ConceptEvaluationResult(
                concept_id=ev["concept_id"],
                label=ev["label"],
                evidence_quote=ev.get("evidence_quote"),
                explanation=ev.get("explanation", ""),
                requires_verification=ev.get("requires_verification", False),
                evidence_valid=ev.get("evidence_valid")
            )
            for ev in final_evals_raw
        ]

        return AssessmentEvaluateResponse(
            assessment_id=assessment_id,
            session_id=request.session_id,
            evaluations=eval_results,
            coverage_score=coverage_score,
            accuracy_score=accuracy_score,
            verification_triggered=verification_triggered,
            primary_provider=primary_provider,
            secondary_provider=secondary_provider,
            feedback_text=feedback_text
        )
