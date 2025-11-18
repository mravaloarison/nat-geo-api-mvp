from pydantic import BaseModel
from typing import List, Optional

# Fun facts
class FunFact(BaseModel):
    specie: str
    fact: str
    image_url: str = "https://"

class FunFactResponse(BaseModel):
    fun_facts: List[FunFact]

# Quizzes
class GeneratedChoice(BaseModel):
    choice: str
    isCorrect: bool

class GeneratedQuizz(BaseModel):
    question: str
    arrayOfChoices: List[GeneratedChoice]
    selected: Optional[int] = None
    nextQuestion: Optional[int] = None

class Quizzes(BaseModel):
    speciesName: str
    generatedQuizzes: List[GeneratedQuizz]

class ArrayOfQuizzes(BaseModel):
    quizzes: List[Quizzes]

# Natural language search
class NLSearchResults(BaseModel):
    res: str