import streamlit as st
from pypdf import PdfReader
from google import genai

# Page configuration
st.set_page_config(page_title="B2B RFP & Bid Execution Copilot", page_icon="📄", layout="wide")

st.title("📄 AI-Powered B2B RFP & Bid Execution Copilot")
st.caption("Upload an RFP/Tender PDF to generate a Go/No-Go Scorecard, Payout & EMD Summary, Risk Flags, and Execution Checklist.")

# Sidebar info
with st.sidebar:
    st.header("About This Copilot (v1.0)")
    st.markdown(
        "- **Target:** Enterprise Bid Managers & B2B Sales Teams\n"
        "- **Guardrails:** Cites exact page/clause numbers; flags missing data as *Not mentioned in Tender*.\n"
        "- **Disclaimer:** Surfaces commercial risks for human legal review—not legal advice."
    )

# Inputs
uploaded_file = st.file_uploader("1. Upload Tender / RFP Document (Text-Selectable PDF)", type=["pdf"])
manager_comments = st.text_area(
    "2. Manager's Context & Comments (Optional)",
    placeholder="e.g., Check if our 3-year past experience in banking security qualifies, or flag any penalty above 10%."
)

def extract_text_with_pages(pdf_file):
    reader = PdfReader(pdf_file)
    full_text = []
    for idx, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            full_text.append(f"--- PAGE {idx} ---\n{text}")
    return "\n\n".join(full_text), len(reader.pages)

if st.button("Analyze Tender", type="primary", disabled=not uploaded_file):
    with st.spinner("Reading PDF and running bid analysis..."):
        try:
            tender_text, total_pages = extract_text_with_pages(uploaded_file)

            # Edge case check: Scanned / image-only PDF
            if len(tender_text.strip()) < 100:
                st.error(
                    "⚠️ Very little selectable text was found in this PDF. "
                    "It appears to be a scanned image PDF. v1.0 supports text-selectable PDFs (OCR is planned for v2.0)."
                )
                st.stop()

            # Initialize Gemini client securely from Streamlit Secrets
            client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

            prompt = f"""
You are a senior B2B Bid Manager and Enterprise Strategy Analyst specializing in Indian PSU and corporate tenders.
Analyze the uploaded tender text below and produce a structured, executive-ready bid screening report.

STRICT GUARDRAILS:
1. Cite the exact Page Number (from the '--- PAGE X ---' markers) and Clause/Section number for every extracted figure, deadline, or requirement.
2. If any requested detail is not present in the document, explicitly write "Not mentioned in Tender". NEVER guess or fabricate numbers.
3. For legal/liability clauses, extract them verbatim and flag commercial risk for human legal review—do not give binding legal advice.

MANAGER'S COMMENTS / FOCUS AREAS TO VALIDATE:
{manager_comments if manager_comments.strip() else "None provided."}

OUTPUT FORMAT (Use clean Markdown):

## 1. Go / No-Go Scorecard
Provide a Markdown table scoring each dimension from 1 to 10 with a 1-line rationale and page citation:
- **Ease of Application** (eligibility fit & documentation burden)
- **Revenue Potential** (contract value & commercial attractiveness)
- **Ease of Payment** (payment terms, milestone structure, EMD/BG lock-in)
- **Legal & Financial Liability** (penalties, LD clauses, non-fulfillment exposure)

**Final Verdict:** [GO / CONDITIONAL GO / NO-GO] — followed by a crisp 2-sentence executive rationale.

## 2. Payout & EMD Summary
- **Total Contract Budget / Estimated Value:**
- **EMD Amount & Lock-in Terms:**
- **Bank Guarantee (BG) / Performance Security:**
- **Milestone-wise Payouts & Timelines:**
- **Net Deductions / Retention Money:**

## 3. Manager's Comments Validation
Address each point raised in the Manager's Comments directly against the tender facts with page citations (skip if none provided).

## 4. Commercial & Legal Risk Flags
Bullet list of high-risk clauses (Liquidated Damages, unilateral termination, indemnity caps, arbitration jurisdiction) with verbatim quotes and page/clause citations.

## 5. Project Execution & Compliance Checklist
Structured markdown checklist (`- [ ]`) covering:
- Mandatory Statutory & General Documents (financials, registrations, ISO/certifications)
- Proof of Work / Eligibility Documents
- Technical Requirements & Whether Alterations/Deviations Are Permitted
- Key Submission Deadlines & SLA Milestones

TENDER TEXT ({total_pages} pages):
{tender_text}
"""

            response = client.models.generate_content(
                models_to_try = ["gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.5-flash-lite"]
            response = None
            for model_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                    )
                    break
                except Exception as model_err:
                    if "503" in str(model_err) or "UNAVAILABLE" in str(model_err):
                        continue
                    raise model_err
            if response is None:
                raise RuntimeError("All free-tier models are currently busy. Please wait 30 seconds and try again.")
            )

            report = response.text
            st.success(f"Analysis complete ({total_pages} pages scanned).")
            st.markdown(report)

            # Downloadable export
            st.download_button(
                label="⬇️ Download Bid Report & Checklist (.md)",
                data=report,
                file_name=f"Bid_Analysis_{uploaded_file.name.replace('.pdf', '')}.md",
                mime="text/markdown",
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")
