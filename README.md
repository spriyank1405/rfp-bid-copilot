# 📄 AI-Powered B2B RFP & Bid Execution Copilot

An AI-assisted bid screening tool that helps enterprise sales teams, bid managers, and SMBs evaluate complex Indian PSU and corporate tenders in under 3 minutes—down from 3–5 hours of manual review.

🚀 **Live Demo:** [Try the Copilot on Streamlit]([YOUR_STREAMLIT_APP_URL])  
📋 **Product Requirements Document (PRD):** [Read the Full PRD]([YOUR_PRD_LINK])  
🎥 **2-Minute Walkthrough:** [Watch Loom Demo]([YOUR_LOOM_LINK])

---

## 🎯 Problem Statement
Enterprise B2B and infrastructure teams spend 3–5 hours manually parsing 50–150+ page tender documents just to decide whether to bid. Teams must extract Earnest Money Deposit (EMD) and Bank Guarantee (BG) lock-in terms, verify proof-of-work eligibility, check technical deviations, and spot hidden Liquidated Damages (LD) clauses.

Built from 3.5+ years of firsthand experience managing PSU and banking tenders (RBI, SBI, HSVP, HDFC, Axis Bank), this copilot automates first-pass bid qualification with strict anti-hallucination guardrails.

---

## ✨ Key Features (v1.0 MVP)
* **4-Dimension Go / No-Go Scorecard:** Scores tenders (1–10) across *Ease of Application*, *Revenue Potential*, *Ease of Payment*, and *Legal & Financial Liability* with a final **Go / Conditional Go / No-Go** verdict.
* **Payout & EMD Summary:** Extracts contract budget, EMD/BG amounts, lock-in durations, milestone payout schedules, and retention/deduction clauses.
* **Manager's Context Validation:** Lets bid managers enter specific assumptions or constraints (e.g., past experience thresholds or penalty caps) and validates them directly against the tender text.
* **Commercial & Legal Risk Flags:** Extracts high-risk clauses (Liquidated Damages, unilateral termination, indemnity, arbitration) verbatim for human legal review.
* **Downloadable Execution Checklist:** Generates a structured compliance and submission checklist exportable as a `.md` report.

---

## 🛡️ AI Guardrails & Reliability
* **Exact Source Traceability:** Extracts page-by-page markers so every figure, deadline, and clause cites its exact page and section number.
* **Anti-Hallucination Rule:** Explicitly flags missing data as *"Not mentioned in Tender"* rather than fabricating numbers.
* **Multi-Model Fallback:** Automatically cycles through Gemini free-tier models (`gemini-4-hydrogen` → `gemini-3.8-flash` → `gemini-3.5-flash-lite`) to handle traffic spikes without downtime.
* **Edge-Case Detection:** Detects scanned/image-only PDFs and alerts the user instead of generating empty outputs.

---

## 🛠️ Tech Stack
* **Frontend & Hosting:** Python, Streamlit, Streamlit Community Cloud
* **Document Parsing:** `pypdf` (page-indexed text extraction)
* **LLM Engine:** Google Gemini API (`google-genai` SDK) with server-side encrypted Secrets

---

## 🗺️ Roadmap (v2.0)
- [ ] OCR pipeline for scanned image-only government tenders & CAD/floor-plan parsing
- [ ] Expense & overhead estimator (stamp duty, admin overheads)
- [ ] Legal Compliance RAG module benchmarking clauses against Indian commercial statutes (Indian Contract Act, Arbitration & Conciliation Act, etc.)

---

## 👤 Author
**Priyank Kumar Singh** — MBA Candidate, IIT Kanpur | Ex-Schindler India, Ex-Godrej & Boyce  
[LinkedIn]([YOUR_LINKEDIN_URL]) • [Email](mailto:priyankks26@iitk.ac.in)
