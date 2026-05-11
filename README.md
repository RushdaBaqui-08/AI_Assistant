# ✨ AI Infinity Assistant

A lightning-fast AI-powered assistant built with **Streamlit**, **LangChain**, and **Groq**. It offers two core features: a general Q&A chatbot and an email summarizer — all running on the blazing-fast Llama 3.1 model via Groq's inference API.

---

## 🚀 Features

- **💬 Ask Anything** — Ask any question and get concise, intelligent answers powered by `llama-3.1-8b-instant`.
- **✉️ Email Summarizer** — Paste any email and get a clean 2–3 sentence summary instantly.
- **⚡ Groq-Powered** — Ultra-low latency inference via the Groq API.
- **🔗 LangChain Integration** — Uses `ChatPromptTemplate` and `StrOutputParser` for clean, modular chain design.
- **🎛️ Dual Temperature Modes** — Higher temperature for creative Q&A, lower for precise summarization.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| UI | [Streamlit](https://streamlit.io/) |
| LLM Framework | [LangChain](https://www.langchain.com/) |
| LLM Provider | [Groq](https://groq.com/) |
| Model | `llama-3.1-8b-instant` |
| Config | `python-dotenv` |

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-infinity-assistant.git
cd ai-infinity-assistant
```

### 2. Install dependencies

```bash
pip install streamlit langchain langchain-groq python-dotenv
```

Or using a `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> Get your free API key at [https://console.groq.com](https://console.groq.com)

---

## ▶️ Running the App

```bash
streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 📁 Project Structure

```
ai-infinity-assistant/
├── main.py          # Main Streamlit application
├── .env             # Environment variables (not committed)
├── .gitignore       # Ignore .env and other sensitive files
└── README.md        # Project documentation
```

---

## ⚙️ Configuration

| Parameter | Value | Description |
|---|---|---|
| `temperature` (Q&A) | `0.7` | More creative, varied responses |
| `temperature` (Summarize) | `0.3` | More focused, deterministic output |
| `max_tokens` | `512` | Maximum response length |
| `model` | `llama-3.1-8b-instant` | Fast Llama 3.1 8B model via Groq |

---

## 🔒 Environment & Security

- Never commit your `.env` file. Add it to `.gitignore`:

```
.env
```

- The app will display an error and stop if `GROQ_API_KEY` is missing.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🙌 Acknowledgements

- [Groq](https://groq.com/) for ultra-fast LLM inference
- [LangChain](https://www.langchain.com/) for the LLM orchestration framework
- [Streamlit](https://streamlit.io/) for the rapid UI framework
