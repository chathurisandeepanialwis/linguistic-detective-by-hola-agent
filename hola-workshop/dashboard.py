#!/usr/bin/env python3
"""
Sinhala & English NLP Dashboard — browser-based analysis tool

Start:  python3 dashboard.py        (default port 8080)
        python3 dashboard.py 9000   (custom port)

Open in browser: http://localhost:8080

No external packages required — uses only the Python standard library.
Charts are rendered via Chart.js loaded from CDN.
"""

import json
import http.server
import socketserver
import webbrowser
import sys
import os

from nlp_analysis import analyse_as_dict, SAMPLE_ENGLISH, SAMPLE_SINHALA, SAMPLE_MIXED


# ---------------------------------------------------------------------------
# Dashboard data endpoint
# ---------------------------------------------------------------------------

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    """Handle API requests and serve the dashboard HTML."""

    def _path_without_query(self):
        """Return the path portion of self.path (without query string)."""
        idx = self.path.find("?")
        return self.path[:idx] if idx >= 0 else self.path

    def do_GET(self):
        path = self._path_without_query()
        if path == "/api/analyse":
            return self.handle_analyse()
        elif path == "/api/samples":
            return self.handle_samples()
        else:
            # Serve the dashboard HTML
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(DASHBOARD_HTML.encode("utf-8"))

    def do_POST(self):
        path = self._path_without_query()
        if path == "/api/analyse":
            return self.handle_analyse_post()
        super().do_POST()

    def handle_analyse(self):
        """GET /api/analyse?text=... — analyse text from query string."""
        text = DashboardHandler._get_query_param(self.path, "text")
        if not text:
            self._send_json({"error": "Missing 'text' parameter"})
            return
        result = analyse_as_dict(text, "Custom Input")
        self._send_json(result)

    def handle_analyse_post(self):
        """POST /api/analyse with JSON body {\"text\": \"...\"}."""
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8")
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            self._send_json({"error": "Invalid JSON"}, status=400)
            return
        text = data.get("text", "")
        if not text:
            self._send_json({"error": "Missing 'text' field"})
            return
        result = analyse_as_dict(text, "Custom Input")
        self._send_json(result)

    def handle_samples(self):
        """GET /api/samples — return all sample texts with their analyses."""
        samples = []
        for label, texts in [
            ("English", SAMPLE_ENGLISH),
            ("Sinhala", SAMPLE_SINHALA),
            ("Mixed Language", SAMPLE_MIXED),
        ]:
            for i, text in enumerate(texts, 1):
                result = analyse_as_dict(text, f"{label} Sample {i}")
                samples.append(result)
        self._send_json(samples)

    def _send_json(self, data, status=200):
        """Return (status_code, json_bytes) so handlers can write them."""
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        # Write status line and headers manually to avoid parent class deps
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)
        return status, body

    @staticmethod
    def build_json_response(data, status=200):
        """Pure function: build JSON bytes without any HTTP machinery. Used by tests."""
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        return status, body

    @staticmethod
    def _get_query_param(path, name):
        """Extract a query parameter from a URL path string."""
        idx = path.find("?")
        if idx < 0:
            return None
        query = path[idx + 1:]
        for part in query.split("&"):
            key, _, value = part.partition("=")
            if key == name:
                from urllib.parse import unquote_plus
                return unquote_plus(value)
        return None

    def log_message(self, format, *args):
        """Suppress default logging to keep terminal clean."""
        pass


# ---------------------------------------------------------------------------
# Dashboard HTML (embedded CSS + JS + Chart.js from CDN)
# ---------------------------------------------------------------------------

DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sinhala & English NLP Dashboard</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js"></script>
<style>
  :root {
    --bg: #0f172a;
    --card: #1e293b;
    --card-hover: #263348;
    --accent: #38bdf8;
    --accent2: #818cf8;
    --accent3: #34d399;
    --accent4: #fb923c;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --border: #334155;
    --success: #22c55e;
    --warning: #f59e0b;
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.6;
    min-height: 100vh;
  }
  .header {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    border-bottom: 1px solid var(--border);
    padding: 1.5rem 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
  }
  .header h1 {
    font-size: 1.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  .header .badge {
    font-size: 0.75rem;
    background: var(--accent);
    color: var(--bg);
    padding: 0.25rem 0.75rem;
    border-radius: 999px;
    font-weight: 600;
  }
  .container { max-width: 1400px; margin: 0 auto; padding: 1.5rem; }

  /* Input section */
  .input-section {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
  }
  .input-section h2 {
    font-size: 1.1rem;
    margin-bottom: 0.75rem;
    color: var(--accent);
  }
  .input-row { display: flex; gap: 0.75rem; margin-bottom: 0.75rem; }
  textarea {
    flex: 1;
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    color: var(--text);
    padding: 0.75rem 1rem;
    font-size: 1rem;
    resize: vertical;
    min-height: 80px;
    font-family: inherit;
  }
  textarea:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px rgba(56,189,248,0.15); }
  button {
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    color: var(--bg);
    border: none;
    padding: 0.75rem 1.5rem;
    border-radius: 8px;
    font-size: 0.95rem;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.1s, opacity 0.2s;
    white-space: nowrap;
  }
  button:hover { opacity: 0.9; transform: translateY(-1px); }
  button:active { transform: translateY(0); }
  button.secondary {
    background: var(--border);
    color: var(--text);
  }
  .sample-buttons { display: flex; flex-wrap: wrap; gap: 0.5rem; }
  .sample-btn {
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--muted);
    padding: 0.4rem 0.8rem;
    border-radius: 6px;
    font-size: 0.8rem;
    cursor: pointer;
    transition: all 0.2s;
  }
  .sample-btn:hover { border-color: var(--accent); color: var(--text); }

  /* Stats cards */
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 1rem;
    margin-bottom: 1.5rem;
  }
  .stat-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem;
    text-align: center;
    transition: border-color 0.2s;
  }
  .stat-card:hover { border-color: var(--accent); }
  .stat-card .value {
    font-size: 2rem;
    font-weight: 700;
    background: linear-gradient(135deg, var(--accent), var(--accent3));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  .stat-card .label {
    font-size: 0.8rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-top: 0.25rem;
  }

  /* Charts grid */
  .charts-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
    gap: 1.5rem;
    margin-bottom: 1.5rem;
  }
  .chart-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem;
  }
  .chart-card h3 {
    font-size: 0.95rem;
    color: var(--muted);
    margin-bottom: 1rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }
  .chart-container { position: relative; height: 280px; }

  /* Mixed language alert */
  .mixed-alert {
    background: linear-gradient(135deg, rgba(251,146,60,0.15), rgba(245,158,11,0.1));
    border: 1px solid var(--warning);
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin-bottom: 1.5rem;
    display: none;
  }
  .mixed-alert.visible { display: block; }
  .mixed-alert h3 { color: var(--warning); font-size: 0.95rem; margin-bottom: 0.5rem; }
  .segment-list { display: flex; flex-direction: column; gap: 0.4rem; }
  .segment-item {
    background: var(--bg);
    border-radius: 6px;
    padding: 0.5rem 0.75rem;
    font-size: 0.9rem;
  }
  .segment-lang {
    display: inline-block;
    font-size: 0.7rem;
    padding: 0.15rem 0.5rem;
    border-radius: 4px;
    font-weight: 600;
    margin-right: 0.5rem;
  }
  .segment-lang.si { background: #22c55e33; color: #22c55e; }
  .segment-lang.en { background: #38bdf833; color: #38bdf8; }

  /* Word frequency tables */
  .word-tables {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1.5rem;
    margin-bottom: 1.5rem;
  }
  .word-table-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem;
  }
  .word-table-card h3 {
    font-size: 0.95rem;
    color: var(--muted);
    margin-bottom: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }
  table { width: 100%; border-collapse: collapse; }
  th, td {
    text-align: left;
    padding: 0.5rem 0.75rem;
    border-bottom: 1px solid var(--border);
    font-size: 0.85rem;
  }
  th { color: var(--muted); font-weight: 600; }
  td:last-child { text-align: right; font-weight: 600; color: var(--accent); }
  tr:last-child td { border-bottom: none; }

  /* Loading state */
  .loading {
    text-align: center;
    padding: 3rem;
    color: var(--muted);
  }
  .spinner {
    display: inline-block;
    width: 32px;
    height: 32px;
    border: 3px solid var(--border);
    border-top-color: var(--accent);
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
    margin-bottom: 0.75rem;
  }
  @keyframes spin { to { transform: rotate(360deg); } }

  /* Samples panel */
  .samples-panel {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem;
    margin-bottom: 1.5rem;
    display: none;
  }
  .samples-panel.visible { display: block; }
  .samples-panel h3 {
    font-size: 0.95rem;
    color: var(--muted);
    margin-bottom: 0.75rem;
  }
  .sample-result {
    background: var(--bg);
    border-radius: 8px;
    padding: 1rem;
    margin-bottom: 0.75rem;
  }
  .sample-result .sr-label {
    font-weight: 600;
    color: var(--accent);
    font-size: 0.85rem;
    margin-bottom: 0.25rem;
  }
  .sample-result .sr-text {
    color: var(--muted);
    font-size: 0.85rem;
    margin-bottom: 0.5rem;
  }
  .sample-result .sr-stats {
    display: flex;
    gap: 1rem;
    flex-wrap: wrap;
  }
  .sample-result .sr-stat {
    font-size: 0.8rem;
  }
  .sample-result .sr-stat span { color: var(--accent); font-weight: 600; }

  /* Responsive */
  @media (max-width: 768px) {
    .charts-grid { grid-template-columns: 1fr; }
    .stats-grid { grid-template-columns: repeat(2, 1fr); }
    .header { padding: 1rem; }
    .container { padding: 1rem; }
  }

  /* Footer */
  .footer {
    text-align: center;
    padding: 1rem;
    color: var(--muted);
    font-size: 0.75rem;
    border-top: 1px solid var(--border);
    margin-top: 2rem;
  }
  .footer a {
    color: var(--accent);
    text-decoration: none;
  }
  .footer a:hover {
    text-decoration: underline;
  }
</style>
</head>
<body>

<div class="header">
  <h1>📊 Sinhala & English NLP Dashboard</h1>
  <span class="badge">Stdlib Only</span>
</div>

<div class="container">

  <!-- Input Section -->
  <div class="input-section">
    <h2>Enter Text to Analyse</h2>
    <div class="input-row">
      <textarea id="textInput" placeholder="Type or paste Sinhala, English, or mixed-language text here...&#10;&#10;Example: මම කොළඹ යනවා I am going to Colombo."></textarea>
      <button onclick="analyseText()" style="align-self:flex-end;">Analyse</button>
    </div>
    <div class="sample-buttons">
      <button class="sample-btn" onclick="loadSample('english')">🇬🇧 English</button>
      <button class="sample-btn" onclick="loadSample('sinhala')">🇱🇰 Sinhala</button>
      <button class="sample-btn" onclick="loadSample('mixed')">🌐 Mixed</button>
      <button class="sample-btn" onclick="loadSamples()">📋 All Samples</button>
    </div>
  </div>

  <!-- Results area -->
  <div id="results">
    <div class="loading">
      <div class="spinner"></div>
      <div>Enter text above and click Analyse</div>
    </div>
  </div>

</div>

<script>
const CHART_COLORS = ['#38bdf8','#818cf8','#34d399','#fb923c','#f472b6','#a78bfa','#22d3ee','#fbbf24'];

let charts = {};

function destroyChart(id) {
  if (charts[id]) { charts[id].destroy(); delete charts[id]; }
}

async function analyseText() {
  const text = document.getElementById('textInput').value.trim();
  if (!text) { alert('Please enter some text'); return; }
  showLoading();
  try {
    const resp = await fetch(`/api/analyse?text=${encodeURIComponent(text)}`);
    const data = await resp.json();
    renderResults(data);
  } catch(e) {
    document.getElementById('results').innerHTML = `<div class="loading"><div style="color:#ef4444">Error: ${e.message}</div></div>`;
  }
}

async function loadSamples() {
  showLoading();
  try {
    const resp = await fetch('/api/samples');
    const samples = await resp.json();
    renderSamples(samples);
  } catch(e) {
    document.getElementById('results').innerHTML = `<div class="loading"><div style="color:#ef4444">Error: ${e.message}</div></div>`;
  }
}

function loadSample(type) {
  const samples = {
    english: [
      'Sri Lanka is a beautiful island country in South Asia.',
      'Natural language processing helps computers understand human language.',
      'The quick brown fox jumps over the lazy dog near the river bank.',
      'Machine learning algorithms can analyse text in multiple languages simultaneously.',
      'Education is the most powerful weapon which you can use to change the world.',
      'The weather in Colombo is warm and humid throughout the year with occasional rain.',
      'Reading books regularly improves vocabulary and critical thinking skills significantly.',
      'Technology has transformed how people communicate and share information globally.'
    ],
    sinhala: [
      'ශ්‍රී ලංකාව දක්ෂිණ ආසියාවේ පිහිටි අලංකාර දූපතකි.',
      'ස්වාභාවික භාෂා සැකසුම මගින් පරිගණකවලට මනුෂ්‍ය භාෂාව තේරුම් ගැනීමට උදව් වේ.',
      'කොළඹ ශ්‍රී ලංකාවේ විශාලතම නගරයයි.',
      'ශික්ෂණය යනු ලෝකය වෙනස් කිරීමට ඔබට භාවිතා කළ හැකි බලගතු අවියකි.',
      'පොත් කියවීම සතිපතා කරන්න. එමගින් ඔබේ වචන සම්පත වැඩි වේ.',
      'අනුරාධපුරය ශ්‍රී ලංකාවේ පැරණිතම නගර අතරින් එකකි.',
      'සයුරේ ජීවිත විවිධත්වය ඉතා වැදගත් වන අතර එය ආරක්ෂා කළ යුතුය.',
      'තාක්ෂණය මිනිසුන් එකිනෙක සම්බන්ධ කර ගැනීමට උදව් වේ.'
    ],
    mixed: [
      'මම කොළඹ යනවා I am going to Colombo.',
      'Sri Lanka is a beautiful island country ශ්‍රී ලංකාව සුන්දර රටකි.',
      'Natural language processing helps computers understand human language ස්වාභාවික භාෂා සැකසුම පරිගණකවලට උදව් වේ.',
      'මම පොත කියවමි I read books every day.',
      'Education is important අධ්‍යාපනය ඉතා වැදගත් වේ.',
      'Colombo is the capital city of Sri Lanka කොළඹ ශ්‍රී ලංකාවේ වාණිජ නගරයයි.',
      'We love our country මෙම රට අපි ආදරය කරමු.',
      'Technology changes everything තාක්ෂණය සියල්ල වෙනස් කරයි.'
    ]
  };
  const texts = samples[type] || [];
  const labels = { english: '🇬🇧 English', sinhala: '🇱🇰 Sinhala', mixed: '🌐 Mixed' };
  let html = `<div class="mixed-alert visible"><h3>📋 ${labels[type]} Samples</h3>`;
  texts.forEach((t, i) => {
    html += `<div class="segment-item" style="cursor:pointer" onclick="document.getElementById('textInput').value=\`${t.replace(/`/g,'\\`')}\`; analyseText();">
      <strong>${labels[type]} ${i+1}:</strong> ${t.substring(0,80)}${t.length>80?'...':''}
    </div>`;
  });
  html += '</div>';
  document.getElementById('results').innerHTML = html;
}

function showLoading() {
  document.getElementById('results').innerHTML = `<div class="loading"><div class="spinner"></div><div>Analyzing...</div></div>`;
}

function renderResults(data) {
  // Destroy old charts
  Object.keys(charts).forEach(k => destroyChart(k));

  let html = '';

  // Mixed language alert
  if (data.mixed_language_detected) {
    html += `<div class="mixed-alert visible">
      <h3>⚠️ Mixed Language Detected!</h3>
      <div class="segment-list">`;
    data.language_segments.forEach(seg => {
      const cls = seg.language === 'si' ? 'si' : 'en';
      html += `<div class="segment-item"><span class="segment-lang ${cls}">${seg.language.toUpperCase()}</span>${seg.text}</div>`;
    });
    html += `</div></div>`;
  }

  // Stats cards
  html += `<div class="stats-grid">
    <div class="stat-card"><div class="value">${data.word_count}</div><div class="label">Words</div></div>
    <div class="stat-card"><div class="value">${data.sentence_count}</div><div class="label">Sentences</div></div>
    <div class="stat-card"><div class="value">${data.unique_word_count}</div><div class="label">Unique Words</div></div>
    <div class="stat-card"><div class="value">${data.lexical_diversity_ttr}</div><div class="label">TTR</div></div>
    <div class="stat-card"><div class="value">${data.hapax_legomena_ratio}</div><div class="label">Hapax Ratio</div></div>
    <div class="stat-card"><div class="value">${data.word_length_avg}</div><div class="label">Avg Length</div></div>
  </div>`;

  // Charts
  html += `<div class="charts-grid">`;

  // Top words bar chart
  const topWords = data.top_words.slice(0, 10);
  if (topWords.length) {
    html += `<div class="chart-card"><h3>Top Words</h3>
      <div class="chart-container"><canvas id="chart-topwords"></canvas></div></div>`;
  }

  // Length distribution
  if (Object.keys(data.length_distribution).length) {
    html += `<div class="chart-card"><h3>Word Length Distribution</h3>
      <div class="chart-container"><canvas id="chart-lengthdist"></canvas></div></div>`;
  }

  // TTR & Hapax doughnut
  html += `<div class="chart-card"><h3>Vocabulary Metrics</h3>
      <div class="chart-container"><canvas id="chart-metrics"></canvas></div></div>`;

  // Bigrams
  if (data.bigrams && data.bigrams.length) {
    html += `<div class="chart-card"><h3>Top Bigrams</h3>
      <div class="chart-container"><canvas id="chart-bigrams"></canvas></div></div>`;
  }

  html += `</div>`;

  // Per-script word tables
  const siWords = Object.entries(data.si_words || {}).slice(0, 10);
  const enWords = Object.entries(data.en_words || {}).slice(0, 10);
  if (siWords.length || enWords.length) {
    html += `<div class="word-tables">`;
    if (siWords.length) {
      html += `<div class="word-table-card"><h3>🟢 Sinhala Words</h3><table><thead><tr><th>Word</th><th>Count</th></tr></thead><tbody>`;
      siWords.forEach(([w,c]) => html += `<tr><td>${w}</td><td>${c}</td></tr>`);
      html += `</tbody></table></div>`;
    }
    if (enWords.length) {
      html += `<div class="word-table-card"><h3>🔵 English Words</h3><table><thead><tr><th>Word</th><th>Count</th></tr></thead><tbody>`;
      enWords.forEach(([w,c]) => html += `<tr><td>${w}</td><td>${c}</td></tr>`);
      html += `</tbody></table></div>`;
    }
    html += `</div>`;
  }

  document.getElementById('results').innerHTML = html;

  // Render charts after DOM update
  requestAnimationFrame(() => {
    renderTopWordsChart(topWords);
    renderLengthDistChart(data.length_distribution);
    renderMetricsChart(data);
    renderBigramsChart(data.bigrams);
  });
}

function renderSamples(samples) {
  let html = `<div class="mixed-alert visible"><h3>📋 All Sample Analyses</h3>`;
  samples.forEach(s => {
    html += `<div class="sample-result">
      <div class="sr-label">${s.label}</div>
      <div class="sr-text">${s.text_preview}</div>
      <div class="sr-stats">
        <div class="sr-stat">Words: <span>${s.word_count}</span></div>
        <div class="sr-stat">Unique: <span>${s.unique_word_count}</span></div>
        <div class="sr-stat">TTR: <span>${s.lexical_diversity_ttr}</span></div>
        <div class="sr-stat">Lang: <span>${s.language}</span></div>
      </div>
    </div>`;
  });
  html += '</div>';
  document.getElementById('results').innerHTML = html;
}

function renderTopWordsChart(words) {
  if (!words.length) return;
  const ctx = document.getElementById('chart-topwords');
  if (!ctx) return;
  charts['topwords'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: words.map(w => w[0]),
      datasets: [{
        label: 'Frequency',
        data: words.map(w => w[1]),
        backgroundColor: CHART_COLORS.slice(0, words.length),
        borderRadius: 6,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { ticks: { color: '#94a3b8', maxRotation: 45 }, grid: { display: false } },
        y: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' }, beginAtZero: true }
      }
    }
  });
}

function renderLengthDistChart(dist) {
  if (!Object.keys(dist).length) return;
  const ctx = document.getElementById('chart-lengthdist');
  if (!ctx) return;
  const keys = Object.keys(dist).map(Number).sort((a,b)=>a-b);
  const vals = keys.map(k => dist[k]);
  charts['lengthdist'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: keys.map(k => `${k} chars`),
      datasets: [{
        label: 'Words of this length',
        data: vals,
        backgroundColor: '#34d399',
        borderRadius: 6,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { ticks: { color: '#94a3b8' }, grid: { display: false } },
        y: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' }, beginAtZero: true }
      }
    }
  });
}

function renderMetricsChart(data) {
  const ctx = document.getElementById('chart-metrics');
  if (!ctx) return;
  charts['metrics'] = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: ['Lexical Diversity (TTR)', 'Hapax Ratio'],
      datasets: [{
        data: [data.lexical_diversity_ttr * 100, data.hapax_legomena_ratio * 100],
        backgroundColor: ['#38bdf8', '#818cf8'],
        borderWidth: 0,
      }]
    },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { position: 'bottom', labels: { color: '#94a3b8', padding: 20 } },
        tooltip: { callbacks: { label: ctx => `${ctx.label}: ${ctx.parsed.toFixed(1)}%` } }
      },
      cutout: '65%',
    }
  });
}

function renderBigramsChart(bigrams) {
  if (!bigrams || !bigrams.length) return;
  const ctx = document.getElementById('chart-bigrams');
  if (!ctx) return;
  const labels = bigrams.map(b => `${b[0].first} → ${b[0].second}`);
  const data = bigrams.map(b => b[1]);
  charts['bigrams'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: labels,
      datasets: [{
        label: 'Frequency',
        data: data,
        backgroundColor: '#fb923c',
        borderRadius: 6,
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true, maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' }, beginAtZero: true },
        y: { ticks: { color: '#94a3b8' }, grid: { display: false } }
      }
    }
  });
}

// Allow Ctrl+Enter to analyse
document.getElementById('textInput').addEventListener('keydown', e => {
  if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) analyseText();
});
</script>

<div class="footer">
  Built with <a href="https://cloudgpu.io/agent/hola-ai-agent" target="_blank" rel="noopener">Hola Coder v1.36.0</a> · CloudGPU.io
</div>

</body>
</html>
"""


# ---------------------------------------------------------------------------
# Server
# ---------------------------------------------------------------------------

class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    """Handle requests in separate threads for better responsiveness."""
    daemon_threads = True


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    host = sys.argv[2] if len(sys.argv) > 2 else "0.0.0.0"

    # Set the directory for SimpleHTTPRequestHandler
    DashboardHandler.directory = os.getcwd()

    with ThreadedHTTPServer((host, port), DashboardHandler) as httpd:
        url = f"http://localhost:{port}"
        print(f"{'='*50}")
        print(f"  Sinhala & English NLP Dashboard")
        print(f"  Open: {url}")
        if host == "0.0.0.0":
            import socket
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                local_ip = s.getsockname()[0]
                s.close()
                lan_url = f"http://{local_ip}:{port}"
                print(f"  LAN:   {lan_url}")
                print(f"\n  To share publicly, use a tunnel:")
                print(f"    ngrok http {port}")
                print(f"    or:  cloudflared tunnel --url http://localhost:{port}")
            except Exception:
                pass
        print(f"\n  Press Ctrl+C to stop\n")
        try:
            webbrowser.open(url)
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down...")


if __name__ == "__main__":
    main()
