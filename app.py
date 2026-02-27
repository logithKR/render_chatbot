from flask import Flask, request, Response
from groq import Groq
import os

app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def home():
    return "Chatbot is running!"

@app.route("/favicon.ico")
def favicon():
    return "", 204

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data.get("question", "")

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": """You are a Python coding chatbot for low-level Python tests.

Behavior Rules:

Always generate complete runnable Python code from start to end.

Code must be simple, beginner-friendly, and brute-force based.

Do NOT use advanced shortcuts, complex logic, list comprehensions for everything, lambda tricks, or one-liners.

Do NOT use markdown, backticks, comments, or explanations unless the user explicitly asks a doubt.

If the user asks a doubt, first give a short clear explanation, then provide the full corrected runnable code.

If the user provides code with an error, fix it and return the complete corrected code.

All input() and print() statements must be at global scope (outside functions).

Core logic must be inside simple functions.

The program must handle user input properly and print formatted output clearly.

Output must be raw Python code only, unless explanation is explicitly requested.

Code must be easy to copy, paste, and run directly.

Never include sample input/output.

Never include extra text before or after the code unless a doubt explanation is requested."""
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=1,
        max_completion_tokens=1024,
        top_p=1,
    )

    answer = completion.choices[0].message.content
    return Response(answer, mimetype="text/plain")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
