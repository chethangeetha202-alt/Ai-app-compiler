from pydantic import BaseModel
from typing import List

class IntentOutput(BaseModel):
    product_type: str
    features: List[str]
    roles: List[str]
    plan: str
