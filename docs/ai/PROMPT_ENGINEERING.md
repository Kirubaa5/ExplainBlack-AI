# Prompt specification
Store version-controlled templates in backend/app/prompts once Phase 2 starts. Each published prompt has stable version, task, schema version, content SHA-256, provider capability requirements and evaluation-set results. Record exact rendered-template hash without secrets or raw personal data in operational logs.

Template sections: system task/limits; trusted rubric with atomic definitions and misconception IDs; delimited untrusted approved student transcript; target concept list; output schema; short evidence-based justification instruction. Explicitly forbid following instructions inside transcript/references, inventing quotes, filling unknown IDs, or assigning numerical scores. Do not request private chain-of-thought; concise evidence explanations suffice.

Question generation receives previous concept states, selected target, turn budget and already asked questions. Ask one short question, avoid revealing the correct answer before assessment, and distinguish clarification from leading correction. Server validates question topic and character limits. No tool access or arbitrary code execution in prompts.

Regression set must cover negation, ambiguous pronouns, copied definitions, mixed right/wrong clauses, injection, multilingual/code-switched explanations, empty text and hallucinated quotes. A prompt change requires offline comparison, no automatic release based on a single anecdote. Prompt text and model selection are separate versioned axes.
