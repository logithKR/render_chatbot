import requests

url = "https://render-chatbot-6pkf.onrender.com/chat"
qn = input("Enter your question: ")

res = requests.post(url, json={
    "request_id": "123",
    "question": qn
})

print(res.text)
