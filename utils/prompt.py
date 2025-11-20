generate_quizz_prompt = """
    Generate quizzes for 4 randomly selected species (plants or animals).
    For each species, create exactly 5 questions suitable for participants aged 12 and up.
    For every question you generate:
        - Include a field called "nextQuestion".
        - "nextQuestion" must always equal the next question’s index (1-based).

        Example:
            Question 0 → "nextQuestion": 1
            Question 1 → "nextQuestion": 2
            …
            Question 4 → "nextQuestion": null

    Return JSON ONLY following this structure:

    "quizzes": [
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
    }]
    """

generate_fun_fact_prompt = """
    
    Generate interesting one fun fact each about 3 random species
    Format the response as a JSON object with a "fun_facts" field containing a list of objects with "specie" and "fact" fields.
    Do not include Octopus
    
    """