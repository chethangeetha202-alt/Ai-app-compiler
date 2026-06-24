from pydantic import BaseModel
from typing import List, Dict, Any

class DBSchema(BaseModel):
    tables: List[Dict[str, Any]]
