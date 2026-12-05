# Conclusion and Future Work

## Conclusion

Sahayak shows that a small team can build a practical advisor for rural micro-entrepreneurs that is honest about what it knows. By answering only from official scheme documents, showing the source and date, and refusing when no source matches, it avoids the main risk of AI advice for people who depend on it. Rule-based calculators keep financial results consistent and explainable, and voice input with regional-language audio lowers the barrier for users with low digital literacy.

Key lessons:

- For people who act on advice, a refusal is better than a wrong answer.
- Language access matters as much as the information itself.
- Reliable retrieval depends on the quality and coverage of the source documents.

## Limitations

- Scheme data is mostly central and state level, not district or block level.
- Scheme documents are indexed for 26 states; other states return no answer.
- Voice and translation quality varies by language and needs more testing with native speakers.
- The backend must be run locally; there is no permanent public deployment yet.
- The tool gives guidance, not official financial advice.

## Future work

1. Add hyper-local data: district and block level schemes, local bank and office details.
2. Add scheme documents for the remaining states and union territories and keep them updated from official sources.
3. Improve regional-language quality with native-speaker review and more languages.
4. Deploy the backend publicly so users do not need to run it locally.
5. Add saved user profiles so the matcher can suggest schemes automatically.
6. Run a pilot with self-help groups and artisans and use their feedback to improve the advisor.
