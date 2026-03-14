import requests
import random

API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"


def generate_questions(level, student_id):

    prompt = f"""
Generate 60 different general knowledge questions for a {level} student.
Include science, history, geography, math, and reasoning.
Return each question on a new line.
Make all questions short and clear.
"""

    questions = []

    try:

        r = requests.post(API_URL, json={"inputs": prompt}, timeout=15)

        data = r.json()

        if isinstance(data, list):

            text = data[0]["generated_text"]

            questions = text.split("\n")

            questions = [q.strip() for q in questions if len(q.strip()) > 5]

    except:
        pass


    # If AI returns less questions, use fallback
    if len(questions) < 50:

        fallback_questions = [

        "What is the capital of India?",
        "Who invented the telephone?",
        "What is the largest planet in the solar system?",
        "Which gas do plants use for photosynthesis?",
        "Who discovered gravity?",
        "What is the fastest land animal?",
        "Which ocean is the largest?",
        "Who wrote the Indian national anthem?",
        "What is the boiling point of water?",
        "What is the smallest prime number?",
        "What is the currency of Japan?",
        "What is the national animal of India?",
        "Who was the first President of India?",
        "What is the chemical symbol of gold?",
        "What is the tallest mountain in the world?",
        "Which continent is the largest?",
        "Who invented the light bulb?",
        "What is the square root of 144?",
        "Which country invented paper?",
        "What is the speed of light?",
        "What is the capital of France?",
        "What is the capital of Germany?",
        "What is the capital of Canada?",
        "What is the capital of Australia?",
        "Which is the smallest continent?",
        "Who discovered penicillin?",
        "Which planet is known as the Red Planet?",
        "Who wrote Romeo and Juliet?",
        "What is H2O commonly called?",
        "Which metal is liquid at room temperature?"
        ]

        questions = fallback_questions * 3


    # shuffle questions so every student gets different order
    random.seed(student_id + str(random.random()))
    random.shuffle(questions)

    return questions[:50]



def check_answers(questions, answers):

    score = 0
    analysis = []

    for i in range(len(questions)):

        ans = answers.get(f"q{i+1}", "")

        if ans.strip() != "":
            score += 1
            analysis.append("attempted")
        else:
            analysis.append("not answered")

    return score, analysis
