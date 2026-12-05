# SIH26091 — Project Summary & Conclusion Sheet

## The Problem Statement
**SIH26091 (Software)** — AI-Driven Hyper-Local Business Advisory and Financial Structuring Assistant for Rural Micro-Entrepreneurs
- **Theme:** Agriculture, FoodTech & Rural Development
- **Sponsoring Ministry:** Ministry of Social Justice and Empowerment (MoSJE)
- **Prize:** ₹1,00,000
- **Deadline:** 20 September 2026
- **Note:** Only the title is officially published for this PS as of this chat — no detailed government brief was found. Everything below on approach/features is our own interpretation, not a quoted government spec. Verify on sih.gov.in before finalizing.

**In plain terms:** Rural micro-entrepreneurs (a tailor, a snack seller, a small poultry farmer) have no easy way to get business advice — profit tracking, loan eligibility, government scheme matching — that a formal advisor would normally provide. The ask is a digital assistant that gives this guidance directly.

---

## The Solution Concept
An AI chatbot (RAG-based) + simple financial calculators, packaged in a basic web interface:
1. **Chatbot** — answers questions on schemes, pricing, and loans using *only* verified government documents (not general AI knowledge) — reduces hallucination
2. **Calculators** — rule-based (no AI needed): profit/loss, loan eligibility, pricing suggestions
3. **Interface** — simple web app (Streamlit) tying both together

---

## Why This Idea (Reasoning)
- Matches your Python/ML learning trajectory — buildable without advanced ML expertise
- Realistic scope for team + timeline (no hardware, no specialized domain access needed)
- Aligns with your stated goal of practical AI projects solving real problems
- Genuine differentiation from "just use ChatGPT" exists — see below

---

## Tech Stack (Final, No-Debate Picks)
- Python 3.10+
- LangChain (RAG orchestration)
- ChromaDB (vector database, runs locally)
- Groq API (free tier) or OpenAI (~₹400-800 if needed) for the LLM
- Streamlit (interface)
- **Total cost: ₹0–800** — use Groq's free tier to keep it at ₹0

---

## Data Sources (for the Knowledge Base)
Pull real content from official sources only:
- Mudra Yojana — mudra.org.in
- PMEGP — kviconline.gov.in/pmegp
- Stand-Up India — standupmitra.in
- NABARD schemes — nabard.org
- NRLM — aajeevika.gov.in
- DC-MSME — dcmsme.gov.in
- RBI financial literacy material — rbi.org.in

Note the date you copied each scheme's details ("as of [date]") — schemes update, and this is a good honest "future scope" line for your pitch.

---

## Compressed Roadmap (~12 Days, Sep 1–7 Deadline)
| Days | Task |
|---|---|
| 1–2 | Environment setup, project folders, start collecting 3–4 real documents |
| 2–3 | Build knowledge base script (load → chunk → embed → store) |
| 3–5 | Build RAG chatbot logic, test against 5 sample questions |
| 3–6 | Build calculators (parallel, no AI dependency) |
| 6–7 | Build Streamlit interface, connect chatbot + calculators |
| 7–9 | Integration testing, fix answers via better documents (not code) |
| 9–10 | Build pitch deck |
| 10–11 | Rehearse live demo 3–4 times, prepare backup video |
| 12 | Buffer day — fix critical bugs only, submit early |

**Fallback if RAG isn't working by day 6–7:** simplify to keyword-matching instead of full vector search — still a legitimate, demoable prototype.

---

## "Why Is This Better Than ChatGPT/Claude?" — Rehearsed Answer
> "We're not trying to build something smarter than ChatGPT. ChatGPT can hallucinate specific facts like scheme eligibility, because it answers from general training data. Our system only answers from verified government documents we've fed it — if it doesn't know, it says so instead of guessing. We've also built structured calculators a general chatbot doesn't offer out of the box."

**If pushed further ("just upload the PDF to ChatGPT yourself"):**
> "Technically yes, for one conversation — but that assumes the user knows to do that. Our tool is purpose-built and always ready, no setup, for someone who's never used AI before."

**Strongest differentiator — hyper-local/state-level schemes:**
> "National schemes are well-indexed online, so any chatbot can find those. But state and district-level schemes are often only in scattered PDFs or not digitized at all — that's a data-availability problem, not an intelligence one. We manually curate this hyper-local data, which general AI tools can't replicate through search alone."
- **Honest scope note:** actually sourcing hyper-local data is too time-consuming for the 12-day window — pitch it as your key differentiator and immediate next phase, while the demo itself runs on solid central scheme data (Mudra, PMEGP).

---

## Honest Risk Assessment
- Execution risk is real: RAG pipelines fail in non-obvious ways (embedding errors, API limits, environment setup) — a broken live demo is worse than a simple, fully-working one
- Trust/adoption in the real world is a genuine unsolved problem (not just a pitch problem) — good instinct to keep questioning this as you think about a future startup
- Distribution to actual rural users would need NGO/government partnership — not solvable within the hackathon scope, and worth naming as future work rather than overselling

---

## Team Pitch Structure (7 Steps)
1. Open with the human problem, not the tech
2. State the one-line solution
3. Show it's feasible in your timeline (real roadmap, real stack)
4. Assign concrete roles to each teammate up front
5. Pre-empt the "why not ChatGPT" objection
6. Be upfront about scope/limitations (hyper-local data, timeline)
7. Close by asking for real feedback on feasibility + roles, not just a vote

---

*Compiled from our conversation — verify all official SIH details independently on sih.gov.in before your team commits.*
