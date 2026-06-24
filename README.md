# AI App Compiler

AI App Compiler converts natural language product requirements into validated executable JSON configurations through a multi-stage generation, validation, repair, and simulation pipeline.

## Architecture

- Frontend: Next.js 15, TypeScript, Tailwind CSS, shadcn-style UI, Monaco Editor
- Backend: FastAPI, Pydantic, SQLite, optional OpenAI/Gemini integration
- Pipeline: intent extraction, system design, schema generation, refinement, validation, repair, runtime simulation
- Evaluation: dataset-driven metrics, success rate, latency, repair tracking

## Folder Structure

- `app/` - high-level project overview
- `frontend/` - Next.js UI and dashboard
- `backend/` - FastAPI application and API service
- `schemas/` - Pydantic JSON schema definitions
- `validators/` - validation engine
- `repair_engine/` - repair module
- `runtime/` - runtime simulator
- `evaluation/` - evaluation dataset and metrics engine
- `test_dataset/` - normal and edge case prompts
- `docs/` - architecture and deployment documentation

## Quick Start

1. Install backend dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. Start backend:
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
3. Install frontend dependencies:
   ```bash
   cd ../frontend
   npm install
   npm run dev
   ```
4. Open frontend at `http://localhost:3000`

## Deployment

- Frontend: Vercel
- Backend: Render
- Docker support included
