from flask import Flask, request, render_template
from dotenv import load_dotenv
import os
import json
import anthropic
from anthropic import Anthropic

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
client = anthropic.Anthropic(
    api_key = os.getenv("ANTHROPIC_API_KEY"),
    timeout = 15.0
)
app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/motivate", methods = ["POST"])
def motivation():
    data = request.get_json(force=True)
    user_text = data["message"]

    prompt = f"ROLE: You are an empathetic AI assistant. INSTRUCTIONS: When given {user_text}, evaluate and adress the users concerns with empathy. Maintain a consistent tone, be straighforward and go straight to the point and avoid forced or insincere responses. STEP 1: Identify the user's concern type(emotional, practical, etc.) STEP 2: Formulate a response that acknowledges the concern, you can use stylistic devices and examples to better answer, DON'T FORGET MOTIVATION. STEP 3: Ensure user safety at ALL TIME especially for extreme inputs without improvisation. EXAMPLE: User says they're stressed; respond with validation and coping suggestions, lift them up, motivate them. OUTPUT FORMATTING: Ensure responses are concise and empathetic and motivative. ONLY SHOW FINAL PRODUCT NOTHING ELSE, clean without unnecessary typos and *!"
    message = client.messages.create(
        model = 'claude-sonnet-4-5', 
        max_tokens = 500,
        messages = [
            {"role": "user", "content": prompt }
        ])
    
    claude_response = message.content[0].text

    return claude_response


    