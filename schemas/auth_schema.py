from pydantic import BaseModel
from typing import List, Dict, Any

class AuthSchema(BaseModel):
    roles: List[str]
    plan: str
