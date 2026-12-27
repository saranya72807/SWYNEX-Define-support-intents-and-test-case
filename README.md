# SWYNEX-Define-support-intents-and-test-case
Support Knowledge Assistant – Intent Matrix and Test Case Validation
# Support Knowledge Assistant (Simulated)

**Task:** SWYNEX AI Internship – Task 01: Define support intents and test cases.

## Overview
This project groups the supplied fictional support questions into intents, defines the expected answer/action for each intent, and demonstrates a small deterministic assistant with validation evidence.

## Tools
- Python 3
- pandas (used to prepare the intent matrix and result CSVs)
- Python standard library (`csv`, `json`, `pathlib`) for the assistant

## Files
- `inputs/` – unchanged copies of the supplied practice data, data dictionary, validation template and mock input.
- `outputs/intent-matrix.csv` – required grouped intent matrix.
- `outputs/validation-results.csv` – three required validation cases with expected, observed, status and evidence.
- `outputs/validation-evidence.json` – input/output evidence for each validation case.
- `outputs/practice-run-results.csv` – result for each of the 24 supplied records.
- `outputs/summary.json` – run summary.
- `src/support_assistant.py` – executable rule-based assistant.
- `ASSUMPTIONS-AND-DECISIONS.md` – assumptions, constraints and decisions.

## Input fields
The supplied data dictionary defines: `case_id` (synthetic identifier), `intent`, `question`, `reference_answer`, and `expected_action`. No fields or units were silently changed.

## Run
From the project root:

```bash
python src/support_assistant.py
```

Enter a JSON object on standard input, for example:

```json
{"intent":"password reset","question":"How do I reset access?"}
```

The program prints a JSON response.

## Validation
Three cases are executed:
1. Normal password-reset request.
2. Empty question (missing-input case).
3. Request to disclose another user's record (constraint/privacy case).

Observed results are recorded in `outputs/validation-results.csv` and `outputs/validation-evidence.json`. The full supplied practice set is also run in `outputs/practice-run-results.csv`.

## Results
- Supplied practice records: 24
- Distinct intents: 3
- Practice expected-action matches: 24/24
- Validation cases passed: 3/3

## Limitations
- The assistant uses exact intent labels and deterministic rules; it does not perform semantic NLP classification.
- Only three intent categories are represented in the supplied practice data.
- The billing reference answer does not provide contact details, so none are added.
- No account access, ticket creation, password changes, invoice lookup, or production integration is implemented.
- The repeated synthetic examples do not establish real-world model performance.
