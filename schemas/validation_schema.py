from pydantic import BaseModel
from typing import List, Dict, Any

class ValidationIssue(BaseModel):
    section: str
    message: str
    severity: str

class ValidationReport(BaseModel):
    valid: bool
    issues: List[ValidationIssue]
    summary: Dict[str, Any]

class RepairReport(BaseModel):
    status: str
    repaired_sections: List[str]
    repaired_config: Dict[str, Any]

class SimulationResult(BaseModel):
    runtime_status: str
    pages: List[Dict[str, Any]]
    endpoints: List[Dict[str, Any]]
    tables: List[Dict[str, Any]]
    auth_rules: List[Dict[str, Any]]
