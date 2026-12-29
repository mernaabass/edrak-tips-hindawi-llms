# 🚀 [Tips Hindawi](https://www.tipshindawi.com/) Challenge (June–July) 2026

> 🏆 This repository is my official submission for the [**Tips Hindawi**](https://www.tipshindawi.com/) **Challenge (June–July) 2026**.

## 👤 Participant

| Field            | Value                                |
| ---------------- | ------------------------------------ |
| Full Name        | Merna Khaled Mohammed Abass          |
| Project Name     | YouTube-to-Study-Kit Generator       |
| GitHub Username  | [@mernaabass](https://github.com/mernaabass) |
| Challenge Batch  | June–July 2026                       |
| Training Program | Large Language Models (LLMs) Program |
| Organization     | [**Edrak for Ai**](https://edrak4ai.com/en) |

---

# 📖 Project Overview

**YouTube-to-Study-Kit Generator** turns any educational YouTube video (Arabic or English) — or pasted lecture notes — into a complete, structured study kit in seconds.

All heavy AI processing runs on a **Kaggle GPU** via **FastAPI + ngrok**, while the user interacts through a lightweight **Streamlit** web interface that requires no local ML libraries or GPU.

### How It Works
```text
YouTube URL / Lecture Text
        │
        ▼  (HTTP API over ngrok)
Kaggle GPU Backend (FastAPI)
  ├── 1. Transcript Extraction (youtube-transcript-api)
  ├── 2. Chunking & FAISS Vector Indexing (multilingual embeddings)
  ├── 3. 2-Step Chained Generation (Mistral-Nemo-Instruct-2407)
  │       ├── Step 1: Title, Summary, Key Concepts & Action Steps
  │       └── Step 2: Flashcards & Interactive MCQ Quiz
  └── 4. RAG Q&A Endpoint (/ask) grounded in retrieved chunks
        │
        ▼
Lightweight Streamlit UI (Tabs, Grading, Chat, Export MD/JSON)
```

---

# ✨ Features

* **YouTube Transcript & Fallback Input:** Extracts Arabic/English transcripts automatically from any YouTube URL, with a fallback tab to paste text or upload `.txt` lecture notes.
* **Structured Study Kit (2-Step Chaining + JSON Parsing):** Generates a clear **Summary**, **Key Concepts**, **Action Steps**, **Flashcards**, and an **MCQ Quiz**.
* **Interactive Quiz & Scoring:** Answer MCQs directly in the app, check your final score, and read explanations for every question.
* **Ask the Video (RAG Chat):** Ask follow-up questions grounded strictly in the video's transcript using **FAISS**, with expandable source chunks and similarity scores.
* **Bilingual Output:** Supports both **Arabic** and **English** study kits using multilingual embeddings (`paraphrase-multilingual-MiniLM-L12-v2`).
* **Export Options:** Download the complete Study Kit as **Markdown (`.md`)** or **JSON (`.json`)**.
* **Zero Local ML Setup:** Heavy models run completely on Kaggle GPU; locally you only need `streamlit` and `requests`.

---

# 🛠️ Technologies Used

| Layer | Technologies |
| ----- | ------------ |
| **LLM** | `mistralai/Mistral-Nemo-Instruct-2407` (`transformers`, optional 4-bit `bitsandbytes`) |
| **Embeddings & RAG** | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, `FAISS`, `langchain-text-splitters` |
| **Transcript Extraction** | `youtube-transcript-api` |
| **Backend & Deployment** | `FastAPI`, `uvicorn`, `pyngrok` (hosted on Kaggle GPU) |
| **Frontend UI** | `Streamlit`, `requests` |

---

# ⚙️ Installation

## 1) Run the Backend on Kaggle GPU
1. Upload [`kaggle_backend.ipynb`](./kaggle_backend.ipynb) to **Kaggle** and create a new notebook.
2. Open **Settings** on the right panel:
   * Turn **Internet ON**.
   * Set **Accelerator** to **GPU T4 x2** (recommended). *(If using a single 16GB T4/P100, set `USE_4BIT = True` in Cell 2.)*
3. Get a free authtoken from [ngrok](https://dashboard.ngrok.com/) and paste it into `NGROK_TOKEN` in **Cell 2**.
4. Run all cells (`Run All`).
5. Copy the **Public URL** printed in **Cell 7** (e.g. `https://xxxx-xx-xx.ngrok-free.app`).

## 2) Run the Lightweight Streamlit Frontend Locally
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

pip install -r requirements.txt
streamlit run app.py
```

---

# 🚀 Usage

1. Launch the app with `streamlit run app.py`.
2. In the **Sidebar**, paste your **Kaggle ngrok URL** and **API Key** (default: `secret123`).
3. Click **Test Connection** to verify the backend is live.
4. Choose your **Output Language** (`Arabic` or `English`), number of **Flashcards**, and number of **Quiz Questions**.
5. Paste a YouTube URL (or switch to the **Paste Text / Upload TXT** tab) and click **Generate Study Kit**.
6. Explore the 4 tabs:
   * **Summary & Concepts**
   * **Flashcards**
   * **Interactive Quiz**
   * **Ask the Video (RAG)**
7. Optionally export your study kit as **Markdown** or **JSON**.

---

# 📁 Project Structure

```text
youtube-study-kit/
├── kaggle_backend.ipynb     # Full AI backend (Transcript, RAG, LLM, FastAPI + ngrok)
├── app.py                   # Lightweight Streamlit frontend (Midnight Library theme)
├── favicon.png              # Custom centered graduation-cap favicon
├── .streamlit/
│   └── config.toml          # Streamlit dark theme configuration
├── assets/
│   ├── demo.gif             # Animated walkthrough of the full app flow
│   └── 01–06_*.png          # Individual high-resolution screenshots
├── requirements.txt         # Local UI dependencies (streamlit, requests, python-dotenv)
├── requirements-kaggle.txt  # Reference list of Kaggle backend dependencies
├── .env.example             # Optional environment variables template
├── .gitignore
└── README.md
```

---

# 📸 Demo

![YouTube-to-Study-Kit Generator Demo](./assets/demo.gif)

<details>
<summary><b>🖼️ View Full-Resolution Screenshots</b></summary>

<br>

| Step | Screen |
| ---- | ------ |
| **1. Home Dashboard & Live Kaggle Connection** | ![Home Connected](./assets/01_home_connected.png) |
| **2. Video Loaded & Processing on GPU** | ![Processing Video](./assets/02_processing_video.png) |
| **3. Summary, Key Concepts & Action Steps** | ![Summary & Concepts](./assets/03_summary_concepts.png) |
| **4. Active-Recall Flashcards** | ![Flashcards](./assets/04_flashcards.png) |
| **5. Interactive Quiz (5/5 — 100% Graded!)** | ![Quiz Graded](./assets/05_quiz_graded.png) |
| **6. Ask the Video (RAG Chat + FAISS Sources)** | ![RAG Chat](./assets/06_rag_chat.png) |

</details>

---

# 📈 Results

* Successfully integrates **YouTube transcript extraction**, **multilingual RAG (FAISS)**, **2-step prompt chaining**, **structured JSON parsing**, and **GPU-backed API serving** in one cohesive app.
* Keeps local setup ultra-lightweight while leveraging Kaggle GPU for `Mistral-Nemo-Instruct-2407`.
* Produces structured, exportable Arabic/English study kits with grounded Q&A citations.

---

# 🔮 Future Improvements

* Add support for **PDF / PowerPoint** lecture uploads directly inside the UI.
* Save and reload generated study kits from a lightweight history database (SQLite).
* Add **YouTube timestamps** next to each retrieved RAG chunk so users can jump straight to that moment in the video.
* Export flashcards directly to **Anki** (`.csv` / `.apkg`).

---

# 📚 About the Challenge

This project was developed as part of the [**Tips Hindawi**](https://www.tipshindawi.com/) **Challenge (June–July) 2026**.

[Tips Hindawi](https://www.tipshindawi.com/) is the internships department of [**Edrak for Ai**](https://edrak4ai.com/en), and the challenge encourages participants to build real-world projects, apply practical skills, and showcase their work through GitHub.

For more information about the challenge, training programs, and upcoming batches, visit the official [Tips Hindawi](https://www.tipshindawi.com/) website.

---

# 📄 License

This project is shared for educational and portfolio purposes.
