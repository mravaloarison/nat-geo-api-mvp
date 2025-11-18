from flask import Flask, jsonify
from utils.gemini_manager import generate_fun_fact, generate_quizz

app = Flask(__name__)

@app.route('/')
def home():
    return "Hi! 🐵"

@app.route("/ping")
def ping():
    return "pong"

@app.route("/fun-facts")
def fun_facts():
    fun_fact_response = generate_fun_fact()

    if fun_fact_response:
        return fun_fact_response
    else:
        return {"error": "Could not generate fun facts at this time."}, 500

@app.route("/generate_quizz_route")
def generate_quizz_route():
    try: 
        quizzes = generate_quizz()

        if quizzes is None:
            return jsonify({"error": "Could not generate quiz"}), 500

        return jsonify(quizzes)

    except Exception as e: 
        return f"The error is here: {e}"













# MOCK DATA: 

# return [
    #     {
    #         "fact": "Axolotls have an incredible ability to regenerate lost limbs, spinal cords, and even parts of their brains.",
    #         "image_url": "https://inaturalist-open-data.s3.amazonaws.com/photos/87949947/medium.jpg",
    #         "specie": "Axolotl"
    #     },
    #     {
    #         "fact": "The mantis shrimp possesses the fastest punch in the animal kingdom, accelerating its club-like appendages at speeds comparable to a .22 caliber bullet.",
    #         "image_url": "https://static.inaturalist.org/photos/30551110/medium.jpeg",
    #         "specie": "Mantis Shrimp"
    #     },
    #     {
    #         "fact": "Many species of glass frogs have translucent skin on their undersides, allowing you to see their internal organs, including their beating heart.",
    #         "image_url": "https://inaturalist-open-data.s3.amazonaws.com/photos/6305919/medium.jpeg",
    #         "specie": "Glass Frog"
    #     }
    # ]