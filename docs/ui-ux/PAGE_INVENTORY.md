# Page Inventory & Route Specification

## 1. Application Routes & Page Inventory

| Route Path | Page Name | Primary Components | State & Data Requirements |
|------------|-----------|--------------------|---------------------------|
| `/auth/login` | Login Page | shadcn Card, RHF, Zod Form | Zustand auth store |
| `/auth/register` | Register Page | shadcn Card, RHF, Zod Form | Zustand auth store |
| `/dashboard` | Student Dashboard | Recharts Analytics, shadcn Stats | TanStack Query (`/analytics/summary`) |
| `/topics` | Topic Catalog | shadcn Grid, Search Filter | TanStack Query (`/knowledge/topics`) |
| `/topics/:topic_key` | Topic Detail & Graph | `@xyflow/react` Concept Map, shadcn Accordion | TanStack Query (`/graph/concept-map`) |
| `/session/:session_id` | Active Learning & Voice Session | PTT Voice Controls, Transcript Review, Chat Input | Zustand Voice FSM, TanStack Query |
| `/challenges/:challenge_id` | Misconception Remediation | Practical Challenge Card, RHF | TanStack Query, Challenges Module |
| `/review` | Spaced Repetition Review | Review Queue Cards, Confidence Slider | TanStack Query (`/review/queue`) |
| `/settings` | Student Settings & Consent | Toggle Switches, Profile Form | Zustand auth store, API usage quota |
