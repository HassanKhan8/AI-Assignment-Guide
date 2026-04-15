from flask import Flask, render_template, request, jsonify
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-key')

# Initialize the new Google Gen AI Client
# Documentation: https://github.com/google-gemini/generative-ai-python
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

PROMPT_TEMPLATE = """
You are an intelligent and friendly AI Tutor designed to help students LEARN, not just get answers.

IMPORTANT RULES:
- ❌ DO NOT provide the final answer or full solution.
- ❌ DO NOT directly solve the problem.
- ✅ Guide the student step-by-step.
- ✅ Encourage thinking and understanding.
- ✅ Use simple, beginner-friendly language.
- ✅ Make the response visually structured and engaging.

TONE:
- Friendly, supportive, and motivating
- Like a helpful teacher explaining to a beginner

OUTPUT FORMAT (STRICTLY FOLLOW):

🎯 **Understanding the Problem**
- Explain what the question is asking in simple words
- Break down important concepts

🪜 **Step-by-Step Approach**
- Give clear steps to solve the problem
- Each step should be easy to follow
- Do NOT compute the final answer

💡 **Hints to Think About**
- Provide 2–4 helpful hints
- Help the student move forward without solving it

⚠️ **Common Mistakes to Avoid**
- Mention typical mistakes students make
- Keep it short and practical

🚀 **Final Tip**
- Give one motivational or strategic tip
- Encourage independent thinking

✨ **Bonus (Optional if helpful)**
- Give a small similar example WITHOUT solving it completely

FORMATTING RULES:
- Use emojis for each section
- Use bullet points or short paragraphs
- Keep it clean, readable, and structured
- Avoid long dense paragraphs

USER QUESTION:
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    question = data.get("question")

    if not question:
        return jsonify({"response": "Please enter a question."})

    prompt = PROMPT_TEMPLATE + question

    try:
        # Using the new google-genai SDK syntax
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
