# Testing

## Approach

1. **Language test cases:** 180 test cases across states and union territories (`India_States_UTs_Language_Test_Cases_180`; add a CSV or Excel copy to this folder). Each case has a user question, the language, and the expected behaviour.
2. **Smoke test:** `sih26091/test_smoke.py` (run with `pytest`).
3. **Manual feature checks** on the running website, listed below.
4. **Field feedback** from small shopkeepers (notes in `01-planning`).

## Manual feature checks

Fill in the result column after you run each check on the live app.

| # | Check | Expected | Result | Notes |
| --- | --- | --- | --- | --- |
| 1 | Open the homepage | Sections load: Register, Modules, Process, Calculators, Voice | | |
| 2 | Select Bihar in the state register | Language picker opens with five options | | |
| 3 | Choose Hindi and open chat | Chat page opens | | |
| 4 | Ask "schemes for young entrepreneurs in Bihar" | Answer with source and date | | |
| 5 | Ask an off-topic question | Honest refusal, no invented advice | | |
| 6 | Ask the same question in another language | Answer in that language | | |
| 7 | Move the calculator sliders | Borrowing capacity and break-even update | | |
| 8 | Speak a question (voice input) | Text appears and is answered | | |
| 9 | Play audio reply | Audio plays in the chosen language | | |

## Summary of results

- Test cases run: [number] of 180
- Passed: [number]
- Weakest languages or states: [fill in]
- Known issues: [fill in]

## Limitations found in testing

- Voice and translation quality varies by language.
- If the backend is not running, the website shows no answers.
- States without scheme documents return "I don't have information about this."
