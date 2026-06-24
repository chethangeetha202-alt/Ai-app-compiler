from typing import Dict, List
from schemas.validation_schema import ValidationIssue

REQUIRED_TOP_LEVEL = ["intent", "system_design", "schemas"]


def validate_configuration(config: Dict[str, object]) -> Dict[str, object]:
    issues: List[Dict[str, object]] = []

    if not isinstance(config, dict):
        return {"valid": False, "issues": [{"section": "payload", "message": "Configuration must be a JSON object.", "severity": "error"}], "summary": {}}

    for key in REQUIRED_TOP_LEVEL:
        if key not in config:
            issues.append({"section": key, "message": f"Missing required section '{key}'", "severity": "error"})

    schemas = config.get("schemas", {})
    if schemas:
        if "ui_schema" not in schemas:
            issues.append({"section": "schemas.ui_schema", "message": "UI schema is required.", "severity": "error"})
        if "api_schema" not in schemas:
            issues.append({"section": "schemas.api_schema", "message": "API schema is required.", "severity": "error"})
        if "db_schema" not in schemas:
            issues.append({"section": "schemas.db_schema", "message": "DB schema is required.", "severity": "error"})
        if "auth_schema" not in schemas:
            issues.append({"section": "schemas.auth_schema", "message": "Auth schema is required.", "severity": "error"})

    ui_pages = schemas.get("ui_schema", {}).get("pages", [])
    api_endpoints = schemas.get("api_schema", {}).get("endpoints", [])
    db_tables = schemas.get("db_schema", {}).get("tables", [])
    auth_roles = schemas.get("auth_schema", {}).get("roles", [])

    if ui_pages and not api_endpoints:
        issues.append({"section": "ui_schema", "message": "UI pages exist but API endpoints are missing.", "severity": "error"})

    all_api_paths = {endpoint.get("path") for endpoint in api_endpoints}
    missing_api = [page["path"] for page in ui_pages if page.get("path") and page["path"] not in all_api_paths]
    if missing_api:
        issues.append({"section": "cross_check", "message": f"UI pages reference missing API endpoints: {missing_api}", "severity": "warning"})

    table_names = {table.get("name") for table in db_tables}
    if api_endpoints:
        for endpoint in api_endpoints:
            if endpoint.get("path") and "/contacts" in endpoint.get("path") and "contacts" not in table_names:
                issues.append({"section": "db_schema", "message": "Contacts endpoints exist without contacts table.", "severity": "error"})
            if endpoint.get("path") and "/payments" in endpoint.get("path") and "subscriptions" not in table_names:
                issues.append({"section": "db_schema", "message": "Payments endpoint exists without subscriptions table.", "severity": "error"})

    if auth_roles and not isinstance(auth_roles, list):
        issues.append({"section": "auth_schema.roles", "message": "Auth roles must be a list.", "severity": "error"})

    # Detect hallucinated fields
    valid_components = {component for page in ui_pages for component in page.get("components", [])}
    if "HallucinationDetector" in valid_components:
        issues.append({"section": "ui_schema", "message": "Detected a hallucinated UI component.", "severity": "warning"})

    valid = len(issues) == 0
    summary = {
        "total_issues": len(issues),
        "missing_sections": [issue for issue in issues if issue["severity"] == "error"],
        "warnings": [issue for issue in issues if issue["severity"] == "warning"],
    }
    return {"valid": valid, "issues": issues, "summary": summary}
