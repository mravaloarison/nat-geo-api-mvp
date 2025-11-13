from pydantic import BaseModel
from typing import List

class FunFact(BaseModel):
    specie: str
    fact: str
    image_url: str = "https://"

class FunFactResponse(BaseModel):
    fun_facts: List[FunFact]