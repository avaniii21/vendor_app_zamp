# VendorFlow — AI Solutions Associate Case Study (PS-2)

A polished, dark-mode vendor onboarding review prototype for the AI Solutions Associate case study.

## Run locally

Requires Python 3.10+.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit (usually `http://localhost:8501`).

## What it demonstrates

- Vendor intake through a form or JSON upload.
- Required-field and document completeness checks.
- GSTIN pattern validation for India and email syntax validation.
- Company name vs. bank account holder consistency review.
- Duplicate tax-ID signal using session history plus a demo flag.
- Decision policy with rationale: `READY FOR REVIEW`, `PENDING REVIEW`, or `REJECTED`.
- Live workflow trace, follow-up draft, audit fingerprint, session dashboard, and JSON export.
- Five built-in demo scenarios: clean submission, missing documents, bank name mismatch, duplicate signal, invalid tax ID.

## Demo scenarios

Use the left sidebar to select a scenario and click **Load scenario**. Then click **Run onboarding review**.

Suggested demo order:
1. Clean submission → READY FOR REVIEW
2. Missing documents → PENDING REVIEW
3. Bank name mismatch → PENDING REVIEW
4. Invalid tax ID format → REJECTED
5. Duplicate tax ID signal → PENDING REVIEW

## Honest scope and limitations

This is a candidate demo using synthetic data. Tax IDs are format-checked only, not government-verified. Bank details and uploaded document authenticity are not externally verified. Duplicate detection is session-local plus a demo flag, not a live registry. `READY FOR REVIEW` means configured checks passed; procurement still makes the final approval. No payment or external communication is triggered.

## Production next steps

Add secure document storage, OCR/extraction, verified company/tax/bank/sanctions APIs, role-based access, encryption, retention controls, durable database-backed audit logs, and a human approval queue. Never use unmasked real bank details in a public demo.
