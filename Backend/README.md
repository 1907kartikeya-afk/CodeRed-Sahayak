# Rural Entrepreneur Scheme Advisor -- Backend

FastAPI backend for a website with one page per Indian state, each with a
chatbot that answers questions **only** using government scheme data you've
fed it for that state.

## Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then paste your real Anthropic API key into .env
```

Load the `.env` file (either add `python-dotenv` loading at the top of
`app/main.py`, or just `export ANTHROPIC_API_KEY=...` in your shell before
running).

Run the server:
```bash
uvicorn app.main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` -- FastAPI gives you a free interactive
test page for every endpoint, so you can try `/states`, `/ingest`, and
`/chat` right in the browser before your frontend even exists.

## How data feeding works

Two options:

**Option A -- one-by-one via the API** (good for testing):
```bash
curl -X POST http://localhost:8000/states/rajasthan/ingest \
  -H "Content-Type: application/json" \
  -d '{"text": "PM Vishwakarma Yojana provides ... [paste real scheme text] ...", "source": "PM Vishwakarma Yojana - official portal"}'
```

**Option B -- bulk load from files** (what you'll actually use):
1. Save each scheme's official text as a `.txt` file.
2. Put it in `data/raw/<state-slug>/<name>.txt` (slugs are in `app/states.py`,
   e.g. `rajasthan`, `uttar-pradesh`).
3. Run `python data_loader.py` -- it ingests every file for every state in one go.

Re-running ingestion for the same text will duplicate chunks, so during
testing it's easiest to delete the `data/chroma` folder and re-run
`data_loader.py` fresh when you update your source files.

## How the "don't know, don't hallucinate" behavior works

Explained in detail in `app/rag_engine.py`, but the short version:

1. Every question is compared against your fed-in data. If nothing is
   close enough in meaning, the bot returns a fixed "I don't have this
   information" message **without ever calling the LLM.**
2. If something relevant *was* found, the LLM is instructed (via a strict
   system prompt) to answer using *only* that retrieved text, and to say
   the same fixed message if the retrieved text still doesn't actually
   answer the question.

Both checks matter -- the first catches "no data at all", the second
catches "found something topically related, but it doesn't actually
answer this specific question."

**Before your demo:** test this deliberately. Ask it something you know
your data doesn't cover, and confirm it says "I don't know" instead of
guessing. Also tune `DISTANCE_THRESHOLD` in `rag_engine.py` -- too loose
and it'll guess; too tight and it'll say "I don't know" even for things
it actually has data on.

## API summary

| Endpoint | Purpose |
|---|---|
| `GET /states` | List of all 28 states -- use this to render your homepage columns |
| `POST /states/{slug}/ingest` | Feed scheme text in (admin/data-loading step) |
| `POST /states/{slug}/chat` | `{"question": "..."}` -> grounded answer + sources, or "I don't know" |

Each state's data is stored in a completely separate vector collection, so
a Rajasthan question can never accidentally get answered using Bihar's data.

## Next steps for your team

- Frontend calls `GET /states` for the homepage, and `POST /states/{slug}/chat`
  for the chat page -- that's the whole contract, agree on it with whoever's
  building the frontend today.
- The biggest time sink will be converting official scheme PDFs/pages into
  clean `.txt` files -- start that in parallel with building the frontend,
  it doesn't block anything else.
- Multilingual support (Hindi etc.) isn't in this version -- ask if you want
  that added once the core flow is working.
