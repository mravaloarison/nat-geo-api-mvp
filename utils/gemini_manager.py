from google import genai

from dotenv import load_dotenv
import os

from utils.models import FunFactResponse, GeneratedQuizz, ArrayOfQuizzes, NLSearchResults
from utils.inaturalist_manager import get_image_url_from_inaturalist
from utils.prompt import generate_quizz_prompt, generate_fun_fact_prompt

load_dotenv()

def generate_fun_fact():
    res = []

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=generate_fun_fact_prompt,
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

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=generate_quizz_prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": ArrayOfQuizzes.model_json_schema(),
        },
    )

    try:
        arrayReturned = ArrayOfQuizzes.model_validate_json(response.text)

        for quizz in arrayReturned.quizzes:
            image_url = get_image_url_from_inaturalist(quizz.speciesName)

            generated_quizzes_plain = [
                q.model_dump() for q in quizz.generatedQuizzes
            ]

            res.append({
                "speciesName": quizz.speciesName,
                "imageUrl": image_url,
                "generatedQuizzes": generated_quizzes_plain
            })

        return res 

    except Exception as e:
        print("Generate Quizz error", e)
        return None

def natural_language_search(user_prompt):
    res = []

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    prompt = f"""
    List species name that matches this description: {user_prompt}

    Return JSON ONLY following this structure:
    "res": ["string"]
    
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": NLSearchResults.model_json_schema(),
        },
    )

    try:
        NL_search_results = NLSearchResults.model_validate_json(response.text)

        res = NL_search_results.model_dump() 

        return res
    
    except Exception as e:
        print("NL Search error", e)
        return None