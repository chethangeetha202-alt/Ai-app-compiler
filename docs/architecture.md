# AI App Compiler Architecture

## Overview

AI App Compiler is a full-stack solution that transforms product requirements expressed in natural language into usable JSON configurations and simulation output.

## Pipeline Stages

1. Intent Extraction
   - Parse prompt for product type, features, roles, and plans.
2. System Design
   - Create entities, workflows, roles, permissions, and architecture.
3. Schema Generation
   - Produce UI schema, API schema, database schema, and auth schema.
4. Refinement Engine
   - Cross-check UI/API/DB/Auth consistency and repair mismatches.
5. Validation Engine
   - Detect invalid JSON, missing keys, missing tables, hallucinated fields, and broken relationships.
6. Repair Engine
   - Repair only failed sections rather than regenerating the full plan.
7. Runtime Simulator
   - Generate runtime-ready simulation output and execution summary.

## Components

- Frontend: React-based dashboard, prompt input, JSON viewer, metrics UI.
- Backend: FastAPI endpoints for generation, validation, repair, simulation, and metrics.
- Storage: SQLite for metrics and historical summary.
- Evaluation: 20 sample prompts to compute success rates and edge case robustness.
