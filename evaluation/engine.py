import json
from pathlib import Path
from statistics import mean
from typing import Dict, Any
from backend.pipeline import generate_full_plan
from validators.validator import validate_configuration
from repair_engine.engine import repair_configuration
from runtime.simulator import simulate_configuration

DATASET_PATH = Path(__file__).parent.parent / "test_dataset"


def load_evaluation_dataset() -> Dict[str, Any]:
    normal = []
    edge = []
    try:
        with open(DATASET_PATH / "normal_prompts.json", "r", encoding="utf-8") as handle:
            normal = json.load(handle).get("normal", [])
        with open(DATASET_PATH / "edge_prompts.json", "r", encoding="utf-8") as handle:
            edge = json.load(handle).get("edge", [])
    except FileNotFoundError:
        pass
    return {"normal": normal, "edge": edge}


def compute_metrics(summary: Dict[str, Any], dataset: Dict[str, Any]) -> Dict[str, Any]:
    total = len(dataset.get("normal", [])) + len(dataset.get("edge", []))
    results = []
    for prompt in dataset.get("normal", []) + dataset.get("edge", []):
        plan = generate_full_plan(prompt)
        validation = validate_configuration(plan)
        repaired = None
        if not validation.get("valid"):
            repaired = repair_configuration(plan, validation)
        simulation = simulate_configuration(repaired["repaired_config"] if repaired else plan)
        results.append({
            "prompt": prompt,
            "valid": validation.get("valid", False),
            "repair_attempted": repaired is not None,
            "runtime_status": simulation.get("runtime_status"),
        })

    success_rate = sum(1 for result in results if result["runtime_status"] == "success") / max(len(results), 1)
    failure_count = sum(1 for result in results if result["valid"] is False)
    retries = sum(1 for result in results if result["repair_attempted"])

    latency_metrics = {stage: data.get("average_latency_ms", 0) for stage, data in summary.items()}
    return {
        "total_prompts": total,
        "success_rate": round(success_rate, 3),
        "validation_failures": failure_count,
        "repair_count": retries,
        "latency": latency_metrics,
        "datasets": dataset,
    }
