import os
from flask import Flask, request, jsonify, send_from_directory
import traceback
try:
    import openai
except Exception:
    openai = None

app = Flask(__name__, static_folder='static', static_url_path='')

# Simple rule-based fallback assistant if OpenAI isn't configured
def fallback_reply(message):
    message_lower = message.lower()
    if any(g in message_lower for g in ['hi', 'hello', 'hey']):
        return "Hello! How can I help you today?"
    if 'help' in message_lower or 'how' in message_lower:
        return "I can answer simple questions, echo messages, or use the OpenAI API if you set OPENAI_API_KEY."
    if 'time' in message_lower:
        from datetime import datetime
        return f"The server time is {datetime.utcnow().isoformat()} UTC."
    return "You said: " + message

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json(force=True)
        user_msg = data.get('message', '')

        # Use OpenAI if available
        openai_api_key = os.getenv('OPENAI_API_KEY')
        if openai and openai_api_key:
            openai.api_key = openai_api_key
            try:
                response = openai.ChatCompletion.create(
                    model=os.getenv('OPENAI_MODEL', 'gpt-4o-mini'),
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant."},
                        {"role": "user", "content": user_msg}
                    ],
                    max_tokens=512,
                    temperature=0.7,
                )
                assistant_text = response['choices'][0]['message']['content'].strip()
                return jsonify({'reply': assistant_text})
            except Exception as e:
                print("OpenAI error:", e)
                traceback.print_exc()
                return jsonify({'reply': fallback_reply(user_msg), 'warning': 'OpenAI failed; fallback used.'})
        else:
            return jsonify({'reply': fallback_reply(user_msg)})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    # ALWAYS run on port 7000
    port = 7000
    print(f"Running on http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)

