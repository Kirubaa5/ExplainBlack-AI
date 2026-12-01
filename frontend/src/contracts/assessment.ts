/** Phase 0 wire contracts. Server performs contextual validation; no app yet. */
export type ConceptLabel = 'demonstrated' | 'contradicted' | 'not_demonstrated' | 'uncertain';
export interface ConceptEvaluation {
  concept_id: string;
  label: ConceptLabel;
  evidence_quote: string | null;
  explanation: string;
  misconception_ids: string[];
  requires_verification: boolean;
}
/** Only this DTO may originate from an assessment LLM. */
export interface ProviderAssessment { concept_evaluations: ConceptEvaluation[] }
export interface AssessmentResult {
  schema_version: '1.0.0';
  assessment_id: string; // UUID
  session_id: string; // UUID
  response_id: string; // UUID
  topic_id: string;
  rubric_version: string;
  concept_evaluations: ConceptEvaluation[];
  coverage_score: number | null;
  accuracy_score: number | null;
  uncertainty_weight: number; // uncertain required weight / full required weight [0,1]
  recommended_followup_concept_ids: string[];
  provider: string;
  model: string;
  prompt_version: string;
  processing_time_ms: number;
}
export interface LearningDimensions {
  conceptual_accuracy: number | null;
  concept_coverage: number | null;
  reasoning_ability: number | null;
  practical_application: number | null;
  knowledge_retention: number | null;
}
export type SessionMode = 'VOICE' | 'TEXT' | 'HYBRID';
export type VoiceState = 'IDLE' | 'STARTING' | 'AI_SPEAKING' | 'READY_TO_RECORD'
  | 'RECORDING' | 'UPLOADING' | 'TRANSCRIBING' | 'TRANSCRIPT_REVIEW' | 'EVALUATING'
  | 'PREPARING_QUESTION' | 'COMPLETED' | 'RECOVERABLE_ERROR';
