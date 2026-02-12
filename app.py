from flask import Flask, render_template_string
import os
import requests

app = Flask(__name__)

GROQ_API_KEY = os.getenv('GROQ_API_KEY', 'NOAPIKEY')
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

def check_api_key_status():
    return "API_FOUND" if GROQ_API_KEY != "NOAPIKEY" else "API_NOT_FOUND"

def request_ai_model(text):
    if GROQ_API_KEY == "NOAPIKEY":
        return "⚠️ API KEY NOT FOUND - Please set GROQ_API_KEY environment variable"
    
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    body = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "your name is hanie and you created dodkani"
            },
            {
                "role": "user",
                "content": text
            }
        ],
        "max_tokens": 500,
        "temperature": 0.8
    }
    
    try:
        response = requests.post(
            GROQ_API_URL,
            headers=headers,
            json=body,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            error_msg = f"API Error ({response.status_code})"
            try:
                error_detail = response.json().get('error', {}).get('message', '')
                if error_detail:
                    error_msg += f": {error_detail}"
            except:
                pass
            return error_msg
            
    except requests.exceptions.Timeout:
        return "⏱️ Request timeout - Please try again"
    except requests.exceptions.ConnectionError:
        return "🔌 Connection error - Check your internet"
    except Exception as e:
        return f"❌ Unexpected error: {str(e)[:100]}"

@app.route("/")
def index():
    response = request_ai_model("how are you?! :)")
    return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Groq AI Test</title>
            <style>
                body { font-family: Arial; padding: 20px; }
                h1 { color: #333; }
            </style>
        </head>
        <body>
            <h1>🤖 AI Response:</h1>
            <div style="background: #f5f5f5; padding: 15px; border-radius: 5px;">
                {{ response|safe }}
            </div>
        </body>
        </html>
    """, response=response)

@app.route("/test_server")
def server():
    api_key_status = check_api_key_status()
    return {
        "message": "Server is running",
        "API_KEY": api_key_status,
        "endpoints": ["/", "/test_server"]
    }

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)