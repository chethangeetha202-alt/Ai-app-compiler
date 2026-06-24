from pydantic import BaseModel
from typing import List, Dict, Any

class UISchema(BaseModel):
    pages: List[Dict[str, Any]]
    components: List[str]
