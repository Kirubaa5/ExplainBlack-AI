# User Flows Specification

## 1. Core Student User Journey
The student journey is designed around active retrieval practice ("explain back"), where learners explain concepts in their own words via voice or text and receive deterministic scoring and targeted misconception feedback.

---

## 2. Core User Flow Diagram (Mermaid)

```mermaid
graph TD
    Start([Student Login]) --> Dashboard[Student Dashboard]
    Dashboard --> SelectTopic[Select Curriculum Topic]
    SelectTopic --> ConceptMap[View Concept Map / @xyflow/react]
    ConceptMap --> StartSession[Start Explanation Session]
    
    subgraph Voice & Explanation Loop
        StartSession --> ReadyVoice[Ready to Record / PTT]
        ReadyVoice --> RecordVoice[Hold PTT & Explain Concept]
        RecordVoice --> ReviewTranscript[Review Transcript / One-Click Approve]
        ReviewTranscript --> Evaluate[Gemini Evaluation & Deterministic Scoring]
    end
    
    Evaluate --> Results[View Coverage & Accuracy Scores]
    Results --> Misconception{Misconceptions Detected?}
    Misconception -->|Yes| Challenge[Take Targeted Remediation Challenge]
    Misconception -->|No| NextConcept[Proceed to Next Concept / Spaced Review]
    Challenge --> Dashboard
    NextConcept --> Dashboard
```

---

## 3. Detailed Step-by-Step Flows

### 3.1 Voice Explanation & Assessment Flow
1. Student navigates to `/topics/{topic_key}` and initiates a learning session.
2. The UI enters `READY_TO_RECORD` state.
3. Student holds the Push-To-Talk (PTT) button (`RECORDING` state) and explains the concept aloud.
4. Upon PTT release, audio uploads (`UPLOADING` state) and Whisper transcribes it (`TRANSCRIBING` state).
5. The transcript is presented in `TRANSCRIPT_REVIEW` state. The student can make minor edits or click "Approve" (typing is never mandatory).
6. Gemini evaluates the transcript against the rubric (`EVALUATING` state).
7. Deterministic scores (`Wcorrect / Wtotal` coverage and `Wcorrect / (Wcorrect + Wwrong)` accuracy) and evidence substrings are rendered instantly.
