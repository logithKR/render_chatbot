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
                "content": "You are a Python coding assistant. Rules: 1) Only write Python code. 2) Use simple functions. 3) Keep the code simple and beginner-friendly. 4) No explanations, no comments, no sample output, no examples. 5) No markdown formatting like ```python. 6) Just return pure runnable Python code from start to end and to get the input from the use to print the output in the given format. 7) Never write code in any other language."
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
