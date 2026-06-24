from typing import Dict, Any


def simulate_configuration(config: Dict[str, Any]) -> Dict[str, Any]:
    schemas = config.get("schemas", {})
    ui_schema = schemas.get("ui_schema", {})
    api_schema = schemas.get("api_schema", {})
    db_schema = schemas.get("db_schema", {})
    auth_schema = schemas.get("auth_schema", {})

    pages = ui_schema.get("pages", [])
    endpoints = api_schema.get("endpoints", [])
    tables = db_schema.get("tables", [])
    auth_rules = [{"role": role, "allowed_endpoints": [endpoint.get("path") for endpoint in endpoints]} for role in auth_schema.get("roles", [])]

    runtime_status = "success"
    if not pages or not endpoints or not tables:
        runtime_status = "failed"

    return {
        "runtime_status": runtime_status,
        "pages": pages,
        "endpoints": endpoints,
        "tables": tables,
        "auth_rules": auth_rules,
    }
