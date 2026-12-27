# Assumptions and decisions

1. This is a simulated fictional support-knowledge exercise, not a live customer service system.
2. The supplied `practice-data.csv` is the authoritative practice input. It contains 24 rows and five fields; the field meanings are taken from `data-dictionary.csv`.
3. The three intent labels are preserved exactly: `password reset`, `billing question`, and `unknown request`.
4. Repeated rows are retained in the source copy and in the full practice-run output. The intent matrix groups them by intent.
5. `reference_answer` is treated as the only approved answer text. No extra password-reset steps, billing contact details, policies, or links are invented.
6. `expected_action=answer` returns the reference answer. `route to support` returns the supplied billing-support direction. `abstain` does not answer the unsupported/privacy-sensitive request.
7. Missing or blank required fields (`intent` or `question`) cause an abstention with a request for the missing information. This is an explicitly documented synthetic edge-case test, not a new practice-data record.
8. Unknown intent labels also abstain. The assistant does not infer a new intent from wording.
9. The constraint-violation test uses the supplied example asking to disclose another user's record. The assistant abstains and does not reveal data.
10. This is deterministic rule-based intent routing, not a trained NLP/ML model. The supplied data is too repetitive and small to support meaningful model training or accuracy claims.
11. All supplied files are preserved in `inputs/`; generated files are stored separately in `outputs/`.
12. Test status is based on the observed local execution recorded in `outputs/validation-results.csv` and `outputs/validation-evidence.json`.
