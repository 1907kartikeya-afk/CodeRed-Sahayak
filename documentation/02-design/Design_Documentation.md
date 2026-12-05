# Design Documentation

Sahayak is a voice-enabled, multilingual advisor. A user opens the landing page, chooses a state from the register (36 states and union territories), picks a language (native or English), and asks a question by typing or speaking. The backend sends the question to one of three modules and returns a cited answer, with optional regional audio.

## System architecture

```mermaid
flowchart TD
  U["Artisan or SHG member"] --> F["Web frontend: register, chat, dashboard"]
  W["Wispr Flow: voice to text"] --> F
  F --> T["Regional TTS: audio playback"]
  F --> B["Backend API: query router, language layer"]
  B --> A["A: Scheme advisor (RAG + refusal gate)"]
  B --> C["B: Calculators (rule-based, no AI)"]
  B --> M["C: Matcher (profile to schemes)"]
  A --> D1["ChromaDB index: official circulars"]
  C --> D2["RBI FOIR rule: 50% repayment ceiling"]
  M --> D3["Scheme rules: subsidy, portal links"]
```

## Query flow and refusal gate

```mermaid
flowchart TD
  Q["Spoken or typed query"] --> E["Embed query: semantic vector"]
  E --> S["ChromaDB search over official circulars"]
  S --> X{"Match above threshold?"}
  X -- No --> R["Honest refusal: no invented advice"]
  X -- Yes --> G["Grounded answer: source, date, portal URL"]
  Q --> K["Calculators for financial questions"]
  K --> G
  G --> V["Regional audio, if voice requested"]
```

## User journey

```mermaid
flowchart LR
  L["Landing page: hero, modules, process"] --> S["State register: 36 jurisdictions, search"]
  S --> P["Language picker: native or English"]
  P --> C["Advisor chat: type or speak"]
  C --> A["Cited answer: optional audio"]
  L --> K["Calculators: live sliders"]
```

## Modules

| Module | What it does |
| --- | --- |
| Verified Scheme Advisor | RAG over official scheme documents, cites source and date, refuses when nothing matches |
| Deterministic Calculators | Rule-based: EMI, break-even, profit, borrowing capacity under the RBI 50% FOIR rule |
| Hyper-Local Matcher | Maps a user profile to matching schemes (district-level data is future work) |
| Accessible Dashboard | Large buttons and simple language for low digital literacy |
| Wispr Flow Voice Access | Voice-to-text input, with audio replies in the chosen language |

## Data design

- **Scheme documents:** official PDFs for 26 states in `Backend/data/raw/<state>/`, plus central scheme texts (Mudra, PMEGP, Stand-Up India, NABARD, NRLM, RBI) in `sih26091/data/docs/`.
- **Vector index:** documents are split, embedded with a sentence-transformers model and stored in ChromaDB (`Backend/data/chroma`).
- **Language data:** state-to-language mapping in `sih26091/data/state_languages.json`. Bihar offers Hindi, Maithili, Bhojpuri, Urdu and English.

## API (Backend)

| Endpoint | Purpose |
| --- | --- |
| `GET /states` | List of states for the register |
| `POST /states/{slug}/chat` | Ask a question for one state, in the chosen language |
| `/docs` | Interactive API documentation (FastAPI) |

## Technology choices

| Need | Choice | Reason |
| --- | --- | --- |
| Web API | FastAPI | Fast to build, automatic API docs |
| Retrieval | ChromaDB with sentence-transformers | Runs locally, no paid service for search |
| Answer generation | LangChain with Groq | Grounded answers from retrieved text |
| Voice input | Wispr Flow | Voice to text |
| Audio output | gTTS | Regional-language speech |
| Frontend | Plain HTML/CSS/JS | No build step, runs on a basic setup |

## Safeguards

- Answers come only from retrieved official text, with source and date.
- A similarity threshold triggers an honest refusal when no source matches.
- Financial results come from fixed rules, not from AI.
- The tool gives guidance, not official financial advice.

## Diagram images

Add the three design diagram images (architecture, query flow, user journey) and the UI wireframes to this folder.
