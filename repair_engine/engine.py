from typing import Dict, Any, List
from validators.validator import validate_configuration


def repair_configuration(config: Dict[str, Any], validation: Dict[str, Any]) -> Dict[str, Any]:
    repaired_sections: List[str] = []
    if validation.get("valid"):
        return {"status": "fixed", "repaired_sections": [], "repaired_config": config}

    schemas = config.setdefault("schemas", {})
    ui_schema = schemas.setdefault("ui_schema", {"pages": [], "components": []})
    api_schema = schemas.setdefault("api_schema", {"endpoints": []})
    db_schema = schemas.setdefault("db_schema", {"tables": []})
    auth_schema = schemas.setdefault("auth_schema", {"roles": [], "plan": "standard"})
    system_design = config.setdefault("system_design", {})
    roles = set(system_design.get("roles", []))

    for issue in validation.get("issues", []):
        section = issue.get("section")
        if section.startswith("schemas.auth_schema") or section == "auth_schema.roles":
            missing = roles - set(auth_schema.get("roles", []))
            if missing:
                auth_schema["roles"] = sorted(list(roles.union(set(auth_schema["roles"]))))
                repaired_sections.append("auth_schema")
        if section == "schemas.db_schema" or section == "db_schema":
            if {"name": "contacts", "columns": ["id", "owner_id", "name", "email", "phone", "company"]} not in db_schema["tables"]:
                db_schema["tables"].append({"name": "contacts", "columns": ["id", "owner_id", "name", "email", "phone", "company"]})
                repaired_sections.append("db_schema")
            if {"name": "subscriptions", "columns": ["id", "user_id", "plan", "status", "price", "started_at"]} not in db_schema["tables"]:
                db_schema["tables"].append({"name": "subscriptions", "columns": ["id", "user_id", "plan", "status", "price", "started_at"]})
                repaired_sections.append("db_schema")
        if section == "cross_check" or section == "ui_schema":
            existing_paths = {endpoint.get("path") for endpoint in api_schema.get("endpoints", [])}
            for page in ui_schema.get("pages", []):
                if page.get("path") not in existing_paths:
                    api_schema["endpoints"].append({"path": page["path"], "method": "GET", "description": f"Support page {page.get('name')}"})
                    repaired_sections.append("api_schema")
        if section == "schemas.ui_schema":
            if not ui_schema.get("pages"):
                ui_schema["pages"] = [{"name": "Dashboard", "path": "/dashboard", "components": ["StatsCard", "NavigationMenu"]}]
                ui_schema["components"] = ["StatsCard", "NavigationMenu"]
                repaired_sections.append("ui_schema")

    repaired_sections = sorted(set(repaired_sections))
    revalidated = validate_configuration(config)
    return {
        "status": "fixed" if revalidated.get("valid") else "partial",
        "repaired_sections": repaired_sections,
        "repaired_config": config,
        "validation_after_repair": revalidated,
    }
