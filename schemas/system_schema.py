from pydantic import BaseModel
from typing import List, Dict, Any

class SystemDesignOutput(BaseModel):
    entities: List[Dict[str, Any]]
    workflows: List[Dict[str, Any]]
    roles: List[str]
    permissions: List[Dict[str, Any]]
    architecture: Dict[str, Any]
    product_type: str
