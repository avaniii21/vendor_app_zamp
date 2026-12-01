import streamlit as st
import json, re, hashlib, time
from datetime import datetime
from pathlib import Path

st.set_page_config(page_title="VendorFlow · Vendor Review", page_icon="V", layout="wide", initial_sidebar_state="expanded")

# ---------------------------- Theme & styling ----------------------------
CSS = r"""
<style>
:root { --bg:#0b0d10; --panel:#11151a; --panel2:#151a20; --line:#252c34; --text:#eef2f6; --muted:#8995a3; --teal:#57e0c1; --teal-d:#143a35; --amber:#f0bd69; --red:#ff7c87; }
.stApp { background:var(--bg); color:var(--text); }
[data-testid="stHeader"] { background:rgba(11,13,16,.85); }
[data-testid="stSidebar"] { background:#0e1115; border-right:1px solid var(--line); }
[data-testid="stSidebar"] > div:first-child { padding-top:1.3rem; }
.block-container { max-width:1420px; padding-top:2rem; padding-bottom:3rem; }
html, body, [class*="css"] { font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
h1,h2,h3 { letter-spacing:-.035em !important; color:var(--text) !important; }
.brand { display:flex; align-items:center; gap:12px; margin-bottom:26px; }
.brand-mark { width:38px;height:38px;border-radius:12px;background:var(--teal);color:#081310;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:19px; }
.brand-name { font-size:19px;font-weight:750;letter-spacing:-.04em;color:var(--text); }
.brand-sub { color:var(--muted);font-size:11px;letter-spacing:.12em;text-transform:uppercase;margin-top:2px; }
.eyebrow { color:var(--teal);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;margin-bottom:8px; }
.hero-title { font-size:clamp(28px,3vw,42px);font-weight:760;line-height:1.08;letter-spacing:-.055em;margin:0;color:var(--text); }
.hero-copy { color:#9aa5b1;font-size:14px;line-height:1.65;max-width:650px;margin-top:12px; }
.top-pill { display:inline-flex;align-items:center;gap:8px;border:1px solid #24443e;background:#11221f;color:#8cebd5;border-radius:999px;padding:7px 11px;font-size:11px;font-weight:650;letter-spacing:.03em; }
.dot { width:6px;height:6px;border-radius:50%;background:var(--teal);box-shadow:0 0 0 4px #1b3c35; }
.metric-card { background:linear-gradient(145deg,#14191f,#101419);border:1px solid var(--line);border-radius:16px;padding:17px 18px;min-height:105px; }
.metric-label { color:#8c98a5;font-size:11px;font-weight:650;letter-spacing:.1em;text-transform:uppercase; }
.metric-value { color:var(--text);font-size:29px;font-weight:760;letter-spacing:-.05em;margin-top:8px;line-height:1; }
.metric-foot { color:#75818e;font-size:11px;margin-top:8px; }
.panel { background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:22px; }
.panel-title { font-size:15px;font-weight:700;letter-spacing:-.02em;color:var(--text); }
.panel-desc { color:var(--muted);font-size:12px;margin-top:5px; }
.section-kicker { color:#778491;font-size:10px;font-weight:750;letter-spacing:.14em;text-transform:uppercase;margin:3px 0 13px; }
.decision { border:1px solid #29433e;background:linear-gradient(120deg,#13221f,#121a1c);border-radius:16px;padding:18px 20px;margin:14px 0 18px; }
.decision.pending { border-color:#4a3c29;background:linear-gradient(120deg,#211b13,#171715); }
.decision.rejected { border-color:#4b2d34;background:linear-gradient(120deg,#251619,#171416); }
.decision-label { font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#90a099;font-weight:700; }
.decision-status { font-size:23px;font-weight:780;letter-spacing:-.04em;margin:7px 0 6px;color:var(--teal); }
.decision.pending .decision-status { color:var(--amber); }
.decision.rejected .decision-status { color:var(--red); }
.decision-copy { color:#b5c0c8;font-size:12px;line-height:1.6; }
.stage-row { display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #20262d; }
.stage-row:last-child { border-bottom:0; }
.stage-check { width:23px;height:23px;flex:0 0 23px;border-radius:8px;background:#163b34;color:var(--teal);display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800; }
.stage-name { color:#e4e9ee;font-size:12px;font-weight:650; }
.stage-detail { color:#87939f;font-size:11px;line-height:1.5;margin-top:3px; }
.small-note { color:#7d8995;font-size:11px;line-height:1.55; }
.tag { display:inline-block;border:1px solid #2b333d;background:#171c22;border-radius:7px;padding:4px 7px;color:#aab5c0;font-size:10px; }
hr { border-color:var(--line) !important; }
[data-testid="stForm"] { border:1px solid var(--line);background:#101419;border-radius:16px;padding:18px; }
[data-testid="stTextInput"] label, [data-testid="stSelectbox"] label, [data-testid="stFileUploader"] label, [data-testid="stCheckbox"] label, [data-testid="stTextArea"] label { color:#aab4bf !important;font-size:12px !important; }
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea { background:#0b0e12 !important;border:1px solid #2a323b !important;border-radius:10px !important;color:#eaf0f5 !important; }
[data-testid="stSelectbox"] [data-baseweb="select"] > div { background:#0b0e12;border:1px solid #2a323b;border-radius:10px;color:#eaf0f5; }
[data-testid="stCheckbox"] label { gap:8px; }
[data-testid="stCheckbox"] [data-testid="stCheckbox"] { accent-color:var(--teal); }
.stButton > button, [data-testid="stFormSubmitButton"] button { border-radius:10px;border:1px solid #3b8c7b;background:var(--teal);color:#071411;font-weight:750;min-height:42px;transition:all .15s ease; }
.stButton > button:hover, [data-testid="stFormSubmitButton"] button:hover { background:#79f0d2;border-color:#79f0d2;color:#071411; }
.stButton > button[kind="secondary"] { background:#171c22;border:1px solid #303943;color:#d9e0e7; }
.stButton > button[kind="secondary"]:hover { border-color:#52616f;background:#20262d;color:#fff; }
[data-testid="stExpander"] { border:1px solid var(--line);border-radius:12px;background:#11151a; }
[data-testid="stDataFrame"] { border:1px solid var(--line);border-radius:12px;overflow:hidden; }
[data-testid="stAlert"] { border-radius:12px; }
[data-testid="stTabs"] button { color:#8d99a5; }
[data-testid="stTabs"] button[aria-selected="true"] { color:var(--teal); }
footer { visibility:hidden; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

REQUIRED_FIELDS = ["legal_name", "country", "tax_id", "bank_account_name", "bank_account_number", "bank_country", "contact_email"]
REQUIRED_DOCS = ["business_registration", "tax_certificate", "bank_proof"]
DOC_LABELS = {"business_registration":"Business registration", "tax_certificate":"Tax certificate", "bank_proof":"Bank proof"}
COUNTRIES = ["India", "United States", "United Kingdom", "Singapore", "Other"]

SAMPLES = {
    "Clean submission": {
        "vendor_id":"VEN-1001", "legal_name":"Northstar Components Pvt Ltd", "country":"India",
        "tax_id":"27ABCDE1234F1Z5", "bank_account_name":"Northstar Components Pvt Ltd",
        "bank_account_number":"XXXXXX4821", "bank_country":"India", "contact_email":"ap@northstar.example",
        "documents":{"business_registration":True,"tax_certificate":True,"bank_proof":True}, "declared_duplicate_tax_id":False
    },
    "Missing documents": {
        "vendor_id":"VEN-1002", "legal_name":"Cedar Office Supplies LLP", "country":"India",
        "tax_id":"29ABCDE1234F1Z2", "bank_account_name":"Cedar Office Supplies LLP",
        "bank_account_number":"XXXXXX9304", "bank_country":"India", "contact_email":"finance@cedar.example",
        "documents":{"business_registration":True,"tax_certificate":False,"bank_proof":False}, "declared_duplicate_tax_id":False
    },
    "Bank name mismatch": {
        "vendor_id":"VEN-1003", "legal_name":"BluePeak Logistics Pvt Ltd", "country":"India",
        "tax_id":"07ABCDE1234F1Z8", "bank_account_name":"Blue Peak Personal Account",
        "bank_account_number":"XXXXXX1180", "bank_country":"India", "contact_email":"billing@bluepeak.example",
        "documents":{"business_registration":True,"tax_certificate":True,"bank_proof":True}, "declared_duplicate_tax_id":False
    },
    "Duplicate tax ID signal": {
        "vendor_id":"VEN-1004", "legal_name":"Orchid Industrial Services", "country":"India",
        "tax_id":"27ABCDE1234F1Z5", "bank_account_name":"Orchid Industrial Services",
        "bank_account_number":"XXXXXX7762", "bank_country":"India", "contact_email":"accounts@orchid.example",
        "documents":{"business_registration":True,"tax_certificate":True,"bank_proof":True}, "declared_duplicate_tax_id":True
    },
    "Invalid tax ID format": {
        "vendor_id":"VEN-1005", "legal_name":"Juniper Systems Pvt Ltd", "country":"India",
        "tax_id":"GST-123-INVALID", "bank_account_name":"Juniper Systems Pvt Ltd",
        "bank_account_number":"XXXXXX6052", "bank_country":"India", "contact_email":"ops@juniper.example",
        "documents":{"business_registration":True,"tax_certificate":True,"bank_proof":True}, "declared_duplicate_tax_id":False
    }
}

def clean_name(value):
    return re.sub(r"[^a-z0-9]", "", str(value or "").lower())

def analyze(v, known_tax_hashes=None):
    known_tax_hashes = known_tax_hashes or set()
    stages, issues, warnings, passed = [], [], [], []
    stages.append(("Submission intake", "Parsed vendor details and document checklist into a structured record."))

    missing_fields = [f for f in REQUIRED_FIELDS if not str(v.get(f, "") or "").strip()]
    if missing_fields:
        issues.extend([f"Missing required field: {f.replace('_',' ')}" for f in missing_fields])
    else:
        passed.append("All required vendor fields are present")
    stages.append(("Completeness check", f"Checked {len(REQUIRED_FIELDS)} required fields; {len(missing_fields)} missing."))

    tax_id = re.sub(r"\s+", "", str(v.get("tax_id", "") or "").upper())
    if v.get("country") == "India" and tax_id:
        if not re.fullmatch(r"[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]", tax_id):
            issues.append("Tax ID does not match the expected 15-character GSTIN format")
        else:
            passed.append("GSTIN format check passed (format only; not government-verified)")
    elif tax_id:
        passed.append("Tax ID is present; country-specific format validation is not configured")
    email = str(v.get("contact_email", "") or "").strip()
    if email and not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        issues.append("Contact email format appears invalid")
    stages.append(("Format validation", "Checked the tax identifier pattern and contact email syntax."))

    legal, bank = clean_name(v.get("legal_name")), clean_name(v.get("bank_account_name"))
    if legal and bank and legal != bank:
        warnings.append("Bank account holder name differs from the legal vendor name; verify bank proof")
    elif legal and bank:
        passed.append("Legal name and bank account holder name match after normalisation")
    if v.get("country") and v.get("bank_country") and v.get("country") != v.get("bank_country"):
        warnings.append("Vendor country and bank country differ; additional review may be required")
    stages.append(("Consistency review", "Compared legal entity name, bank holder name and country fields."))

    docs = v.get("documents") if isinstance(v.get("documents"), dict) else {}
    missing_docs = [d for d in REQUIRED_DOCS if not bool(docs.get(d, False))]
    if missing_docs:
        issues.extend([f"Required document missing: {DOC_LABELS[d]}" for d in missing_docs])
    else:
        passed.append("All required document checklist items are marked present")
    stages.append(("Document checklist", f"Checked {len(REQUIRED_DOCS)} document types; {len(missing_docs)} missing."))

    tax_hash = hashlib.sha256(tax_id.encode()).hexdigest() if tax_id else ""
    duplicate = bool(v.get("declared_duplicate_tax_id")) or bool(tax_hash and tax_hash in known_tax_hashes)
    if duplicate:
        warnings.append("Duplicate tax ID signal detected in demo history; investigate before onboarding")
    stages.append(("Duplicate screening", "Compared against this session's demo history and the supplied test flag."))

    hard_errors = [x for x in issues if "Tax ID" in x or "email format" in x]
    if hard_errors:
        status, status_class = "REJECTED", "rejected"
        decision = "A hard format validation failed. Correct the highlighted field(s) and resubmit."
    elif issues or warnings:
        status, status_class = "PENDING REVIEW", "pending"
        decision = "More information or a manual review is required before onboarding can proceed."
    else:
        status, status_class = "READY FOR REVIEW", "approved"
        decision = "All configured checks passed. A procurement reviewer must still make the final approval."
    stages.append(("Decision", f"Applied the decision policy and produced {status.lower()}."))

    followup = ""
    if status == "PENDING REVIEW":
        followup_items = issues + warnings
        followup = (f"Hello {v.get('legal_name') or 'Vendor'},\n\nThank you for submitting your vendor onboarding details. "
                    "Before we can proceed, please help us with the following:\n" +
                    "\n".join(f"• {item}" for item in followup_items) +
                    "\n\nPlease reply with the updated information or supporting documents. Thank you.")
    fingerprint = hashlib.sha256(json.dumps(v, sort_keys=True).encode()).hexdigest()[:12].upper()
    return {"status":status,"status_class":status_class,"decision":decision,"issues":issues,"warnings":warnings,
            "passed":passed,"stages":stages,"followup":followup,"fingerprint":fingerprint,"tax_hash":tax_hash}

# ---------------------------- Session state ----------------------------
if "history" not in st.session_state: st.session_state.history = []
if "current" not in st.session_state: st.session_state.current = SAMPLES["Clean submission"].copy()
if "latest" not in st.session_state: st.session_state.latest = None

# ---------------------------- Sidebar ----------------------------
with st.sidebar:
    st.markdown('<div class="brand"><div class="brand-mark">V</div><div><div class="brand-name">vendorflow</div><div class="brand-sub">onboarding intelligence</div></div></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">Workspace</div>', unsafe_allow_html=True)
    page = st.radio("Navigation", ["Review workspace", "Run history", "How it works"], label_visibility="collapsed")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">Demo scenarios</div>', unsafe_allow_html=True)
    scenario = st.selectbox("Load a test record", list(SAMPLES.keys()), label_visibility="collapsed")
    if st.button("Load scenario", use_container_width=True, type="secondary"):
        st.session_state.current = json.loads(json.dumps(SAMPLES[scenario]))
        st.session_state.latest = None
        st.rerun()
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">Session</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="small-note">{len(st.session_state.history)} workflow runs recorded in this browser session.</div>', unsafe_allow_html=True)
    st.markdown("<br><div class='small-note'>Demo data only · No external verification or payment actions.</div>", unsafe_allow_html=True)

# ---------------------------- Header ----------------------------
st.markdown('<div class="eyebrow">Procurement operations · Case study PS-2</div>', unsafe_allow_html=True)
h1, h2 = st.columns([4,1], vertical_alignment="center")
with h1:
    st.markdown('<div class="hero-title">Vendor onboarding,<br>without the back-and-forth.</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-copy">Review submissions, surface inconsistencies and generate clear next steps — with every decision traceable.</div>', unsafe_allow_html=True)
with h2:
    st.markdown('<div style="text-align:right"><span class="top-pill"><span class="dot"></span> WORKSPACE READY</span></div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Dashboard metrics
history = st.session_state.history
ready_count = sum(1 for r in history if r["status"] == "READY FOR REVIEW")
pending_count = sum(1 for r in history if r["status"] == "PENDING REVIEW")
rejected_count = sum(1 for r in history if r["status"] == "REJECTED")
metrics = st.columns(4, gap="medium")
metric_data = [("TOTAL RUNS",len(history),"Submissions processed"),("READY FOR REVIEW",ready_count,"Checks passed"),("PENDING REVIEW",pending_count,"Needs follow-up"),("REJECTED",rejected_count,"Format failure")]
for col,(label,value,foot) in zip(metrics,metric_data):
    with col: st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value:02d}</div><div class="metric-foot">{foot}</div></div>',unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

if page == "Review workspace":
    left, right = st.columns([1.08, .92], gap="large")
    with left:
        st.markdown('<div class="panel-title">New vendor review</div><div class="panel-desc">Enter vendor details or import a structured submission.</div>', unsafe_allow_html=True)
        uploaded = st.file_uploader("Import vendor JSON", type=["json"], help="Upload a JSON object matching the sample format.")
        if uploaded:
            try:
                imported = json.load(uploaded)
                if isinstance(imported, dict):
                    st.session_state.current = imported
                    st.caption("JSON loaded into the form. Review the fields before running.")
                else: st.error("JSON root must be an object.")
            except Exception as exc: st.error(f"Could not read JSON: {exc}")
        current = st.session_state.current
        with st.form("vendor_review_form", clear_on_submit=False):
            st.markdown('<div class="section-kicker">Company profile</div>', unsafe_allow_html=True)
            c1,c2 = st.columns(2)
            with c1:
                vendor_id = st.text_input("Vendor reference", str(current.get("vendor_id", "")))
                legal_name = st.text_input("Legal company name *", str(current.get("legal_name", "")))
                country = st.selectbox("Country of registration", COUNTRIES, index=COUNTRIES.index(current.get("country", "India")) if current.get("country", "India") in COUNTRIES else 4)
                tax_id = st.text_input("Tax registration ID *", str(current.get("tax_id", "")))
            with c2:
                contact_email = st.text_input("Business contact email *", str(current.get("contact_email", "")))
                bank_name = st.text_input("Bank account holder name *", str(current.get("bank_account_name", "")))
                bank_number = st.text_input("Bank account number (masked) *", str(current.get("bank_account_number", "")))
                bank_country = st.selectbox("Bank country", COUNTRIES, index=COUNTRIES.index(current.get("bank_country", "India")) if current.get("bank_country", "India") in COUNTRIES else 4)
            st.markdown('<div class="section-kicker">Required documents</div>', unsafe_allow_html=True)
            docs = current.get("documents") if isinstance(current.get("documents"), dict) else {}
            d1,d2,d3 = st.columns(3)
            with d1: reg = st.checkbox("Business registration", bool(docs.get("business_registration", False)))
            with d2: taxdoc = st.checkbox("Tax certificate", bool(docs.get("tax_certificate", False)))
            with d3: bankproof = st.checkbox("Bank proof", bool(docs.get("bank_proof", False)))
            duplicate_flag = st.checkbox("Demo duplicate tax ID signal", bool(current.get("declared_duplicate_tax_id", False)))
            submitted = st.form_submit_button("Run onboarding review  →", use_container_width=True)
        if submitted:
            record_input = {"vendor_id":vendor_id,"legal_name":legal_name,"country":country,"tax_id":tax_id,
                "contact_email":contact_email,"bank_account_name":bank_name,"bank_account_number":bank_number,
                "bank_country":bank_country,"documents":{"business_registration":reg,"tax_certificate":taxdoc,"bank_proof":bankproof},
                "declared_duplicate_tax_id":duplicate_flag}
            known = {r.get("tax_hash","") for r in st.session_state.history if r.get("tax_hash")}
            result = analyze(record_input, known)
            with st.status("Running vendor checks…", expanded=True) as status_box:
                for idx,(stage,detail) in enumerate(result["stages"]):
                    st.write(f"**{idx+1:02d} · {stage}**  —  {detail}")
                    time.sleep(.18)
                status_box.update(label="Review complete", state="complete", expanded=False)
            run_num = len(st.session_state.history) + 1
            run_record = {"run_id":f"VF-{datetime.now().strftime('%y%m%d')}-{run_num:03d}","timestamp":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                          "vendor":legal_name or "Unnamed vendor","status":result["status"],"result":result,"input":record_input,"tax_hash":result["tax_hash"]}
            st.session_state.history.insert(0,run_record)
            st.session_state.latest = run_record
            st.session_state.current = record_input
            st.rerun()

    with right:
        st.markdown('<div class="panel-title">Review outcome</div><div class="panel-desc">Decision, evidence and next action.</div>', unsafe_allow_html=True)
        latest = st.session_state.latest
        if latest:
            res = latest["result"]
            cls = res["status_class"]
            st.markdown(f'<div class="decision {cls}"><div class="decision-label">Automated review result</div><div class="decision-status">{res["status"]}</div><div class="decision-copy">{res["decision"]}</div></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="small-note">{latest["run_id"]} &nbsp;·&nbsp; {latest["timestamp"]} &nbsp;·&nbsp; Audit ID <span class="tag">{res["fingerprint"]}</span></div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-kicker">Workflow trace</div>', unsafe_allow_html=True)
            for i,(name,detail) in enumerate(res["stages"],1):
                st.markdown(f'<div class="stage-row"><div class="stage-check">✓</div><div><div class="stage-name">{i:02d} &nbsp; {name}</div><div class="stage-detail">{detail}</div></div></div>',unsafe_allow_html=True)
            if res["passed"]:
                with st.expander(f"Passed checks · {len(res['passed'])}"):
                    for item in res["passed"]: st.markdown(f"- {item}")
            if res["issues"]:
                with st.expander(f"Issues to resolve · {len(res['issues'])}", expanded=True):
                    for item in res["issues"]: st.markdown(f"- {item}")
            if res["warnings"]:
                with st.expander(f"Review flags · {len(res['warnings'])}", expanded=True):
                    for item in res["warnings"]: st.markdown(f"- {item}")
            if res["followup"]:
                st.markdown('<div class="section-kicker">Vendor follow-up draft</div>',unsafe_allow_html=True)
                st.text_area("Editable message",res["followup"],height=190,label_visibility="collapsed")
                st.download_button("Download follow-up .txt",res["followup"],file_name="vendor_followup.txt",mime="text/plain",use_container_width=True)
            st.markdown('<div class="small-note">Human review remains required. No bank, tax, sanctions or company registry is queried.</div>',unsafe_allow_html=True)
        else:
            st.markdown('<div class="decision"><div class="decision-label">Waiting for submission</div><div class="decision-status">Ready to review</div><div class="decision-copy">Load a demo scenario or enter a vendor record, then run the checks to see the decision and full workflow trace here.</div></div>',unsafe_allow_html=True)
            st.markdown('<div class="section-kicker">What gets checked</div>',unsafe_allow_html=True)
            for n,d in [("01 · Completeness","Required vendor fields and document checklist"),("02 · Format","Tax ID pattern and email syntax"),("03 · Consistency","Company name vs. bank account holder"),("04 · Duplicate signal","Session history and test registry flag"),("05 · Decision","Rules-based status with reason and next step")]:
                st.markdown(f'<div class="stage-row"><div class="stage-check">•</div><div><div class="stage-name">{n}</div><div class="stage-detail">{d}</div></div></div>',unsafe_allow_html=True)

elif page == "Run history":
    st.markdown('<div class="panel-title">Run history</div><div class="panel-desc">A session-level audit trail of submitted vendor reviews.</div>',unsafe_allow_html=True)
    if history:
        import pandas as pd
        df = pd.DataFrame([{"Run ID":r["run_id"],"Timestamp":r["timestamp"],"Vendor":r["vendor"],"Status":r["status"],"Audit ID":r["result"]["fingerprint"]} for r in history])
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Export complete audit log (JSON)",json.dumps(history,indent=2,default=str),file_name="vendorflow_audit_history.json",mime="application/json")
        pick = st.selectbox("Inspect a run",[r["run_id"] for r in history])
        selected_run = next(r for r in history if r["run_id"]==pick)
        st.json({"vendor":selected_run["vendor"],"status":selected_run["status"],"decision":selected_run["result"]["decision"],"issues":selected_run["result"]["issues"],"warnings":selected_run["result"]["warnings"],"workflow":selected_run["result"]["stages"]})
    else:
        st.info("No runs recorded yet. Complete a vendor review to populate the history.")

else:
    st.markdown('<div class="panel-title">Workflow design</div><div class="panel-desc">A transparent, rules-first review process with a human decision at the end.</div>',unsafe_allow_html=True)
    st.markdown("""
    <div class="panel">
      <div class="section-kicker">Process map</div>
      <div class="stage-row"><div class="stage-check">1</div><div><div class="stage-name">Intake</div><div class="stage-detail">Form or JSON input is normalised into a vendor record.</div></div></div>
      <div class="stage-row"><div class="stage-check">2</div><div><div class="stage-name">Completeness</div><div class="stage-detail">Required company, tax, contact, banking and document fields are checked.</div></div></div>
      <div class="stage-row"><div class="stage-check">3</div><div><div class="stage-name">Validation & consistency</div><div class="stage-detail">Format checks and cross-field comparisons identify errors or review flags.</div></div></div>
      <div class="stage-row"><div class="stage-check">4</div><div><div class="stage-name">Duplicate screening</div><div class="stage-detail">Tax ID hashes are compared against prior runs in this session and the demo signal.</div></div></div>
      <div class="stage-row"><div class="stage-check">5</div><div><div class="stage-name">Decision & communication</div><div class="stage-detail">The app generates a status, reason, audit ID and follow-up draft when needed.</div></div></div>
    </div>
    """,unsafe_allow_html=True)
    st.markdown("<br>",unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Decision policy</div>',unsafe_allow_html=True)
    p1,p2,p3=st.columns(3)
    with p1: st.markdown('<div class="metric-card"><div class="metric-label">READY FOR REVIEW</div><div class="metric-foot">All configured checks pass. Final approval stays with procurement.</div></div>',unsafe_allow_html=True)
    with p2: st.markdown('<div class="metric-card"><div class="metric-label">PENDING REVIEW</div><div class="metric-foot">Missing information, document gaps or risk flags need action.</div></div>',unsafe_allow_html=True)
    with p3: st.markdown('<div class="metric-card"><div class="metric-label">REJECTED</div><div class="metric-foot">A hard format validation failed; correct and resubmit.</div></div>',unsafe_allow_html=True)
    st.markdown("<br>",unsafe_allow_html=True)
    st.markdown('<div class="panel-title">Scope and limitations</div>',unsafe_allow_html=True)
    st.markdown('<div class="small-note">This is a candidate demonstration using synthetic data. Tax identifiers are format-checked only. Bank details, documents, sanctions and company legitimacy are not verified against external sources. Duplicate detection is limited to the current browser session and a demo flag. A production version would add secure document storage, OCR, verified registries, access control, encryption, retention policies and an approval queue.</div>',unsafe_allow_html=True)

# Footer
st.markdown("<br><hr>",unsafe_allow_html=True)
st.markdown('<div class="small-note" style="text-align:center">VENDORFLOW · AI-ASSISTED VENDOR REVIEW &nbsp; / &nbsp; DEMO BUILD 01</div>',unsafe_allow_html=True)
