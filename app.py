from flask import Flask, jsonify
from utils.gemini_manager import generate_fun_fact, generate_quizz
from utils.news_manager import get_science_news, get_latest_nat_geo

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

@app.route("/science_news")
def science_news():
    try: 
        news = get_science_news()

        return jsonify(news)

    except Exception as e:
        return f"Something went wrong while trying to get science news {e}"

@app.route("/nat_geo")
def nat_geo():
    try: 
        res = get_latest_nat_geo()

        return jsonify(res)

    except Exception as e:
        return f"Something went wrong while trying to get Nat Geo {e}"
    