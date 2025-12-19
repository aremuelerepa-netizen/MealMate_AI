from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app)

# Initialize Groq client (do NOT hardcode API keys; use environment variables)
import os
groq_api_key = os.environ.get("GROQ_API_KEY") or os.environ.get("OPENAI_API_KEY")
if not groq_api_key:
    raise RuntimeError("GROQ_API_KEY (or OPENAI_API_KEY) is not set. Set it in the environment before deploying.")
client = OpenAI(
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json.get("message")
        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        # Send the user message to Groq
        response = client.responses.create(
            model="openai/gpt-oss-20b",
            input=f"You are MealMate, a helpful AI assistant for food vendors. Respond to the user: {user_message}"
        )

        # Get AI output
        ai_message = response.output_text or "Sorry, I could not generate a response."

        return jsonify({"message": ai_message})

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

