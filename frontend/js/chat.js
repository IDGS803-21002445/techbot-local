document.addEventListener('DOMContentLoaded', () => {
  const chatForm = document.getElementById('chatForm');
  const userInput = document.getElementById('userInput');
  const chatMessages = document.getElementById('chatMessages');

  // Generar o recuperar sessionId
  let sessionId = localStorage.getItem('techbot_session_id');
  if (!sessionId) {
    sessionId = 'sess_' + Math.random().toString(36).substring(2, 9);
    localStorage.setItem('techbot_session_id', sessionId);
  }

  // Form submit event
  chatForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const text = userInput.value.strip ? userInput.value.trim() : userInput.value;
    if (text) {
      sendMessage(text);
      userInput.value = '';
    }
  });

  // Enviar mensaje al backend Flask
  async function sendMessage(messageText) {
    appendMessage(messageText, 'user');
    showTypingIndicator();

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: messageText,
          session_id: sessionId
        })
      });

      removeTypingIndicator();

      if (!response.ok) {
        throw new Error('Error al comunicarse con la API de TechBot');
      }

      const data = await response.json();
      appendMessage(data.bot_response, 'bot', data.intent, data.confidence);

    } catch (err) {
      removeTypingIndicator();
      appendMessage('❌ Ocurrió un error de conexión con el servidor de soporte. Por favor intenta más tarde.', 'bot');
      console.error(err);
    }
  }

  // Renderizar mensaje en pantalla
  function appendMessage(text, sender, intent = null, confidence = null) {
    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', sender);

    const avatarDiv = document.createElement('div');
    avatarDiv.classList.add('avatar');
    avatarDiv.textContent = sender === 'user' ? '👤' : '🤖';

    const bubbleDiv = document.createElement('div');
    bubbleDiv.classList.add('bubble');

    // Parsear markdown básico (**negrita**, saltos de línea)
    let formattedText = text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/\n/g, '<br>');

    bubbleDiv.innerHTML = formattedText;

    if (sender === 'bot' && intent && confidence !== null) {
      const tagDiv = document.createElement('span');
      tagDiv.classList.add('confidence-tag');
      const pct = Math.round(confidence * 100);
      tagDiv.textContent = `Intent: ${intent} | Confianza NLP: ${pct}%`;
      bubbleDiv.appendChild(tagDiv);
    }

    msgDiv.appendChild(avatarDiv);
    msgDiv.appendChild(bubbleDiv);

    chatMessages.appendChild(msgDiv);
    scrollToBottom();
  }

  // Indicador de escritura animado
  function showTypingIndicator() {
    const indicatorDiv = document.createElement('div');
    indicatorDiv.classList.add('message', 'bot');
    indicatorDiv.id = 'typingIndicator';

    indicatorDiv.innerHTML = `
      <div class="avatar">🤖</div>
      <div class="bubble">
        <div class="typing-dots">
          <div class="dot"></div>
          <div class="dot"></div>
          <div class="dot"></div>
        </div>
      </div>
    `;
    chatMessages.appendChild(indicatorDiv);
    scrollToBottom();
  }

  function removeTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) {
      indicator.remove();
    }
  }

  function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }

  // Exponer función de respuestas rápidas globalmente
  window.sendQuickReply = function (text) {
    sendMessage(text);
  };
});
