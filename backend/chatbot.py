import json
import random
import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class TechBotNLP:
    def __init__(self, intents_filepath):
        self.intents_filepath = intents_filepath
        self.intents = []
        self.patterns = []
        self.tags = []
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.load_intents()
        self.train_model()

    def clean_text(self, text):
        """Limpia el texto convirtiendo a minúsculas y removiendo caracteres especiales."""
        text = text.lower()
        text = re.sub(r'[áàäâ]', 'a', text)
        text = re.sub(r'[éèëê]', 'e', text)
        text = re.sub(r'[íìïî]', 'i', text)
        text = re.sub(r'[óòöô]', 'o', text)
        text = re.sub(r'[úùüû]', 'u', text)
        text = re.sub(r'[^a-z0-9\s]', '', text)
        return text.strip()

    def load_intents(self):
        """Carga el archivo JSON con los intents y respuestas."""
        if not os.path.exists(self.intents_filepath):
            raise FileNotFoundError(f"No se encontró el archivo de intents en: {self.intents_filepath}")

        with open(self.intents_filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.intents = data['intents']

        for intent in self.intents:
            for pattern in intent['patterns']:
                cleaned_pattern = self.clean_text(pattern)
                if cleaned_pattern:
                    self.patterns.append(cleaned_pattern)
                    self.tags.append(intent['tag'])

    def train_model(self):
        """Entrena el vectorizador TF-IDF con los patrones conocidos."""
        if self.patterns:
            self.tfidf_matrix = self.vectorizer.fit_transform(self.patterns)

    def predict_intent(self, user_message, confidence_threshold=0.2):
        """
        Predice la intencion del mensaje del usuario calculando similitud de coseno.
        Retorna: (intent_tag, response_text, confidence_score)
        """
        cleaned_input = self.clean_text(user_message)
        if not cleaned_input:
            return "desconocido", "Por favor ingresa una pregunta o problema válido.", 0.0

        # Transformar el mensaje del usuario al espacio TF-IDF
        input_vector = self.vectorizer.transform([cleaned_input])

        # Calcular similitud coseno con todos los patrones conocidos
        similarities = cosine_similarity(input_vector, self.tfidf_matrix).flatten()
        max_idx = similarities.argmax()
        max_score = float(similarities[max_idx])

        if max_score < confidence_threshold:
            fallback_response = (
                "🤖 No logré comprender del todo tu consulta.\n\n"
                "Puedes intentar reestructurar tu pregunta o seleccionar uno de estos temas comunes:\n"
                "• *'Tengo problemas con mi internet'*\n"
                "• *'Olvidé mi contraseña'*\n"
                "• *'Mi computadora está lenta'*\n"
                "• *'Quiero hablar con un agente humano'*"
            )
            return "fallback", fallback_response, max_score

        predicted_tag = self.tags[max_idx]

        # Buscar respuesta correspondiente al intent
        for intent in self.intents:
            if intent['tag'] == predicted_tag:
                response = random.choice(intent['responses'])
                if predicted_tag == "escalar_humano":
                    ticket_id = random.randint(1000, 9999)
                    response += f"{ticket_id}#\nUn representante de Contact Center te contactará vía correo o teléfono en menos de 15 minutos."
                return predicted_tag, response, round(max_score, 4)

        return "desconocido", "Lo siento, ocurrió un problema al procesar tu solicitud.", 0.0
