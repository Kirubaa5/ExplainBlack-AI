# Design System & UI/UX Specification

## 1. Frontend Technology Stack
The user interface is built as a responsive Single Page Application using:
- **Framework & Build**: React (provisional current version, verified later), TypeScript, Vite.
- **Styling**: Tailwind CSS with CSS variables for dynamic theming.
- **Component Primitives**: shadcn/ui accessible component library built on Radix primitives.
- **Routing & State**: React Router, Zustand for local and session state, TanStack Query for server state caching and optimistic updates.
- **Forms & Validation**: React Hook Form (RHF) integrated with Zod schemas for rigorous client-side validation.
- **Specialized Visualizations**: `@xyflow/react` for interactive concept maps and dependency graphs; Recharts for learning analytics and mastery dashboards.

---

## 2. Design Tokens & Color Formula
The design system enforces consistent typography, spacing, and neutral brand-agnostic color palettes:
- **Primary Color Scale**: Slate / Indigo for interactive elements and focus states.
- **Feedback Colors**: Semantic success (emerald), warning (amber), and error (rose) states.
- **Voice State Indicators**: Distinct color-coded badges for voice FSM states (`IDLE`, `RECORDING`, `TRANSCRIBING`, `EVALUATING`, `COMPLETED`).
