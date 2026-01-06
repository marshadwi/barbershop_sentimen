document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('form');
  const resultEl = document.getElementById('result');
  const historyEl = document.getElementById('history');

  async function fetchHistory() {
    try {
      const r = await fetch('/history');
      const items = await r.json();
      if (!Array.isArray(items)) return;
      historyEl.innerHTML = items.map(i => {
        return `<div class="card mb-2"><div class="card-body"><p class="mb-1">${escapeHtml(i.review)}</p><small class="text-muted">${i.sentiment} • ${new Date(i.created_at).toLocaleString()}</small></div></div>`;
      }).join('');
    } catch (e) {
      historyEl.innerText = 'Gagal memuat riwayat';
    }
  }

  form.addEventListener('submit', async (ev) => {
    ev.preventDefault();
    const review = document.getElementById('review').value;
    resultEl.innerHTML = 'Memproses...';
    try {
      const res = await fetch('/predict', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({review})
      });
      const j = await res.json();
      if (j.error) {
        resultEl.innerHTML = `<div class="alert alert-danger">${escapeHtml(j.error)}</div>`;
      } else {
        resultEl.innerHTML = `<div class="alert alert-success">Sentimen: <strong>${escapeHtml(j.sentiment)}</strong></div>`;
        document.getElementById('review').value = '';
        fetchHistory();
      }
    } catch (e) {
      resultEl.innerHTML = `<div class="alert alert-danger">Terjadi kesalahan</div>`;
    }
  });

  function escapeHtml(s) {
    return (s||'').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  fetchHistory();
});
