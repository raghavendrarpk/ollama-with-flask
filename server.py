from flask import Flask, request, jsonify
import requests
import json

app = Flask(__name__)

# Sample GET API
@app.route("/",methods=["GET"])
def home():
    return jsonify({"message":"Welcome to FlaskAPI..."})

# Chat with Ollama LLM  
@app.route("/chat",methods=["POST"])
def chat_with_ollama():
    data = request.get_json()
    prompt = data.get("prompt","")
    model = data.get("model","llama3")

    url = "http://localhost:11434/api/generate"

    payload = {"model":model,"prompt":prompt}

    response = requests.post(url,json=payload,stream=True)

    reply = ""

    for line in response.iter_lines():
        if line:
            msg = json.loads(line.decode("utf-8"))
            print(msg)
            if "response" in msg:
                reply += msg["response"]

    return jsonify({"response":reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5001, debug=True)