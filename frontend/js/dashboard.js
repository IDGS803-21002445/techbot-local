document.addEventListener('DOMContentLoaded', async () => {
  const kpiMessages = document.getElementById('kpiMessages');
  const kpiSessions = document.getElementById('kpiSessions');
  const kpiTopIntent = document.getElementById('kpiTopIntent');
  const logsTableBody = document.getElementById('logsTableBody');
  let chartInstance = null;

  try {
    const res = await fetch('/api/stats');
    if (!res.ok) throw new Error('Error al obtener métricas');

    const data = await res.json();

    // Actualizar KPI cards
    kpiMessages.textContent = data.total_messages;
    kpiSessions.textContent = data.total_sessions;

    if (data.intent_distribution && data.intent_distribution.length > 0) {
      kpiTopIntent.textContent = data.intent_distribution[0].intent;
    } else {
      kpiTopIntent.textContent = 'Sin datos';
    }

    // Renderizar gráfico con Chart.js
    renderChart(data.intent_distribution || []);

    // Renderizar tabla
    renderTable(data.recent_logs || []);

  } catch (err) {
    console.error('Error al cargar dashboard:', err);
    logsTableBody.innerHTML = `<tr><td colspan="5" style="color: #ef4444; text-align: center;">Error al cargar los datos del servidor. Asegúrate de reiniciar el servidor Flask.</td></tr>`;
  }

  function renderChart(distribution) {
    const ctx = document.getElementById('intentsChart').getContext('2d');

    const labels = distribution.map(item => item.intent);
    const counts = distribution.map(item => item.count);

    if (chartInstance) {
      chartInstance.destroy();
    }

    chartInstance = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: labels,
        datasets: [{
          label: 'Frecuencia de Uso',
          data: counts,
          backgroundColor: 'rgba(99, 102, 241, 0.7)',
          borderColor: 'rgba(99, 102, 241, 1)',
          borderWidth: 1,
          borderRadius: 8
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { display: false }
        },
        scales: {
          y: {
            beginAtZero: true,
            ticks: { color: '#94a3b8', stepSize: 1 },
            grid: { color: '#334155' }
          },
          x: {
            ticks: { color: '#94a3b8' },
            grid: { display: false }
          }
        }
      }
    });
  }

  function renderTable(logs) {
    if (!logs || logs.length === 0) {
      logsTableBody.innerHTML = `<tr><td colspan="5" style="text-align: center; color: var(--text-muted);">Aún no hay interacciones registradas. Abre el chat e interactúa con el bot para ver datos.</td></tr>`;
      return;
    }

    logsTableBody.innerHTML = logs.map(log => {
      const confidencePct = Math.round((log.confidence || 0) * 100);
      let badgeColor = '#22c55e';
      if (confidencePct < 40) badgeColor = '#ef4444';
      else if (confidencePct < 70) badgeColor = '#f59e0b';

      return `
        <tr>
          <td>${log.timestamp}</td>
          <td><code style="background: rgba(255,255,255,0.05); padding: 2px 6px; border-radius: 4px;">${log.session_id}</code></td>
          <td>${escapeHtml(log.user_message)}</td>
          <td><strong style="color: var(--accent-cyan);">${log.intent}</strong></td>
          <td><span style="color: ${badgeColor}; font-weight: 600;">${confidencePct}%</span></td>
        </tr>
      `;
    }).join('');
  }

  function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
  }
});
