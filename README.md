# 🚀 MTechMinds AI Film Lab 🎬🤖  
## Coffee-with-Cinema – AI Powered Screenplay Generator  

An AI-powered film pre-production assistant developed for **MTechMinds Hackathon 2026**.

Coffee-with-Cinema transforms simple story ideas into:

- 🎬 Professionally formatted screenplays  
- 👤 Detailed character profiles (motivations & arcs)  
- 🔊 Scene-based sound design recommendations  
- 📄 Downloadable PDF documents  

---

## 🧠 Problem Statement

Independent filmmakers and small production teams often struggle with:

- Structuring ideas into proper screenplay format  
- Developing deep character arcs  
- Planning sound design early in production  
- Reducing pre-production time and cost  

---

## 💡 Our Solution

The filmmaker enters their story concept into **Coffee-with-Cinema**.

Within seconds, the AI generates:

- A 3-scene industry-style screenplay  
- Character breakdowns with motivations and arcs  
- Sound design recommendations per scene  

The output can be downloaded as a PDF and shared with the crew for immediate pre-visualization.

---

## ⚙️ Tech Stack

- **Backend:** Python + Flask  
- **AI Model:** Mistral 7B via OpenRouter API  
- **PDF Generation:** ReportLab  
- **Frontend:** HTML + CSS  
- **API Communication:** Requests Library  

---

## 🏗️ Project Structure

```
scriptoria/
│
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

---

## 🔐 API Setup

1. Create an account on OpenRouter  
2. Generate a new API key  
3. Replace inside `app.py`:

```python
API_KEY = "YOUR_OPENROUTER_API_KEY"
```

⚠️ Do NOT commit your real API key to GitHub.

---

## 📦 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/coffee-with-cinema.git
cd coffee-with-cinema
```

### 2️⃣ Install Dependencies

```bash
pip install flask requests reportlab
```

OR

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application

```bash
python app.py
```

### 4️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

## 🎯 Features

✅ AI screenplay generation  
✅ Character profile development  
✅ Sound design suggestions  
✅ Clean text formatting (no markdown symbols)  
✅ PDF export  
✅ Hackathon branded UI  

---

## 🔥 Unique Value Proposition

Unlike basic script generators, our system:

- Bridges creative writing and production planning  
- Produces structured outputs ready for filmmaking  
- Supports pre-visualization instantly  
- Reduces development time and cost  

---

## 🚀 Future Enhancements

- 🎥 Storyboard auto-generation  
- 📊 Scene breakdown analytics  
- 🌍 Multilingual screenplay generation  
- 🧩 Bias detection in narratives  
- ☁️ Cloud deployment  
- 👥 Multi-user collaboration  

---

## 👩‍💻 Team

**Team Name:** MTechMinds  
**Project:** MTechMinds AI Film Lab  
**Hackathon:** 2026 Innovation Challenge  

---

## 🏆 Hackathon Vision

> Transforming Stories into Production Intelligence

---

## ⭐ Acknowledgements

- OpenRouter AI  
- Mistral AI  
- Flask Community  
- ReportLab  

---
