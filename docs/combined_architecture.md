# AI App Compiler Full-Stack Integration

This document explains the single end-to-end flow that connects the frontend UI with the backend pipeline and runtime simulation.

## High-Level Architecture

Frontend (Next.js) -> Backend (FastAPI) -> Pipeline -> Database / Runtime

- `frontend/` hosts the React UI and Monaco JSON viewer.
- `backend/` hosts the FastAPI API that executes the pipeline.
- `schemas/`, `validators/`, `repair_engine/`, `runtime/`, and `evaluation/` contain shared pipeline logic.
- `test_dataset/` provides normal and edge prompts for evaluation metrics.

## Integrated Flow

1. User enters a natural language requirement in the frontend.
2. Frontend sends a POST request to `/generate` on the backend.
3. Backend runs `backend.pipeline.generate_full_plan()`:
   - `extract_intent()` to identify product type, features, roles, and plan.
   - `design_system()` to define entities, workflows, permissions, and architecture.
   - `generate_schemas()` to produce UI, API, DB, and auth schema outputs.
   - `refine_configuration()` to cross-check and harmonize roles and endpoints.
4. Backend returns structured JSON with:
   - `intent`
   - `system_design`
   - `schemas`
   - `pipeline_stages`
5. Frontend displays the JSON in Monaco Editor.

## Backend Endpoints and Responsibilities

- `POST /generate`
  - Accepts `prompt`
  - Returns generated configuration JSON and duration

- `POST /validate`
  - Accepts `config`
  - Returns validation report with issues, warnings, and summary

- `POST /repair`
  - Accepts `config`
  - Uses `validators.validator.validate_configuration()`
  - Uses `repair_engine.engine.repair_configuration()` to fix failed sections
  - Returns repaired configuration and validation result

- `POST /simulate`
  - Accepts `config`
  - Uses `runtime.simulator.simulate_configuration()`
  - Returns runtime status, pages, endpoints, tables, and auth rules

- `GET /metrics`
  - Returns metrics computed from evaluation dataset and recorded run history

## Frontend Pages and UI

The frontend consists of a single page dashboard at `app/page.tsx` that provides:

- Prompt input textarea
- Generate / Validate / Repair / Simulate buttons
- Monaco JSON viewer for structured output
- Status and error display
- Quick instructions and dashboard summary

## Data Model and Schema Flow

- `schemas/` defines Pydantic models for intent, system design, UI, API, DB, auth, validation, repair, and simulation.
- `validators/validator.py` validates consistency across generated schemas.
- `repair_engine/engine.py` repairs only the sections that fail validation.
- `runtime/simulator.py` produces executable runtime output from the final configuration.

## Full Integration Diagram

```text
[User Browser] --(POST /generate prompt)--> [Next.js Frontend]
         |                                         |
         v                                         v
      Interacts with UI ------------------------> HTTP API
                                                   |
                                                   v
                                           [FastAPI Backend]
                                                   |
      +------------------------------+-------------+------------------------------+
      |                              |                                            |
      v                              v                                            v
  intent extraction             system design                                 schema generation
      |                              |                                            |
      +------------------------------+--------------------------------------------+
                                                   |
                                                   v
                                            refinement engine
                                                   |
                                                   v
                                           validation / repair
                                                   |
                                                   v
                                          runtime simulation
                                                   |
                                                   v
                                        [JSON configuration output]
                                                   |
                                                   v
                                            [Monaco Editor display]
```

## Deployment and Running

- Backend: `uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000`
- Frontend: `npm run dev` from `frontend/`
- Local UI: `http://localhost:3000`
- Local API: `http://localhost:8000`

## Notes

- The backend uses deterministic structured output.
- The frontend is lightweight and focuses on pipeline interaction.
- This integrated document is the single plot that ties frontend and backend together.
