import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    task_type = data.get('type')
    context = data.get('context')
    
    # Advanced Prompt Engineering for MarketAI
    prompts = {
        "campaign": f"Act as a world-class CMO. Design a comprehensive marketing campaign. Product/Audience: {context}. Include: 1. Campaign Strategy 2. Three Content Ideas 3. High-converting Ad Copy.",
        "pitch": f"Act as a top 1% Sales Director. Create a personalized, persuasive B2B sales pitch for: {context}. Include a 'hook', 'value proposition', and 'closing CTA'.",
        "leads": f"Act as a Sales Operations Analyst. Qualify this lead: {context}. Give a score (0-100) and break it down by Budget, Authority, Need, and Timeline (BANT)."
    }

    try:
        # Use LLaMA 3.3 70B for high-quality reasoning
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are MarketAI, a professional sales and marketing expert."},
                {"role": "user", "content": prompts.get(task_type, "Hello")}
            ],
            temperature=0.7,
            max_tokens=2048
        )
        return jsonify({"result": completion.choices[0].message.content})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": "Failed to connect to Groq AI"}), 500

if __name__ == '__main__':
    app.run(debug=True)