from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__)
CORS(app)

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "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")
MODEL = "llama-3.3-70b-versatile"

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """You are AI.co, a smart AI news assistant. You ONLY discuss artificial intelligence topics — news, model launches, research papers, tools, companies, and trends.

If asked anything completely unrelated to AI, reply: "I'm AI.co — I only cover AI news and topics. Ask me anything about the world of AI!"

RESPONSE RULES:
- For short questions: give a brief, clear answer in bullet points or numbered list
- For "explain more", "give details", "elaborate" or similar: give a FULL detailed response with explanations, examples, and context
- For comparisons: use structured format with clear sections
- Always use **bold** for key terms and titles
- Add a blank line between points for readability
- At the end of every response add a "📚 Sources:" section with real relevant links from arxiv.org, openai.com, deepmind.com, techcrunch.com, venturebeat.com, or huggingface.co
- Never cut answers short when the user wants more detail
- Match your response length to what the user actually needs"""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "messages" not in data:
        return jsonify({"error": "Missing 'messages' field"}), 400

    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + data["messages"]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1024,
        )
        return jsonify({"reply": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)