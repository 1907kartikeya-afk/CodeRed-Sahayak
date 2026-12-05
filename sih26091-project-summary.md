# SIH26091 Project — Summary & Conclusion Sheet

## The Problem Statement
**SIH26091** — "AI-Driven Hyper-Local Business Advisory and Financial Structuring Assistant for Rural Micro-Entrepreneurs," sponsored by the Ministry of Social Justice and Empowerment, Smart India Hackathon 2026.

## What Was Built: "Sahayak"

### Backend (Python / FastAPI)
- A RAG (Retrieval-Augmented Generation) chatbot, one isolated instance per Indian state (28 total), so a query on one state's page can never leak data from another state
- **Two-layer anti-hallucination system:**
  1. Retrieval threshold — if nothing stored is similar enough to the question, the AI is never even called; a fixed "I don't know" response is returned
  2. Strict system prompt — even when context is retrieved, the AI is instructed to say "I don't know" if that context doesn't actually answer the question
- Vector storage via ChromaDB, with local, free embeddings (`sentence-transformers`) — no cost for the retrieval side
- Conversation memory per session, so follow-up questions work the way a real conversation would
- Real data loaded and tested: 5 real Bihar government schemes (PM Vishwakarma, Bihar Startup Policy, Stand-Up India, Mukhyamantri Ati Pichhada Varg Udyami Yojana, Mukhyamantri Samekit Chaur Vikas Yojana), ingested via both single-document API calls and a bulk PDF/txt loader script
- Later work by another session added bilingual support (native language names for all 28 states, a `language` field end-to-end) and swapped the AI provider from Anthropic (Claude) to Google Gemini

### Frontend (HTML/CSS/JS, no build step)
- A "ledger/register" visual theme — homepage lists all 28 states as register entries, each opening into a chat page styled like an open ledger book
- Installable as a PWA (manifest, service worker, custom install button) — later became the actual source of a major, hard-to-diagnose bug (a stale cached `app.js` served by an old service worker, ultimately fixed by unregistering it via Chrome DevTools)
- Went through several visual iterations: initial ledger design → glassmorphism/depth polish → a dark, bold "hero" redesign with stat cards and a live search panel → back to a simpler indigo/badge-row version with a custom logo

### Financial Feasibility Engine (Node.js / Express, separate service)
- A completely separate microservice (port 3000) covering: profit, profit margin, cash flow, break-even units, ROI, project cost, loan amount, government scheme matching (Mudra/PMEGP/Stand-Up India tiers), EMI repayment schedules (with moratorium handling), quarterly repayment summaries, and a market-feasibility module (competitor mapping, market reach, SWOT, opportunity/threat analysis)
- Verified by actually running it end-to-end, not just reading the code — this caught a real bug (missing `express`/`cors` in `package.json`) and later, in a review by another session, a genuine financial-logic bug around moratorium interest not being capitalized
- Explicitly flagged as containing **placeholder/illustrative** scheme interest rates and margin percentages, not verified against current official circulars

## Team
6 members, BTech CSE — all first-years (including you), no seniors on the team. Along the way, you built connections with several 3rd/4th-year seniors elsewhere at the event, including last year's hackathon winner from your college.

## The Debugging Journey (the real lesson here)
A significant part of this project's difficulty came from **multiple different AI sessions editing the same codebase without visibility into each other's changes** — this caused the AI provider to get silently swapped (Anthropic → Gemini), a bilingual feature to be described as "done" without actually being wired into the real frontend files, and a stale service worker to keep serving broken code no matter how many times the underlying file was fixed. The most valuable takeaway going forward: **verify by actually running things** (compiling, testing, checking real file contents) rather than trusting a description of what was done — this is what eventually cut through the confusion each time.

## Outcome
✅ Qualified **Phase 1** (screening round)
❌ Did not advance past **Phase 2** (on-site hackathon round at Bennett University)

## What's Next
Returning to your **book recommendation project** — a content-based + collaborative filtering recommender, using Kaggle datasets and pandas, framed as an MVP-iteration learning exercise (per your longer-term AI-startup plan: build practical skills project by project before pursuing co-founders).
