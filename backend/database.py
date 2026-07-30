import sqlite3
import os
from datetime import datetime

DB_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
DB_PATH = os.path.join(DB_FOLDER, 'techbot.db')

def init_db():
    """Inicializa la base de datos SQLite y crea las tablas necesarias."""
    if not os.path.exists(DB_FOLDER):
        os.makedirs(DB_FOLDER)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            intent TEXT NOT NULL,
            confidence REAL NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

def save_conversation(session_id, user_message, bot_response, intent, confidence):
    """Guarda un registro de conversacion entre usuario y bot."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO conversations (session_id, user_message, bot_response, intent, confidence, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (session_id, user_message, bot_response, intent, confidence, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    conn.commit()
    conn.close()

def get_stats():
    """Retorna metricas resumidas para el dashboard de analitica."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Total de interacciones
    cursor.execute('SELECT COUNT(*) FROM conversations')
    total_messages = cursor.fetchone()[0]

    # Total de sesiones únicas
    cursor.execute('SELECT COUNT(DISTINCT session_id) FROM conversations')
    total_sessions = cursor.fetchone()[0]

    # Distribución por Intent
    cursor.execute('''
        SELECT intent, COUNT(*) as count 
        FROM conversations 
        GROUP BY intent 
        ORDER BY count DESC
    ''')
    intent_distribution = [{"intent": row[0], "count": row[1]} for row in cursor.fetchall()]

    # Últimas 15 conversaciones
    cursor.execute('''
        SELECT session_id, user_message, bot_response, intent, confidence, timestamp 
        FROM conversations 
        ORDER BY id DESC 
        LIMIT 15
    ''')
    recent_logs = [
        {
            "session_id": row[0],
            "user_message": row[1],
            "bot_response": row[2],
            "intent": row[3],
            "confidence": row[4],
            "timestamp": row[5]
        }
        for row in cursor.fetchall()
    ]

    conn.close()

    return {
        "total_messages": total_messages,
        "total_sessions": total_sessions,
        "intent_distribution": intent_distribution,
        "recent_logs": recent_logs
    }
