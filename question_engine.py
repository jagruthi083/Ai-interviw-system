import json
import random

def load_questions():

    with open("questions.json", "r") as f:
        data = json.load(f)

    return data

def get_question(domain):

    questions = load_questions()

    if domain in questions:
        return random.choice(questions[domain])
    else:
        return random.choice(questions["Python"])