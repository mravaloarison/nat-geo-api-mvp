from flask import Flask
from utils.gemini_manager import generate_fun_fact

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