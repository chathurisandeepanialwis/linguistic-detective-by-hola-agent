#!/usr/bin/env python3
"""
Sinhala & English NLP Dashboard — zero-install, browser-based analysis tool

Start:  python3 dashboard.py        (default port 8080)
        python3 dashboard.py 9000   (custom port)

Open in browser: http://localhost:8080

No external packages required. All NLP logic runs client-side in JavaScript.
Charts are rendered via Chart.js loaded from CDN.
"""

import http.server
import socketserver
import webbrowser
import sys
import os

from nlp_analysis import analyse_text


# ---------------------------------------------------------------------------
# Sample data for the "All Samples" view
# ---------------------------------------------------------------------------

SAMPLE_ENGLISH = [
    "Sri Lanka is a beautiful island country in South Asia.",
    "Natural language processing helps computers understand human language.",
    "The quick brown fox jumps over the lazy dog near the river bank.",
    "Machine learning algorithms can analyse text in multiple languages simultaneously.",
    "Education is the most powerful weapon which you can use to change the world.",
    "The weather in Colombo is warm and humid throughout the year with occasional rain.",
    "Reading books regularly improves vocabulary and critical thinking skills significantly.",
    "Technology has transformed how people communicate and share information globally.",
]

SAMPLE_SINHALA = [
    "ශ්‍රී ලංකාව දක්ෂිණ ආසියාවේ පිහිටි අලංකාර දූපතකි.",
    "ස්වාභාවික භාෂා සැකසුම මගින් පරිගණකවලට මනුෂ්‍ය භාෂාව තේරුම් ගැනීමට උදව් වේ.",
    "කොළඹ ශ්‍රී ලංකාවේ විශාලතම නගරයයි.",
    "ශික්ෂණය යනු ලෝකය වෙනස් කිරීමට ඔබට භාවිතා කළ හැකි බලගතු අවියකි.",
    "පොත් කියවීම සතිපතා කරන්න. එමගින් ඔබේ වචන සම්පත වැඩි වේ.",
    "අනුරාධපුරය ශ්‍රී ලංකාවේ පැරණිතම නගර අතරින් එකකි.",
    "සයුරේ ජීවිත විවිධත්වය ඉතා වැදගත් වන අතර එය ආරක්ෂා කළ යුතුය.",
    "තාක්ෂණය මිනිසුන් එකිනෙක සම්බන්ධ කර ගැනීමට උදව් වේ.",
]

SAMPLE_MIXED = [
    "මම කොළඹ යනවා I am going to Colombo.",
    "Sri Lanka is a beautiful island country ශ්‍රී ලංකාව සුන්දර රටකි.",
    "Natural language processing helps computers understand human language ස්වාභාවික භාෂා සැකසුම පරිගණකවලට උදව් වේ.",
    "මම පොත කියවමි I read books every day.",
    "Education is important අධ්‍යාපනය ඉතා වැදගත් වේ.",
    "Colombo is the capital city of Sri Lanka කොළඹ ශ්‍රී ලංකාවේ වාණිජ නගරයයි.",
    "We love our country මෙම රට අපි ආදරය කරමු.",
    "Technology changes everything තාක්ෂණය සියල්ල වෙනස් කරයි.",
]


# ---------------------------------------------------------------------------
# Simple HTTP server — serves only the embedded HTML
# ---------------------------------------------------------------------------

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    """Serve the dashboard HTML on any path."""

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(DASHBOARD_HTML.encode("utf-8"))

    def log_message(self, format, *args):
        """Suppress default logging to keep terminal clean."""
        pass


# ---------------------------------------------------------------------------
# Dashboard HTML (embedded CSS + JS + Chart.js from CDN)
# The JavaScript below contains the ENTIRE NLP engine — no server calls needed.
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
    --accent: #38bdf8;
    --accent2: #818cf8;
    --accent3: #34d399;
    --accent4: #fb923c;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --border: #334155;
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
  button.secondary { background: var(--border); color: var(--text); }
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
  .sample-result .sr-stat { font-size: 0.8rem; }
  .sample-result .sr-stat span { color: var(--accent); font-weight: 600; }
  @media (max-width: 768px) {
    .charts-grid { grid-template-columns: 1fr; }
    .stats-grid { grid-template-columns: repeat(2, 1fr); }
    .header { padding: 1rem; }
    .container { padding: 1rem; }
  }
  .footer {
    text-align: center;
    padding: 1rem;
    color: var(--muted);
    font-size: 0.75rem;
    border-top: 1px solid var(--border);
    margin-top: 2rem;
  }
  .footer a { color: var(--accent); text-decoration: none; }
  .footer a:hover { text-decoration: underline; }
</style>
</head>
<body>

<div class="header">
  <h1>📊 Sinhala & English NLP Dashboard</h1>
  <span class="badge">Zero Install</span>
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

<!-- =================================================================== -->
<!--  CLIENT-SIDE NLP ENGINE — NO SERVER CALLS NEEDED                    -->
<!-- =================================================================== -->
<script>
// ---------------------------------------------------------------------------
// Unicode helpers
// ---------------------------------------------------------------------------

const SINHALA_START = 0x0D80;
const SINHALA_END   = 0x0DFF;

function isSinhalaChar(ch) {
  const code = ch.codePointAt(0);
  return code >= SINHALA_START && code <= SINHALA_END;
}

function containsSinhala(text) {
  for (let i = 0; i < text.length; i++) {
    if (isSinhalaChar(text[i])) return true;
  }
  return false;
}

// Detect dominant language: 'si', 'en', or 'unknown'
function detectLanguage(text) {
  let siCount = 0, enCount = 0;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (isSinhalaChar(ch)) siCount++;
    else if (ch >= 'a' && ch <= 'z') enCount++;
    else if (ch >= 'A' && ch <= 'Z') enCount++;
  }
  const total = siCount + enCount;
  if (total === 0) return 'unknown';
  return (siCount / total > 0.5) ? 'si' : 'en';
}

// Detect language segments (contiguous blocks of same language)
function detectLanguageSegments(text) {
  if (!text.trim()) return [];
  const tokens = text.split(/\s+/).filter(Boolean);
  if (tokens.length === 0) return [];
  const segments = [];
  let curLang = detectLanguage(tokens[0]);
  let curTokens = [tokens[0]];
  for (let i = 1; i < tokens.length; i++) {
    const lang = detectLanguage(tokens[i]);
    if (lang !== curLang) {
      segments.push([curTokens.join(' '), curLang]);
      curLang = lang;
      curTokens = [tokens[i]];
    } else {
      curTokens.push(tokens[i]);
    }
  }
  segments.push([curTokens.join(' '), curLang]);
  return segments;
}

// ---------------------------------------------------------------------------
// Tokenization — grapheme-aware splitting
// ---------------------------------------------------------------------------

const COMBINING_CATS = new Set(['Mn', 'Mc', 'Me']);

function graphemeSplit(text) {
  if (!text) return [];
  const clusters = [];
  let current = text[0];
  for (let i = 1; i < text.length; i++) {
    const ch = text[i];
    const cat = ch.length > 1 ? '' : getUnicodeCategory(ch);
    if (COMBINING_CATS.has(cat)) {
      current += ch;
    } else if (ch === '\u200D' || ch === '\u200C' || ch === '\u200B') {
      current += ch;
    } else {
      if (current) clusters.push(current);
      current = ch;
    }
  }
  if (current) clusters.push(current);
  return clusters;
}

function tokenizeGraphemeAware(text) {
  const rawTokens = text.split(/\s+/).filter(Boolean);
  const tokens = [];
  for (const raw of rawTokens) {
    const clusters = graphemeSplit(raw);
    const cleaned = clusters.map(c => c.replace(/[.,;:!?'"()\[\]{}]/g, '')).filter(Boolean);
    const word = cleaned.join('');
    if (word) tokens.push(word);
  }
  return tokens;
}

// Minimal Unicode category lookup (covers Latin letters, digits, common punctuation)
function getUnicodeCategory(ch) {
  const code = ch.codePointAt(0);
  // Latin uppercase
  if ((code >= 0x0041 && code <= 0x005A) || (code >= 0x00C0 && code <= 0x024F)) return 'Lu';
  // Latin lowercase
  if ((code >= 0x0061 && code <= 0x007A)) return 'Ll';
  // Digits
  if (code >= 0x0030 && code <= 0x0039) return 'Nd';
  // Combining marks (Mn, Mc, Me ranges)
  if ((code >= 0x0300 && code <= 0x036F) || (code >= 0x1AB0 && code <= 0x1AFF) ||
      (code >= 0x1DC0 && code <= 0x1DFF) || (code >= 0x20D0 && code <= 0x20FF) ||
      (code >= 0xFE20 && code <= 0xFE2F)) return 'Mn';
  // Punctuation
  if ('.,;:!?\'\"()-'.includes(ch)) return 'Po';
  // Space
  if (ch === ' ' || ch === '\t' || ch === '\n') return 'Zs';
  // Sinhala range
  if (code >= SINHALA_START && code <= SINHALA_END) return 'Lo';
  // Other letters
  if (ch.match(/[^\x00-\x7F]/)) return 'Lo';
  return 'Other';
}

// ---------------------------------------------------------------------------
// Stop words
// ---------------------------------------------------------------------------

const STOP_WORDS_EN = new Set([
  'a','an','the','and','or','but','in','on','at','to','for','of','with','by',
  'from','is','are','was','were','be','been','being','have','has','had','do',
  'does','did','will','would','shall','should','can','could','may','might',
  'must','not','no','yes','it','its','this','that','these','those','i','me',
  'my','we','our','you','your','he','him','his','she','her','they','them',
  'their','what','which','who','whom','how','when','where','why','if','then',
  'than','so','as','about','up','out','into','over','after','before','between',
  'under','again','further','once','here','there','all','each','every','both',
  'few','more','most','other','some','such','only','own','same','too','very',
  'just','because','also',
]);

const STOP_WORDS_SI = new Set([
  'හැම','එක','විට','සහ','නම්','ද','පණ','ග','ත්','වා','යි','හ','ක','ල','න',
  'ර','ස','ත','දේ','අය','ව','එ','ඔ','ම','නේ','ප','බ','ගේ','ට','තුළ','අතින්',
  'මෙන්','යුතු','ලා','කියන','පමණ','වැනි','දක්වා','අ','ඉ','උ','ඊ','ඔ','ආ',
  'ඇ','ඈ','ඌ','ඍ','ඎ','ඏ','හැ','එ','ඒ','මේ','ඕ','කී','යන','වූ','වන','කර',
  'ගන්නා','ගත්','ලද','ලැබ','මෙන්ම','පමණක්','සඳහා','අධික','වැඩි','අඩු',
  'නො','නැත',' ඇත',
]);

function filterStopWords(tokens, lang) {
  if (lang === 'si') {
    return tokens.filter(t => !STOP_WORDS_SI.has(t));
  }
  return tokens.filter(t => !STOP_WORDS_EN.has(t.toLowerCase()));
}

// ---------------------------------------------------------------------------
// Core metrics
// ---------------------------------------------------------------------------

function countWords(text) {
  if (!text || !text.trim()) return 0;
  return tokenizeGraphemeAware(text).length;
}

function countSentences(text) {
  if (!text || !text.trim()) return 0;
  const pattern = /[.!?\u2026\u0DF4]/;
  let matches = 0;
  for (let i = 0; i < text.length; i++) {
    if (pattern.test(text[i])) matches++;
  }
  return Math.max(matches, 1);
}

function wordFrequency(text, includeStopWords = false) {
  if (!text || !text.trim()) return {};
  const tokens = tokenizeGraphemeAware(text);
  const lang = detectLanguage(text);
  const freq = {};
  for (const token of tokens) {
    const w = lang === 'en' ? token.toLowerCase() : token;
    if (!includeStopWords) {
      if (lang === 'si' && STOP_WORDS_SI.has(w)) continue;
      if (lang !== 'si' && STOP_WORDS_EN.has(w.toLowerCase())) continue;
    }
    freq[w] = (freq[w] || 0) + 1;
  }
  return freq;
}

function uniqueWordCount(text, includeStopWords = false) {
  return Object.keys(wordFrequency(text, includeStopWords)).length;
}

// ---------------------------------------------------------------------------
// Advanced metrics
// ---------------------------------------------------------------------------

function lexicalDiversity(text, includeStopWords = false) {
  const tokens = tokenizeGraphemeAware(text);
  const lang = detectLanguage(text);
  let filtered;
  if (includeStopWords) {
    filtered = tokens;
  } else {
    filtered = filterStopWords(tokens, lang);
  }
  if (filtered.length === 0) return 0;
  const freq = {};
  for (const t of filtered) {
    const w = lang === 'en' ? t.toLowerCase() : t;
    freq[w] = (freq[w] || 0) + 1;
  }
  return Object.keys(freq).length / filtered.length;
}

function hapaxLegomenaRatio(text, includeStopWords = false) {
  const freq = wordFrequency(text, includeStopWords);
  const total = Object.values(freq).reduce((a, b) => a + b, 0);
  if (total === 0) return 0;
  const hapax = Object.values(freq).filter(c => c === 1).length;
  return hapax / total;
}

function wordLengthStats(text) {
  const tokens = tokenizeGraphemeAware(text);
  if (!tokens.length) return { average_length: 0, median_length: 0, min_length: 0, max_length: 0, length_distribution: {} };
  const lengths = tokens.map(t => t.length);
  const sorted = [...lengths].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  const median = sorted.length % 2 === 1 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
  const dist = {};
  for (const l of lengths) {
    dist[String(l)] = (dist[String(l)] || 0) + 1;
  }
  return {
    average_length: lengths.reduce((a, b) => a + b, 0) / lengths.length,
    median_length: median,
    min_length: Math.min(...lengths),
    max_length: Math.max(...lengths),
    length_distribution: dist,
  };
}

function bigrams(text) {
  const tokens = tokenizeGraphemeAware(text);
  if (tokens.length < 2) return [];
  const freq = {};
  for (let i = 0; i < tokens.length - 1; i++) {
    const key = tokens[i] + '|||' + tokens[i + 1];
    freq[key] = (freq[key] || 0) + 1;
  }
  return Object.entries(freq)
    .map(([key, count]) => {
      const [first, second] = key.split('|||');
      return [{ first, second }, count];
    })
    .sort((a, b) => b[1] - a[1])
    .slice(0, 10);
}

function trigrams(text) {
  const tokens = tokenizeGraphemeAware(text);
  if (tokens.length < 3) return [];
  const freq = {};
  for (let i = 0; i < tokens.length - 2; i++) {
    const key = tokens[i] + '|||' + tokens[i + 1] + '|||' + tokens[i + 2];
    freq[key] = (freq[key] || 0) + 1;
  }
  return Object.entries(freq)
    .map(([key, count]) => {
      const [first, second, third] = key.split('|||');
      return [{ first, second, third }, count];
    })
    .sort((a, b) => b[1] - a[1])
    .slice(0, 10);
}

function perScriptWordFrequency(text) {
  const tokens = tokenizeGraphemeAware(text);
  const freqSi = {}, freqEn = {};
  for (const token of tokens) {
    let siCount = 0, enCount = 0;
    for (const ch of token) {
      if (isSinhalaChar(ch)) siCount++;
      else if ((ch >= 'a' && ch <= 'z') || (ch >= 'A' && ch <= 'Z')) enCount++;
    }
    if (siCount > enCount) {
      if (!STOP_WORDS_SI.has(token)) freqSi[token] = (freqSi[token] || 0) + 1;
    } else if (enCount > 0) {
      const lower = token.toLowerCase();
      if (!STOP_WORDS_EN.has(lower)) freqEn[lower] = (freqEn[lower] || 0) + 1;
    }
  }
  return { si: freqSi, en: freqEn };
}

// ---------------------------------------------------------------------------
// Main analysis function — equivalent to Python's analyse_as_dict
// ---------------------------------------------------------------------------

function analyseAsDict(text, label) {
  if (!text || !text.trim()) {
    return {
      label: label || 'Text',
      language: 'empty',
      language_code: 'empty',
      text_preview: '',
      word_count: 0, sentence_count: 0, unique_word_count: 0,
      mixed_language_detected: false, language_segments: [],
      si_words: {}, en_words: {}, top_words: [],
      lexical_diversity_ttr: 0, hapax_legomena_ratio: 0,
      word_length_avg: 0, word_length_median: 0,
      word_length_min: 0, word_length_max: 0,
      length_distribution: {},
      bigrams: [], trigrams: [],
    };
  }

  const langCode = detectLanguage(text);
  const langName = { si: 'Sinhala', en: 'English', unknown: 'Unknown' }[langCode] || langCode;
  const segments = detectLanguageSegments(text);
  const scriptFreq = perScriptWordFrequency(text);
  const freq = wordFrequency(text);
  const ttr = lexicalDiversity(text);
  const hlr = hapaxLegomenaRatio(text);
  const wl = wordLengthStats(text);
  const bg = bigrams(text);
  const tri = trigrams(text);

  // Top words sorted by frequency desc, then alphabetically
  const topWords = Object.entries(freq)
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .slice(0, 20);

  return {
    label: label || 'Text',
    language: langName,
    language_code: langCode,
    text_preview: text.substring(0, 200),
    word_count: countWords(text),
    sentence_count: countSentences(text),
    unique_word_count: uniqueWordCount(text),
    mixed_language_detected: segments.length > 1,
    language_segments: segments.map(s => ({ text: s[0].substring(0, 100), language: s[1] })),
    si_words: Object.entries(scriptFreq.si).sort((a, b) => b[1] - a[1]).slice(0, 10).reduce((o, [k, v]) => { o[k] = v; return o; }, {}),
    en_words: Object.entries(scriptFreq.en).sort((a, b) => b[1] - a[1]).slice(0, 10).reduce((o, [k, v]) => { o[k] = v; return o; }, {}),
    top_words: topWords,
    lexical_diversity_ttr: Math.round(ttr * 10000) / 10000,
    hapax_legomena_ratio: Math.round(hlr * 10000) / 10000,
    word_length_avg: Math.round(wl.average_length * 100) / 100,
    word_length_median: wl.median_length,
    word_length_min: wl.min_length,
    word_length_max: wl.max_length,
    length_distribution: Object.entries(wl.length_distribution).sort((a, b) => Number(a[0]) - Number(b[0])).reduce((o, [k, v]) => { o[k] = v; return o; }, {}),
    bigrams: bg,
    trigrams: tri,
  };
}

// ---------------------------------------------------------------------------
// Sample data (mirrors Python SAMPLE_* lists)
// ---------------------------------------------------------------------------

const SAMPLES = {
  english: [
    'Sri Lanka is a beautiful island country in South Asia.',
    'Natural language processing helps computers understand human language.',
    'The quick brown fox jumps over the lazy dog near the river bank.',
    'Machine learning algorithms can analyse text in multiple languages simultaneously.',
    'Education is the most powerful weapon which you can use to change the world.',
    'The weather in Colombo is warm and humid throughout the year with occasional rain.',
    'Reading books regularly improves vocabulary and critical thinking skills significantly.',
    'Technology has transformed how people communicate and share information globally.',
  ],
  sinhala: [
    'ශ්‍රී ලංකාව දක්ෂිණ ආසියාවේ පිහිටි අලංකාර දූපතකි.',
    'ස්වාභාවික භාෂා සැකසුම මගින් පරිගණකවලට මනුෂ්‍ය භාෂාව තේරුම් ගැනීමට උදව් වේ.',
    'කොළඹ ශ්‍රී ලංකාවේ විශාලතම නගරයයි.',
    'ශික්ෂණය යනු ලෝකය වෙනස් කිරීමට ඔබට භාවිතා කළ හැකි බලගතු අවියකි.',
    'පොත් කියවීම සතිපතා කරන්න. එමගින් ඔබේ වචන සම්පත වැඩි වේ.',
    'අනුරාධපුරය ශ්‍රී ලංකාවේ පැරණිතම නගර අතරින් එකකි.',
    'සයුරේ ජීවිත විවිධත්වය ඉතා වැදගත් වන අතර එය ආරක්ෂා කළ යුතුය.',
    'තාක්ෂණය මිනිසුන් එකිනෙක සම්බන්ධ කර ගැනීමට උදව් වේ.',
  ],
  mixed: [
    'මම කොළඹ යනවා I am going to Colombo.',
    'Sri Lanka is a beautiful island country ශ්‍රී ලංකාව සුන්දර රටකි.',
    'Natural language processing helps computers understand human language ස්වාභාවික භාෂා සැකසුම පරිගණකවලට උදව් වේ.',
    'මම පොත කියවමි I read books every day.',
    'Education is important අධ්‍යාපනය ඉතා වැදගත් වේ.',
    'Colombo is the capital city of Sri Lanka කොළඹ ශ්‍රී ලංකාවේ වාණිජ නගරයයි.',
    'We love our country මෙම රට අපි ආදරය කරමු.',
    'Technology changes everything තාක්ෂණය සියල්ල වෙනස් කරයි.',
  ],
};

// ---------------------------------------------------------------------------
// UI Functions
// ---------------------------------------------------------------------------

const CHART_COLORS = ['#38bdf8','#818cf8','#34d399','#fb923c','#f472b6','#a78bfa','#22d3ee','#fbbf24'];
let charts = {};

function destroyChart(id) {
  if (charts[id]) { charts[id].destroy(); delete charts[id]; }
}

function analyseText() {
  const text = document.getElementById('textInput').value.trim();
  if (!text) { alert('Please enter some text'); return; }
  showLoading();
  // Client-side analysis — no fetch needed!
  const data = analyseAsDict(text, 'Custom Input');
  renderResults(data);
}

function loadSamples() {
  showLoading();
  const samples = [];
  const groups = [
    ['English', SAMPLES.english],
    ['Sinhala', SAMPLES.sinhala],
    ['Mixed Language', SAMPLES.mixed],
  ];
  for (const [label, texts] of groups) {
    for (let i = 0; i < texts.length; i++) {
      const result = analyseAsDict(texts[i], label + ' Sample ' + (i + 1));
      samples.push(result);
    }
  }
  renderSamples(samples);
}

function loadSample(type) {
  const texts = SAMPLES[type] || [];
  const labels = { english: '🇬🇧 English', sinhala: '🇱🇰 Sinhala', mixed: '🌐 Mixed' };
  let html = '<div class="mixed-alert visible"><h3>📋 ' + (labels[type] || type) + ' Samples</h3>';
  html += '<div class="segment-list">';
  texts.forEach((t, i) => {
    const escaped = t.replace(/`/g, '\\`');
    html += '<div class="segment-item" style="cursor:pointer" onclick="document.getElementById(\'textInput\').value=\'' + escaped + '\'; analyseText();">' +
      '<strong>' + (labels[type] || type) + ' ' + (i+1) + ':</strong> ' + t.substring(0, 80) + (t.length > 80 ? '...' : '') + '</div>';
  });
  html += '</div></div>';
  document.getElementById('results').innerHTML = html;
}

function showLoading() {
  document.getElementById('results').innerHTML = '<div class="loading"><div class="spinner"></div><div>Analyzing...</div></div>';
}

function renderResults(data) {
  // Destroy old charts
  Object.keys(charts).forEach(k => destroyChart(k));

  let html = '';

  // Mixed language alert
  if (data.mixed_language_detected) {
    html += '<div class="mixed-alert visible"><h3>⚠️ Mixed Language Detected!</h3><div class="segment-list">';
    data.language_segments.forEach(seg => {
      const cls = seg.language === 'si' ? 'si' : 'en';
      html += '<div class="segment-item"><span class="segment-lang ' + cls + '">' + seg.language.toUpperCase() + '</span>' + seg.text + '</div>';
    });
    html += '</div></div>';
  }

  // Stats cards
  html += '<div class="stats-grid">' +
    '<div class="stat-card"><div class="value">' + data.word_count + '</div><div class="label">Words</div></div>' +
    '<div class="stat-card"><div class="value">' + data.sentence_count + '</div><div class="label">Sentences</div></div>' +
    '<div class="stat-card"><div class="value">' + data.unique_word_count + '</div><div class="label">Unique Words</div></div>' +
    '<div class="stat-card"><div class="value">' + data.lexical_diversity_ttr + '</div><div class="label">TTR</div></div>' +
    '<div class="stat-card"><div class="value">' + data.hapax_legomena_ratio + '</div><div class="label">Hapax Ratio</div></div>' +
    '<div class="stat-card"><div class="value">' + data.word_length_avg + '</div><div class="label">Avg Length</div></div>' +
    '</div>';

  // Charts
  html += '<div class="charts-grid">';

  // Top words bar chart
  const topWords = data.top_words.slice(0, 10);
  if (topWords.length) {
    html += '<div class="chart-card"><h3>Top Words</h3>' +
      '<div class="chart-container"><canvas id="chart-topwords"></canvas></div></div>';
  }

  // Length distribution
  if (Object.keys(data.length_distribution).length) {
    html += '<div class="chart-card"><h3>Word Length Distribution</h3>' +
      '<div class="chart-container"><canvas id="chart-lengthdist"></canvas></div></div>';
  }

  // TTR & Hapax doughnut
  html += '<div class="chart-card"><h3>Vocabulary Metrics</h3>' +
    '<div class="chart-container"><canvas id="chart-metrics"></canvas></div></div>';

  // Bigrams
  if (data.bigrams && data.bigrams.length) {
    html += '<div class="chart-card"><h3>Top Bigrams</h3>' +
      '<div class="chart-container"><canvas id="chart-bigrams"></canvas></div></div>';
  }

  html += '</div>';

  // Per-script word tables
  const siWords = Object.entries(data.si_words || {}).slice(0, 10);
  const enWords = Object.entries(data.en_words || {}).slice(0, 10);
  if (siWords.length || enWords.length) {
    html += '<div class="word-tables">';
    if (siWords.length) {
      html += '<div class="word-table-card"><h3>🟢 Sinhala Words</h3><table><thead><tr><th>Word</th><th>Count</th></tr></thead><tbody>';
      siWords.forEach(([w, c]) => html += '<tr><td>' + w + '</td><td>' + c + '</td></tr>');
      html += '</tbody></table></div>';
    }
    if (enWords.length) {
      html += '<div class="word-table-card"><h3>🔵 English Words</h3><table><thead><tr><th>Word</th><th>Count</th></tr></thead><tbody>';
      enWords.forEach(([w, c]) => html += '<tr><td>' + w + '</td><td>' + c + '</td></tr>');
      html += '</tbody></table></div>';
    }
    html += '</div>';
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
  let html = '<div class="mixed-alert visible"><h3>📋 All Sample Analyses</h3>';
  samples.forEach(s => {
    html += '<div class="sample-result">' +
      '<div class="sr-label">' + s.label + '</div>' +
      '<div class="sr-text">' + s.text_preview + '</div>' +
      '<div class="sr-stats">' +
      '<div class="sr-stat">Words: <span>' + s.word_count + '</span></div>' +
      '<div class="sr-stat">Unique: <span>' + s.unique_word_count + '</span></div>' +
      '<div class="sr-stat">TTR: <span>' + s.lexical_diversity_ttr + '</span></div>' +
      '<div class="sr-stat">Lang: <span>' + s.language + '</span></div>' +
      '</div></div>';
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
  const keys = Object.keys(dist).map(Number).sort((a,b) => a - b);
  const vals = keys.map(k => dist[k]);
  charts['lengthdist'] = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: keys.map(k => k + ' chars'),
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
        tooltip: { callbacks: { label: ctx => ctx.label + ': ' + ctx.parsed.toFixed(1) + '%' } }
      },
      cutout: '65%',
    }
  });
}

function renderBigramsChart(bigrams) {
  if (!bigrams || !bigrams.length) return;
  const ctx = document.getElementById('chart-bigrams');
  if (!ctx) return;
  const labels = bigrams.map(b => b[0].first + ' → ' + b[0].second);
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

// Ctrl+Enter to analyse
document.getElementById('textInput').addEventListener('keydown', e => {
  if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) analyseText();
});
</script>

<div class="footer">
  Linguistic Detective by Chathuri Alwis · Built with <a href="https://cloudgpu.io/agent/hola-ai-agent" target="_blank" rel="noopener">Hola AI Agent</a> · CloudGPU.io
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
                print(f"  Local IP: {local_ip}:{port}")
            except Exception:
                pass
        print(f"{'='*50}")
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down...")


if __name__ == "__main__":
    main()
