# 💬 WhatsApp Chat Intelligence Analyzer

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Built_with-Streamlit-red?style=flat-square&logo=streamlit)
![NLP](https://img.shields.io/badge/NLP-NLTK_VADER-green?style=flat-square)
![WordCloud](https://img.shields.io/badge/Visual-WordCloud-orange?style=flat-square)
![Status](https://img.shields.io/badge/Stage-Live-brightgreen?style=flat-square)

---

🌐 **Live Demo:** [whatsapp-chat-analyzer-pfh1.onrender.com](https://whatsapp-chat-analyzer-pfh1.onrender.com/)                                            
👤 **Author:** [Ashutosh — GitHub](https://github.com/Ashutosh-AIBOT) · [LinkedIn](https://www.linkedin.com/in/ashutosh1975271/)                                            
💼 **Portfolio:** [ashutosh-portfolio-kappa.vercel.app](https://ashutosh-portfolio-kappa.vercel.app/)                                                                

---

## 📋 Table of Contents

- [What This Does](#-what-this-does)
- [Live Demo](#-live-demo)
- [Features](#-features)
- [Architecture](#-architecture)
- [What I Built](#-what-i-built)
- [How To Export Your Chat](#-how-to-export-your-chat)
- [Quick Start](#-quick-start)
- [Tech Stack](#-tech-stack)
- [Project Status](#-project-status)
- [Links](#-links)
- [Author](#-author)

---

## 🧠 What This Does

Upload any WhatsApp exported `.txt` file and instantly
get a full analytics dashboard — who talks most, when,
what words they use, their sentiment, emoji habits,
and response time patterns.

1. **Problem** — WhatsApp gives you zero analytics on
   your own conversations. No stats, no patterns, no insights.
2. **Solution** — Raw `.txt` export → full NLP pipeline →
   interactive Streamlit dashboard with per-user filtering
3. **For** — Anyone who wants to explore their chat data,
   plus a strong portfolio project showing end-to-end
   NLP + data pipeline skills

---

## 🌐 Live Demo

👉 **[whatsapp-chat-analyzer-pfh1.onrender.com](https://whatsapp-chat-analyzer-pfh1.onrender.com/)**

> Upload your own WhatsApp export and explore instantly.
> No data is stored. Everything runs in your session only.

---

## ✨ Features

| Feature | What It Shows |
|---------|--------------|
| 📊 Message Statistics | Total messages, words, media, links per person |
| 🗓️ Monthly Timeline | Message volume trend month by month |
| 🔥 Activity Heatmap | Which day + hour each person is most active |
| ☁️ Word Cloud | Most used words per participant (stop words removed) |
| 😂 Emoji Analysis | Top 10 emojis per person + emoji frequency chart |
| 💬 Sentiment Trend | Positive / Negative / Neutral over time via VADER |
| ⏱️ Response Time | Average reply time distribution per participant |
| 📅 Most Active Dates | Top 10 dates with highest message count |
| 👥 Per-User Filter | Switch between All Users and individual participants |

---

## 🏗️ Architecture
```
WhatsApp Exported .txt File
        ↓
Message Parser
  → Regex extraction: date, time, sender, message
  → Handle multi-line messages
  → Remove system messages (added to group, etc.)
  → Handle <Media omitted> tags
        ↓
Data Cleaning
  → Build structured Pandas DataFrame
  → Parse datetime column
  → Strip whitespace and encoding issues
        ↓
Feature Engineering
  → word_count per message
  → is_media flag
  → url_count per message
  → response_time between messages
  → hour, day_of_week, month, year columns
        ↓
NLP Pipeline
  → Stop word removal (NLTK)
  → Word frequency count (CountVectorizer)
  → WordCloud generation per user
  → Emoji extraction and frequency
  → VADER sentiment scoring per message
        ↓
Streamlit Dashboard
  → Sidebar: Upload file + Select User filter
  → Tab 1: Overview stats (KPI cards)
  → Tab 2: Activity patterns (heatmaps)
  → Tab 3: Word analysis (wordcloud + bar chart)
  → Tab 4: Emoji + sentiment analysis
  → Tab 5: Response time distribution
        ↓
Deployed on Render
  → Live public URL
  → No data stored — session only
```

---

## 🔨 What I Built

### 1. Message Parser
- Handles all WhatsApp `.txt` export formats
- Regex pattern extracts: date, time, sender, message body
- Handles multi-line messages correctly
- Strips system messages (group notifications, etc.)
- Identifies and flags `<Media omitted>` entries
- Extracts URLs from messages

### 2. Data Cleaning Pipeline
- Converts extracted data into structured Pandas DataFrame
- Parses datetime column for time-series analysis
- Handles encoding issues for special characters and emojis
- Engineers 8+ derived features for analysis

### 3. Statistical Analysis
- Total messages, words, media, links per person
- Average message length per participant
- Most active dates (top 10 by message count)
- Monthly message volume timeline
- First message and last message timestamps

### 4. Activity Pattern Analysis
- Hour-of-day heatmap — when each person sends most
- Day-of-week heatmap — which days are most active
- Combined day × hour matrix showing peak activity windows

### 5. NLP Analysis
- NLTK stop word removal (English + Hinglish common words)
- Word frequency count per participant
- WordCloud generated per user with custom color maps
- Top 20 most used words bar chart

### 6. Emoji Analysis
- Emoji extraction using `emoji` library
- Top 10 emojis per participant
- Emoji frequency distribution chart
- Total emoji count comparison across users

### 7. Sentiment Analysis (VADER)
- Per-message sentiment scoring: Positive / Negative / Neutral
- Compound sentiment score over time
- Monthly sentiment trend line chart
- Sentiment comparison across participants

### 8. Response Time Analysis
- Calculates time between consecutive messages
- Average response time per participant
- Response time distribution histogram
- Identifies fastest and slowest responders

### 9. Streamlit App
- File uploader for `.txt` export
- Sidebar participant selector (All / Individual)
- Clean card-based KPI display
- All charts rendered with Plotly for interactivity
- Deployed live on Render

---

## 📱 How To Export Your Chat

**On iPhone:**
```
Open Chat → Tap contact name → Scroll down
→ Export Chat → Without Media → Save/Share .txt file
```

**On Android:**
```
Open Chat → Three dots menu → More
→ Export Chat → Without Media → Save/Share .txt file
```

Then upload the `.txt` file directly to the app.

---

## ⚡ Quick Start

**Prerequisites:** Python 3.11+, Git
```bash
# 1. Clone the repo
git clone https://github.com/Ashutosh-AIBOT/whatsapp-chat-intelligence.git
cd whatsapp-chat-intelligence

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app locally
streamlit run app.py

# 5. Open browser
# http://localhost:8501
# Upload your WhatsApp .txt export and explore
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| Pandas + NumPy | Data cleaning and feature engineering |
| NLTK | Stop word removal, tokenization |
| VADER (nltk.sentiment) | Sentiment scoring per message |
| WordCloud | Word cloud generation |
| emoji | Emoji extraction and frequency |
| Matplotlib + Seaborn | Static charts |
| Plotly | Interactive charts in Streamlit |
| Streamlit | Full interactive web app |
| Render | Live deployment and hosting |
| Git | Version control |

---

## 📁 Repository Structure
```
whatsapp-chat-intelligence/
│
├── app.py                          # Main Streamlit app
│
├── utils/
│   ├── parser.py                   # WhatsApp .txt message parser
│   ├── cleaner.py                  # Data cleaning pipeline
│   ├── features.py                 # Feature engineering
│   ├── nlp.py                      # NLP — wordcloud, stopwords, freq
│   ├── sentiment.py                # VADER sentiment analysis
│   ├── emoji_analysis.py           # Emoji extraction + frequency
│   └── response_time.py            # Response time calculation
│
├── assets/
│   └── stopwords_hinglish.txt      # Custom stop words list
│
├── requirements.txt
└── README.md
```

---

## 📊 Project Status

| Deliverable | Status |
|-------------|--------|
| Message Parser | ✅ Complete |
| Data Cleaning Pipeline | ✅ Complete |
| Statistical Analysis | ✅ Complete |
| Activity Heatmaps | ✅ Complete |
| Word Cloud + NLP | ✅ Complete |
| Emoji Analysis | ✅ Complete |
| Sentiment Analysis (VADER) | ✅ Complete |
| Response Time Analysis | ✅ Complete |
| Streamlit App | ✅ Complete |
| Live Deployment (Render) | ✅ Live |

---

## 🌐 Links

| Resource | URL |
|----------|-----|
| 🚀 Live Demo | [whatsapp-chat-analyzer-pfh1.onrender.com](https://whatsapp-chat-analyzer-pfh1.onrender.com/) |
| 💼 Portfolio | [ashutosh-portfolio-kappa.vercel.app](https://ashutosh-portfolio-kappa.vercel.app/) |
| 🐙 GitHub | [github.com/Ashutosh-AIBOT](https://github.com/Ashutosh-AIBOT) |
| 🔗 LinkedIn | [linkedin.com/in/ashutosh1975271](https://www.linkedin.com/in/ashutosh1975271/) |

---

## 👤 Author

**Ashutosh**
B.Tech Electronics Engineering · CGPA 7.5 · Batch 2026
[GitHub](https://github.com/Ashutosh-AIBOT) · [LinkedIn](https://www.linkedin.com/in/ashutosh1975271/) · [Portfolio](https://ashutosh-portfolio-kappa.vercel.app/)

---

> *"Your chat has 10,000 messages.*
> *This turns every single one into a data point."*
>
> — Ashutosh, building this from zero.
```
