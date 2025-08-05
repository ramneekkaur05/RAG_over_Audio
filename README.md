# 🎙️ Audio RAG App 
(setup intsructions included at last)

This is a **Streamlit-based RAG (Retrieval-Augmented Generation)** application that allows users to:

- ✅ Upload an audio file (`.mp3`, `.wav`, or `.m4a`)
- ✅ Transcribe it using **AssemblyAI**
- ✅ Ask natural language questions about the content
- ✅ Get intelligent responses via **Langchain + Google Gemini 1.5 Flash**


## 📸 App Preview

- 📌 Transcript appears in the **sidebar** and remains visible
- 🧠 Query response shows up below the input field
- ⚙️ Powered by **AssemblyAI**, **Langchain**, and **Google Generative AI**


## 🚀 Features

- 🎤 Audio transcription using **AssemblyAI**
- 📋 Persistent transcription displayed in the **sidebar**
- 🧠 Intelligent Q&A over transcribed audio content using **Langchain RAG**
- ⚡ Fast, accurate responses from **Gemini 1.5 Flash**
- 🖥️ Fully interactive **Streamlit UI**


## 🧰 Tech Stack

| Component       | Technology                     |
|----------------|----------------------------------|
| Frontend       | Streamlit                       |
| Transcription  | AssemblyAI                      |
| RAG Engine     | Langchain                       |
| LLM            | Google Gemini 1.5 Flash         |
| Vector Store   | FAISS                           |
| Env Vars       | python-dotenv                   |

---

## ⚙️ Setup Instructions

Follow these steps to run the app locally on your machine:

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/audio-rag-app.git
cd audio-rag-app
```
### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```
### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
### requirements.txt includes:
- assemblyai
- streamlit
- langchain_google_genai
- langchain
- faiss-cpu
- python-dotenv
  
### 4. Set Environment Variables
```bash
GOOGLE_API_KEY=your_google_api_key_here
```
#### You will input your AssemblyAI API Key directly in the app sidebar when running.
### 5. Run the Streamlit App
```bash
streamlit run app.py
```
---
## Contribution
Contributions are welcome! Please fork the repository and submit a pull request with your improvements.

