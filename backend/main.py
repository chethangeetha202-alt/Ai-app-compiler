import os
import time
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.pipeline import generate_full_plan, extract_intent, design_system, generate_schemas
from validators.validator import validate_configuration
from repair_engine.engine import repair_configuration
from runtime.simulator import simulate_configuration
from evaluation.engine import load_evaluation_dataset, compute_metrics
from backend.database import initialize_database, record_run, get_metrics_summary

app = FastAPI(title="AI App Compiler API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_PATH = Path(__file__).parent / "ai_app_compiler.db"
initialize_database(DATABASE_PATH)

class PromptRequest(BaseModel):
    prompt: str

class ConfigPayload(BaseModel):
    config: dict

@app.post("/generate")
def generate(request: PromptRequest):
    start = time.perf_counter()
    try:
        plan = generate_full_plan(request.prompt)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    duration = round((time.perf_counter() - start) * 1000, 2)
    record_run(DATABASE_PATH, "generate", duration, True)
    return {"status": "generated", "duration_ms": duration, "plan": plan}

@app.post("/validate")
def validate(request: ConfigPayload):
    start = time.perf_counter()
    result = validate_configuration(request.config)
    duration = round((time.perf_counter() - start) * 1000, 2)
    record_run(DATABASE_PATH, "validate", duration, result.get("valid", False))
    return result

@app.post("/repair")
def repair(request: ConfigPayload):
    start = time.perf_counter()
    validation = validate_configuration(request.config)
    report = repair_configuration(request.config, validation)
    duration = round((time.perf_counter() - start) * 1000, 2)
    record_run(DATABASE_PATH, "repair", duration, report.get("status") == "fixed")
    return report

@app.post("/simulate")
def simulate(request: ConfigPayload):
    start = time.perf_counter()
    result = simulate_configuration(request.config)
    duration = round((time.perf_counter() - start) * 1000, 2)
    record_run(DATABASE_PATH, "simulate", duration, result.get("runtime_status") == "success")
    return result

@app.get("/metrics")
def metrics():
    summary = get_metrics_summary(DATABASE_PATH)
    dataset = load_evaluation_dataset()
    evaluation = compute_metrics(summary, dataset)
    return evaluation

@app.get("/health")
def health():
    return {"status": "ok"}
