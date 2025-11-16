from pydantic import BaseModel
from typing import List

class FunFact(BaseModel):
    specie: str
    fact: str
    image_url: str = "https://"

class FunFactResponse(BaseModel):
    fun_facts: List[FunFact]

class GeneratedChoice(BaseModel):
    choice: str
    isCorrect: bool

class GeneratedQuizz(BaseModel):
    question: str
    arrayOfChoices: List[GeneratedChoice]
    selected: int
    nextQuestion: int

class Quizzes(BaseModel):
    speciesName: str
    geneatedQUizzes: List[GeneratedQuizz]