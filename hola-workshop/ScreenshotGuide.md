# Screenshot Guide — Linguistic Detective

This document tells you exactly which screenshots to capture for the project's public gallery.
Each item includes the steps to produce the image and the recommended filename.

> **Important:** All screenshots should be taken at 1920×1080 (or higher) resolution with a dark
> theme browser. Save as PNG files into the `screenshots/` directory. Do not commit fake or
> placeholder images.

---

## 1. Dashboard Home Page

**Filename:** `dashboard-home.png`

**How to capture:**
1. Start the dashboard: `python3 dashboard.py`
2. Open `http://localhost:8080` in your browser
3. Make sure the page shows the clean landing state — the textarea is empty, no results displayed
4. Capture the full viewport including the header ("📊 Sinhala & English NLP Dashboard")

**What it shows:** The professional dark-themed landing page with sample buttons.

---

## 2. English Analysis Results

**Filename:** `english-analysis.png`

**How to capture:**
1. Click the "🇬🇧 English" sample button (loads "Sri Lanka is a beautiful island country in South Asia.")
2. Click "Analyse"
3. Scroll down so all result sections are visible: stat cards, word frequency bar chart, bigrams chart, and language segments
4. Capture the entire results area

**What it shows:** Complete analysis of an English sentence — word count, sentence count, frequency distribution, and bigram visualisation.

---

## 3. Sinhala Analysis Results

**Filename:** `sinhala-analysis.png`

**How to capture:**
1. Click the "🇱🇰 Sinhala" sample button (loads "ශ්‍රී ලංකාව දක්ෂිණ ආසියාවේ පිහිටි අලංකාර දූපතකි.")
2. Click "Analyse"
3. Ensure all charts and tables are visible in the viewport
4. Capture the full results

**What it shows:** Unicode-aware analysis of Sinhala text — correct grapheme tokenisation, character stats, and frequency counts.

---

## 4. Mixed-Language Analysis

**Filename:** `mixed-language.png`

**How to capture:**
1. Click the "🌐 Mixed" sample button (loads "මම කොළඹ යනවා I am going to Colombo.")
2. Click "Analyse"
3. Show the mixed-language alert banner (orange warning) and the colour-coded language segments
4. Capture the segment list showing both Sinhala and English labels

**What it shows:** Code-switching detection — the tool identifies and separates Sinhala and English segments within the same text.

---

## 5. Bigrams Chart

**Filename:** `bigrams-chart.png`

**How to capture:**
1. Use any sample that has enough words for meaningful bigrams (e.g., "Machine learning algorithms can analyse text in multiple languages simultaneously.")
2. Click "Analyse"
3. Scroll to the bigrams chart near the bottom of the results
4. Capture just the bigrams section (horizontal bar chart showing top word pairs)

**What it shows:** Collocation analysis — common two-word phrases detected in the text.

---

## 6. Analysis Results Overview

**Filename:** `analysis-results.png`

**How to capture:**
1. Paste this custom text into the textarea:
   ```
   Natural language processing helps computers understand human language. මෙය සිංහල පාඨ විශ්ලේෂණයකි. It is very useful!
   ```
2. Click "Analyse"
3. Capture the complete results page showing all stat cards, charts, and tables

**What it shows:** A comprehensive view of every analysis component working together on mixed input.

---

## Checklist Before Committing

- [ ] All 6 PNG files exist in `screenshots/`
- [ ] Each file is named exactly as specified above
- [ ] Images are readable at thumbnail size (≥ 1280px wide)
- [ ] No personal data, passwords, or sensitive information appears in any screenshot
- [ ] Screenshots are added to `.gitignore` if they exceed ~500 KB each (consider using WebP instead)
