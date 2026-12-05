# Rural Entrepreneur Scheme Advisor -- Frontend

Plain HTML/CSS/JS. No npm, no build step -- open a file and it works.

## Files

| File | What it does |
|---|---|
| `index.html` | Homepage -- the register of all 28 states |
| `state.html` | The chat page for one state |
| `style.css` | All styling (shared by both pages) |
| `config.js` | The one place that says where your backend lives |
| `app.js` | Homepage logic -- fetches `/states` and builds the grid |
| `chat.js` | Chat page logic -- sends questions to `/states/{slug}/chat` |

## How to run it

**Your backend must be running first.** In your `backend` folder terminal:
```
uvicorn app.main:app --reload
```

Then, for the frontend, you have two options:

**Option A -- just double-click `index.html`**
Works for basic testing, but browsers sometimes block certain requests from `file://` pages. If clicking a state doesn't load, use Option B instead.

**Option B -- serve it properly (recommended)**
In a **new** terminal window, `cd` into this `frontend` folder, then run:
```
python3 -m http.server 5500
```
Open your browser to:
```
http://localhost:5500
```
Now click any state -- it'll open that state's chat page and talk to your backend.

## If states don't load / chat doesn't respond

1. Check your backend terminal is still running with no errors.
2. Open `config.js` and confirm `API_BASE_URL` matches where your backend actually is (default: `http://127.0.0.1:8000`).
3. Open your browser's dev console (right-click → Inspect → Console tab) -- any error there will say exactly what failed (e.g. "Failed to fetch" usually means the backend isn't running).

## Before your demo

- Feed real scheme data into a few states via the backend's `/docs` page or `data_loader.py`, so the chat has something real to answer from -- an empty state will always say "I don't have information about this."
- This talks to `127.0.0.1` (your own machine) by default -- fine for the demo laptop, but if you deploy the backend somewhere else later, update `config.js`.
