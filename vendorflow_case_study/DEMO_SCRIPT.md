# VendorFlow — 5-minute demo walkthrough

Keep this open beside your recording. Speak naturally; the timing is a guide.

## 0:00–0:35 — Problem and product

“Vendor onboarding is often slowed by incomplete submissions and inconsistent details. VendorFlow turns a vendor submission into a structured review, explains what passed or needs attention, and drafts the next communication. It is intentionally rules-first for checks that should be deterministic, with a human reviewer responsible for final approval.”

## 0:35–1:30 — Happy path

1. Open the Review workspace.
2. In the sidebar, select **Clean submission** and click **Load scenario**.
3. Click **Run onboarding review**.
4. Show the live workflow trace and the **READY FOR REVIEW** decision.

Say: “The record is parsed, required fields and documents are checked, formats are validated, names are compared, and the duplicate signal is screened. This result means the configured demo checks passed; it is not a claim that a bank or tax authority has verified the vendor.”

## 1:30–2:30 — Missing document edge case

1. Select **Missing documents** and load it.
2. Run the review.
3. Expand **Issues to resolve** and show the follow-up draft.

Say: “The workflow does not approve an incomplete record. It returns pending review and converts the issues into a vendor-ready follow-up. That avoids an unhelpful generic rejection and makes the next action explicit.”

## 2:30–3:20 — Bank-name mismatch edge case

1. Select **Bank name mismatch** and load it.
2. Run the review.

Say: “A name mismatch is a risk signal, not proof of fraud. I route it to manual review rather than automatically rejecting it. The decision is conservative and explainable.”

## 3:20–4:10 — Hard validation + duplicate signal

1. Load **Invalid tax ID format** and run it. Show **REJECTED**.
2. Then load **Duplicate tax ID signal** and run it. Show **PENDING REVIEW**.

Say: “A format failure is a hard validation error. A duplicate signal needs investigation. Different failure types produce different outcomes.”

## 4:10–5:00 — Dashboard and design choices

Open **Run history** and export the audit log.

Say: “Every run is visible in session history with a status and audit fingerprint. I kept external checks out of this prototype so it never pretends to verify bank, tax, sanctions or company records. In production I would connect verified sources, secure document storage, role-based access, a durable audit database and a human approval queue.”

## Interview points to remember

- Rules-first for required fields, document presence, syntax and consistency checks; AI is not necessary for deterministic rules.
- `READY FOR REVIEW` is not final approval; a human procurement owner decides.
- Missing information or risk signals are pending; hard format errors are rejected.
- Duplicate matching is demo/session scope, not a live registry.
- Never upload real unmasked bank details to the public demo.
