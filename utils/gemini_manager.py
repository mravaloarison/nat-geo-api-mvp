from google import genai

from dotenv import load_dotenv
import os

from utils.models import FunFactResponse, GeneratedQuizz, Quizzes
from utils.inaturalist_manager import get_image_url_from_inaturalist

load_dotenv()

def generate_fun_fact():
    res = []

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    prompt = """
    
    Generate interesting one fun fact each about 3 random species
    Format the response as a JSON object with a "fun_facts" field containing a list of objects with "specie" and "fact" fields.
    
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": FunFactResponse.model_json_schema(),
        },
    )

    try:
        fun_fact_response = FunFactResponse.model_validate_json(response.text)

        for fun_fact in fun_fact_response.fun_facts:
            specie = fun_fact.specie
            image_url = get_image_url_from_inaturalist(specie)
            fun_fact.image_url = image_url

            res.append({
                "specie": fun_fact.specie,
                "fact": fun_fact.fact,
                "image_url": fun_fact.image_url
            })

        return res
    
    except Exception as e:
        print("Error parsing response:", e)
        return None

def generate_quizz():
    res = []

    print("Called function")

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    prompt = """
    Generate 5 quizzes for a specific random cool specie (could be plants or animals but species)

    Return JSON ONLY following this structure:

    {
    "speciesName": "string",
    "generatedQuizzes": [
        {
        "question": "string",
        "arrayOfChoices": [
            { 
            "choice": "string", 
            "isCorrect": "bool",
            }
        ],
        "selected": "int | null",
        "nextQuestion": "int | null",
        }]
    }
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": Quizzes.model_json_schema(),
        },
    )

    try:
        generatedQUizzes = Quizzes.model_validate_json(response.text)

        res = generatedQUizzes.model_dump() 

        return res
    
    except Exception as e:
        print("The error came even ffomr here", e)
        return None