import requests

API_URL="https://api-inference.huggingface.co/models/google/flan-t5-large"

def predict_career(score):

    prompt=f"""
A student scored {score} out of 50 in a reasoning and general knowledge test.

Suggest the best career path.

Include:
career name
why it suits the student
skills needed
future opportunities
"""

    r=requests.post(API_URL,json={"inputs":prompt})

    try:

        text=r.json()[0]["generated_text"]

        career=text.split("\n")[0]

        return career,text

    except:

        return "Engineer","Strong logical thinking and analytical skills."