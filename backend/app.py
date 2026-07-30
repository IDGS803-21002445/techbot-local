import site
import sys
sys.path.insert(0, site.getusersitepackages())

import os
import uuid
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from chatbot import TechBotNLP
from database import init_db, save_conversation, get_stats


# Directorio raíz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')
INTENTS_PATH = os.path.join(os.path.dirname(__file__), 'intents.json')

# Inicializar Flask y habilitar CORS
app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
CORS(app)

# Inicializar base de datos y motor NLP
init_db()
bot = TechBotNLP(INTENTS_PATH)

# Servir Frontend
@app.route('/')
def index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/dashboard')
def dashboard_page():
    return send_from_directory(FRONTEND_DIR, 'dashboard.html')

# Endpoints de API REST
@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json or {}
    user_message = data.get('message', '').strip()
    session_id = data.get('session_id') or str(uuid.uuid4())[:8]

    if not user_message:
        return jsonify({
            'error': 'El mensaje no puede estar vacío'
        }), 400

    # Procesar con el motor NLP
    intent, response_text, confidence = bot.predict_intent(user_message)

    # Guardar en base de datos
    save_conversation(session_id, user_message, response_text, intent, confidence)

    return jsonify({
        'session_id': session_id,
        'user_message': user_message,
        'bot_response': response_text,
        'intent': intent,
        'confidence': confidence
    })

@app.route('/api/stats', methods=['GET'])
def stats():
    metrics = get_stats()
    return jsonify(metrics)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'online',
        'bot_name': 'TechBot Support',
        'intents_loaded': len(bot.intents)
    })

if __name__ == '__main__':
    print("[INFO] Iniciando servidor TechBot en http://localhost:5000")
    print("[INFO] Dashboard disponible en http://localhost:5000/dashboard")
    app.run(host='0.0.0.0', port=5000, debug=True)

