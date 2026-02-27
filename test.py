import requests

url = "http://127.0.0.1:10000/chat"

res = requests.post(url, json={
    "request_id": "123",
    "question": "give me the code for nqueens problem"
})

print(res.text)
