# 🤖 TechBot — Chatbot de Soporte Técnico con IA y NLP

Propietario: Proyecto para Entrevista de Chatbot Developer  
Stack: Python, Flask, scikit-learn, NLTK, SQLite, HTML5/CSS3/JavaScript, Chart.js

---

## 📌 Resumen del Proyecto

**TechBot** es un chatbot de atención y soporte técnico diseñado para resolver incidentes de Nivel 1 (conectividad, restablecimiento de contraseñas, rendimiento de hardware/software, pantallazos azules) y gestionar la escalación automática a un agente humano en Contact Center cuando la complejidad lo requiere.

---

## 🚀 Arquitectura y Componentes

1. **Frontend (UI/UX Conversacional):**
   - Interfaz web responsiva en Dark Mode con estilo Glassmorphism.
   - Indicador de escritura animado, respuestas rápidas (*Quick Replies*) y renderizado de respuestas en formato enriquecido.
   - Dashboard interactivo con gráficos en tiempo real (**Chart.js**) para visualización de analíticas.

2. **Backend (API REST con Flask):**
   - Endpoints `/api/chat`, `/api/stats` y `/api/health`.
   - Control de sesiones dinámicas (`session_id`).

3. **Motor NLP (Procesamiento de Lenguaje Natural):**
   - Clasificador de intenciones (*Intents*) basado en **TF-IDF Vectorization** y **Similitud Coseno** (`scikit-learn`).
   - Normalización de texto (limpieza de acentos, caracteres especiales y minúsculas).
   - Umbral de confianza (*Confidence Threshold*): si el nivel de coincidencia es bajo, activa una respuesta *fallback* orientativa.

4. **Base de Datos y Analítica (SQLite):**
   - Persistencia de cada interacción (`session_id`, mensaje usuario, respuesta bot, intent detectado, % de confianza y marca de tiempo).
   - Consulta de métricas para el dashboard directivas.

---

## 🛠️ Cómo Ejecutar el Proyecto

### 1. Iniciar el Servidor Backend
Abre tu terminal en la carpeta del proyecto y ejecuta:

```bash
python backend/app.py
```

### 2. Abrir en el Navegador
- 💬 **Interfaz del Chatbot:** [http://localhost:5000](http://localhost:5000)
- 📊 **Dashboard de Analítica:** [http://localhost:5000/dashboard](http://localhost:5000/dashboard)

---

## 🎤 Guía de Argumentación para la Entrevista

Cuando el entrevistador te pida presentar tu proyecto o explicar tu experiencia con Chatbots, puedes estructurar tu respuesta así:

> *"Diseñé e implementé **TechBot**, un bot de soporte técnico en Python/Flask con arquitectura en 3 capas (Frontend, API y Motor NLP). En lugar de usar reglas fijas, implementé un modelo NLP con TF-IDF Vectorization para entender la intención del usuario independientemente de la variante de su pregunta. Además, cuenta con un sistema de persisencia SQLite que registra cada conversación para alimentar un dashboard de analítica en tiempo real con intenciones más frecuentes y porcentaje de confianza del modelo, lo que permite auditar y mejorar el rendimiento conversacional continuamente."*
