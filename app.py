from flask import Flask , render_template_string
import os
import requests

app = Flask(__name__)

#api_key

#main URL https://api.groq.com/openai/v2/chat/completions

GROQ_API_KEY = os.getenv('GROQ_API_KEY' , 'NOAPIKEY')
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

#مدل های موجود رایگان در گراک
# - llama-3.1-8b-instance (سریع و خوب)
# - mixtral-8x7b-32768 (قدرتمند)
# - llama-3.3-70b-versatile (خیلی خوب)
# - gemma-7b-it (سریع)

def check_api_key_status():
    if GROQ_API_KEY == "NOAPIKEY":
        return "API_NOT_FOUND"
    else:
        return "API_FOUNDED"
    
def request_ai_model(text):
    if GROQ_API_KEY == "NOAPIKEY":
        return "API_NOT FOUND"

@app.route("/")
def index():
    return render_template_string("<h1> hello world")

@app.route("/test_server")
def server():
    api_key_status = check_api_key_status()
    return {"message":"server is running" , "API_KEY" : api_key_status}

if __name__ == "__main__":
    app.run(debug=True , host="0.0.0.0" , port=5000)