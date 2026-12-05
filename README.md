# Sahayak: Voice-Enabled Multilingual Scheme Advisor for Rural Artisans

**Team Code Red** | Technology & Sustainability Mini Project | School of CSET, Bennett University | Problem statement: SIH26091

Sahayak helps rural artisans and micro-entrepreneurs find government schemes and make basic financial decisions, in their own language, by text or voice. Every answer cites its official source and date. When no official source matches a question, Sahayak refuses honestly instead of inventing advice.

Demo video: https://drive.google.com/file/d/1cdlKXVz0rNrQlzIvLNq1_JqK3sH5dOuU/view?usp=drive_link

## Team

| Member | Role |
| --- | --- |
| Kartikeya Kant Srivastava (leader) | Backend, RAG advisor, voice integration, repository |
| Harshita Shalini | Language testing, test cases |
| Yeshti Setia | UI/UX wireframes, design diagrams |
| Aashi Sharma | Research, Business Model Canvas, presentation |
| Dhruv Sharma | Field survey, testing, video |

## Where to find each stage

| Stage | Location |
| --- | --- |
| Planning and problem identification | [documentation/01-planning](documentation/01-planning/Problem_Identification_and_Planning.md) |
| Design | [documentation/02-design](documentation/02-design/Design_Documentation.md) |
| Development and implementation | `Backend/`, `Frontend/`, `sih26091/` (see below) |
| Testing | [documentation/03-testing](documentation/03-testing/Testing.md) |
| Results | [documentation/04-results](documentation/04-results/Results.md) |
| Conclusion and future work | [documentation/06-conclusion-future-work](documentation/06-conclusion-future-work/Conclusion_and_Future_Work.md) |
| Supporting documents (BMC, PPT, final report) | [documentation/05-supporting](documentation/05-supporting/README.md) |

## Code structure

| Folder | Contents |
| --- | --- |
| `Frontend/` | Plain HTML/CSS/JS web app: state register, language picker, chat page |
| `Backend/` | FastAPI server (`app/main.py`), RAG engine, finance tools, transcription, ChromaDB index, scheme PDFs for 26 states in `data/raw` |
| `sih26091/` | Streamlit version (Sahayak dashboard) with calculators, scheme matcher, RAG chain, i18n, gTTS audio |

## How to run the website

Backend (terminal 1):

```
cd Backend
conda create -n sih python=3.10 -y
conda activate sih
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend (terminal 2):

```
cd Frontend
python3 -m http.server 5500
```

Open http://localhost:5500. The frontend talks to the backend at http://127.0.0.1:8000 (see `Frontend/config.js`). API docs are at http://127.0.0.1:8000/docs.

API keys: copy `sih26091/.env.example` to `.env` and add your own keys. Keys are not stored in this repository.

## Tech stack

Python, FastAPI, ChromaDB, LangChain, sentence-transformers embeddings, Groq, Wispr Flow (voice input), gTTS (audio), HTML/CSS/JavaScript, Streamlit.

## SDGs

SDG 8 (primary), SDG 1, SDG 9, SDG 10.
