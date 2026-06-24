import re
from typing import Dict, List

PRODUCT_TYPES = [
    "crm",
    "e-commerce",
    "hospital",
    "school",
    "food delivery",
    "saas",
    "hrms",
    "learning",
    "banking",
    "inventory",
]

FEATURE_KEYWORDS = [
    "login",
    "contacts",
    "dashboard",
    "payments",
    "reports",
    "analytics",
    "inventory",
    "scheduling",
    "messaging",
    "notifications",
    "billing",
    "roles",
    "access",
    "profile",
]

ROLE_KEYWORDS = ["admin", "user", "manager", "staff", "customer", "student", "teacher", "accountant"]


def normalize_text(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", " ", text.lower()).strip()


def extract_intent(prompt: str) -> Dict[str, object]:
    normalized = normalize_text(prompt)
    product_type = next((ptype.upper() for ptype in PRODUCT_TYPES if ptype in normalized), "CUSTOM APP")
    found_features = [feature for feature in FEATURE_KEYWORDS if feature in normalized]
    if "premium" in normalized and "payments" not in found_features:
        found_features.append("payments")
    found_roles = [role for role in ROLE_KEYWORDS if role in normalized]
    if not found_roles:
        found_roles = ["admin", "user"]
    return {
        "product_type": product_type,
        "features": sorted(list(dict.fromkeys(found_features))) or ["login", "dashboard"],
        "roles": sorted(list(dict.fromkeys(found_roles))),
        "plan": "premium" if "premium" in normalized or "subscription" in normalized else "standard",
    }


def design_system(intent: Dict[str, object]) -> Dict[str, object]:
    product_type = intent["product_type"]
    features = intent["features"]
    roles = intent["roles"]

    entities = [
        {"name": "User", "fields": ["id", "email", "role", "password", "created_at"]},
        {"name": "Session", "fields": ["id", "user_id", "started_at", "expires_at"]},
    ]
    if "contacts" in features:
        entities.append({"name": "Contact", "fields": ["id", "owner_id", "name", "email", "phone", "company"]})
    if "payments" in features:
        entities.append({"name": "Subscription", "fields": ["id", "user_id", "plan", "status", "price", "started_at"]})
    if "dashboard" in features:
        entities.append({"name": "DashboardWidget", "fields": ["id", "owner_id", "type", "settings"]})

    workflows = [
        {"name": "User onboarding", "steps": ["register account", "verify email", "login", "view dashboard"]},
        {"name": "Session management", "steps": ["create session", "validate token", "expire session"]},
    ]
    if "contacts" in features:
        workflows.append({"name": "Contacts management", "steps": ["create contact", "edit contact", "delete contact", "search contacts"]})
    if "payments" in features:
        workflows.append({"name": "Subscription checkout", "steps": ["select plan", "enter payment details", "confirm payment", "activate subscription"]})

    permissions = []
    for role in roles:
        allowed = ["/auth/login", "/auth/register", "/dashboard"]
        if "contacts" in features:
            allowed += ["/contacts", "/contacts/create", "/contacts/update"]
        if "payments" in features:
            allowed += ["/billing", "/subscriptions", "/payments"]
        permissions.append({"role": role, "allowed_endpoints": sorted(list(set(allowed)))})

    architecture = {
        "frontend": "Next.js 15",
        "backend": "FastAPI",
        "database": "SQLite",
        "hosting": {
            "frontend": "Vercel",
            "backend": "Render",
        },
    }

    return {
        "entities": entities,
        "workflows": workflows,
        "roles": roles,
        "permissions": permissions,
        "architecture": architecture,
        "product_type": product_type,
    }


def generate_schemas(design: Dict[str, object], intent: Dict[str, object]) -> Dict[str, object]:
    pages = [
        {"name": "Login", "path": "/login", "components": ["EmailInput", "PasswordInput", "SubmitButton"]},
        {"name": "Dashboard", "path": "/dashboard", "components": ["StatsCard", "NavigationMenu"]},
    ]
    if "contacts" in intent["features"]:
        pages.append({"name": "Contacts", "path": "/contacts", "components": ["ContactList", "ContactForm", "SearchInput"]})
    if "payments" in intent["features"]:
        pages.append({"name": "Billing", "path": "/billing", "components": ["PlanCard", "CheckoutForm"]})

    endpoints = [
        {"path": "/auth/login", "method": "POST", "description": "Authenticate user"},
        {"path": "/auth/register", "method": "POST", "description": "Create account"},
        {"path": "/dashboard", "method": "GET", "description": "Dashboard overview"},
    ]
    if "contacts" in intent["features"]:
        endpoints += [
            {"path": "/contacts", "method": "GET", "description": "List contacts"},
            {"path": "/contacts", "method": "POST", "description": "Create contact"},
        ]
    if "payments" in intent["features"]:
        endpoints += [
            {"path": "/billing", "method": "GET", "description": "Billing status"},
            {"path": "/payments", "method": "POST", "description": "Process payments"},
        ]

    tables = [
        {"name": "users", "columns": ["id", "email", "password", "role", "created_at"]},
    ]
    if "contacts" in intent["features"]:
        tables.append({"name": "contacts", "columns": ["id", "owner_id", "name", "email", "phone", "company"]})
    if "payments" in intent["features"]:
        tables.append({"name": "subscriptions", "columns": ["id", "user_id", "plan", "status", "price", "started_at"]})

    return {
        "ui_schema": {"pages": pages, "components": sorted(list({component for page in pages for component in page["components"]}))},
        "api_schema": {"endpoints": endpoints},
        "db_schema": {"tables": tables},
        "auth_schema": {"roles": intent["roles"], "plan": intent.get("plan", "standard")},
    }


def refine_configuration(config: Dict[str, object]) -> Dict[str, object]:
    schemas = config.get("schemas", {})
    design = config.get("system_design", {})
    if not schemas or not design:
        return config

    ui_pages = schemas["ui_schema"]["pages"]
    api_paths = [endpoint["path"] for endpoint in schemas["api_schema"]["endpoints"]]
    for page in ui_pages:
        suggestion = f"/dashboard"
        if page["path"] not in api_paths:
            page["deprecated_api_suggestion"] = suggestion

    role_names = set(design.get("roles", []))
    auth_roles = set(schemas["auth_schema"].get("roles", []))
    missing_roles = list(role_names - auth_roles)
    if missing_roles:
        schemas["auth_schema"]["roles"] = sorted(list(role_names.union(auth_roles)))
        config["refinement_notes"] = [f"Added missing auth roles: {missing_roles}"]

    return config


def generate_full_plan(prompt: str) -> Dict[str, object]:
    intent = extract_intent(prompt)
    design = design_system(intent)
    schemas = generate_schemas(design, intent)
    config = {
        "intent": intent,
        "system_design": design,
        "schemas": schemas,
        "pipeline_stages": ["intent_extraction", "system_design", "schema_generation", "refinement"],
    }
    return refine_configuration(config)
