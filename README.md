# ollama-with-flask
Ollama + Flask Api

This project provides a Flask Api wrapper for Ollama
, enabling you to interact with local LLMs (like Llama 3) via a REST API.

⚙️ How it Works

Flask Api exposes a /chat endpoint.

User sends a prompt → Flask Api forwards it to Ollama’s local API (http://localhost:11434/api/generate).

The response from Ollama is collected and returned as JSON.

Provides a clean backend that can be consumed by Streamlit, React, or any frontend.

1. Run Ollama Locally using below command 
    ollama run llama3 its runs with api http://localhost:11434/api/generate

2. Install Dependencies
   pip install flask requests

3. Run the Api: 
    python server.js

4. Curl Example:
    curl -X POST "http://127.0.0.1:5000/chat" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Explain Retrieval-Augmented Generation"}'

5. Response:
    {"response":"RAG!\n\nRAG is a simple and effective way to categorize and track progress on projects, tasks, or initiatives. It's commonly used in project management, agile development, and even personal goal-setting.\n\nHere's what the letters mean:\n\n**R**: Red - This color represents tasks that are:\n\n* Not started (or)\n* In progress but not making progress\n* Stalled or blocked\n\n**A**: Amber - This color indicates tasks that are:\n\n* In progress, but not quite done yet\n* Needing attention or review\n* At risk of being delayed or going off-track\n\n**G**: Green - This color represents tasks that are:\n\n* Complete and done\n* On track and making good progress\n* Fully executed and successful\n\nUsing RAG helps you quickly visualize the status of your projects, identify potential issues, and make informed decisions about where to focus your efforts. It's a simple yet powerful tool for managing complexity!"}
