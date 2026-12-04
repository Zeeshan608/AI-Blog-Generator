<div align="center">

# ✍️ AI Blog Generator

### Turn a single title into a complete, polished blog post in seconds.

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Open_App-ff4b4b?style=for-the-badge)](https://aibloggenerator804.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)

### 🔗 [**Try the Live App → aibloggenerator804.streamlit.app**](https://aibloggenerator804.streamlit.app/)

</div>

---

## 📖 Overview

**AI Blog Generator** is a web app that creates a complete, publication-ready blog post from just a title. Instead of generating text in one shot, it uses a **three-stage LangChain pipeline** (Outline → Draft → Polish), where each stage improves on the last. The result is better structured and more refined than a single prompt would produce.

---

## ✨ Features

- 🧭 **Three-chain pipeline**: Outline, Draft, and Polish chains working in sequence
- 🎯 **Tone control**: Professional, Casual, Friendly, Persuasive, Humorous, or Educational
- ⚡ **Fast generation** powered by Groq
- 📋 **One-click copy**: copy the final blog to your clipboard instantly
- ⬇️ **Markdown download**: save the blog as a `.md` file
- 🗂️ **Stage tabs**: view the Final Blog, Outline, and Draft separately
- 📊 **Live stats**: word count and estimated reading time
- 🎨 **Modern UI**: clean gradient design with live progress indicators

---

## 🔄 How It Works

```
   Blog Title
       │
       ▼
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ 🧭 OUTLINE   │ ──► │ ✍️ DRAFT     │ ──► │ ✨ POLISH    │ ──► Final Blog
│    Chain     │     │    Chain     │     │    Chain     │
└──────────────┘     └──────────────┘     └──────────────┘
 Plans structure      Writes full post     Refines flow,
 and key points       from the outline     grammar and tone
```

| Stage | Purpose |
|-------|---------|
| **Outline** | Builds a structured plan with a hook, main sections, and a call to action |
| **Draft** | Expands the outline into a full 800-1000 word markdown post |
| **Polish** | Improves clarity, flow, grammar, and word choice for the final version |

---

## 🛠️ Tech Stack

| Technology | Role |
|------------|------|
| [Python](https://www.python.org/) | Core language |
| [Streamlit](https://streamlit.io/) | Web interface and deployment |
| [LangChain](https://www.langchain.com/) | Prompt chains and pipeline |
| [Groq API](https://groq.com/) | Fast LLM inference |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## 📁 Project Structure

```
AI-Blog-Generator/
├── app.py              # Streamlit interface
├── chains.py           # Outline, Draft and Polish chains
├── requirements.txt    # Dependencies
├── .gitignore          # Ignored files (.env, .venv)
└── README.md           # Documentation
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-blog-generator.git
cd ai-blog-generator
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your Groq API key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_api_key_here
```

Get a free key from the [Groq Console](https://console.groq.com/keys).

### 5. Run the app

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## ☁️ Deployment (Streamlit Cloud)

1. Push the project to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and create a new app from your repository.
3. Open **Settings → Secrets** and add:

```toml
GROQ_API_KEY = "your_api_key_here"
```

4. Save. The app will deploy automatically.

---

## 🖼️ Usage

1. Enter a blog title, for example *"10 Habits of Highly Productive Developers"*.
2. Choose a writing tone from the sidebar.
3. Click **🚀 Generate Blog**.
4. Watch the three chains run, then copy or download your blog.

---

## 🔒 Security

- API keys are stored in `.env` locally or in Streamlit Secrets when deployed.
- `.env` is listed in `.gitignore` and is never committed to the repository.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to open an issue or submit a pull request.

---

## 👨‍💻 Author

**Zeeshan Ahmad**

If you found this project useful, please consider giving it a ⭐ on GitHub.

---

<div align="center">

**Made with ❤️ by Zeeshan Ahmad**

[🚀 Live Demo](https://aibloggenerator804.streamlit.app/)

</div>
