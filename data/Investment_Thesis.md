# Horizon Ventures — Investment Thesis & Screening Criteria
## Document Version: 3.2 | Updated: January 2026
## Classification: Internal — For RAG Integration Only

---

## 1. FUND OVERVIEW

Horizon Ventures is a Stage B/C growth equity fund focused exclusively on B2B SaaS and AI infrastructure companies operating in emerging markets (India, Southeast Asia, MENA).

- **Fund Size:** $85 Million (Fund III)
- **Target Portfolio Companies:** 12–15
- **Typical Check Size:** $3M – $8M per investment
- **Fund Lead Partners:** Vikram Nair (Managing Partner), Dr. Asha Patel (Tech Partner)

---

## 2. MANDATORY INCLUSION CRITERIA (ALL MUST BE MET — HARD FILTERS)

A startup that fails ANY single criterion below is **automatically disqualified**, regardless of other merits.

| # | Criterion | Minimum Required |
|---|-----------|-----------------|
| F1 | Annual Recurring Revenue (ARR) | **> $1,000,000 (USD 1 Million)** |
| F2 | Revenue Growth YoY | **> 40%** |
| F3 | Primary Market | **B2B only** (No B2C, No D2C) |
| F4 | Industry Sector | **SaaS, AI/ML, Data Infrastructure, FinTech B2B** |
| F5 | Tech Stack | **Must be Python, Go, Rust, or TypeScript backend** |
| F6 | Data Residency Compliance | **ISO 27001 or SOC2 Type II certified** |
| F7 | Server/Infrastructure Costs | **Must be < 20% of total revenue** |
| F8 | Founding Team | **At least 1 founder must have prior technical co-founding experience** |

---

## 3. STRONG PREFERENCE CRITERIA (ADD CONVICTION SCORE)

These are not dealbreakers but add weight to investment conviction:

- **RAG/LLM Infrastructure:** Products built on proprietary RAG pipelines score +2 conviction points.
- **Enterprise Contracts:** ≥ 5 paying enterprise clients (not pilots) score +2 points.
- **IP Moat:** Filed patents or proprietary datasets score +1 point.
- **Geographic Expansion:** Already operating in 2+ countries scores +1 point.
- **Profitability Path:** Clear path to EBITDA positive within 24 months scores +2 points.

**Conviction Scale:** 0–5 (Low), 6–8 (Pass), 9–12 (Strong Conviction), 13+ (Lead Investment)

---

## 4. AUTOMATIC DISQUALIFICATION CLAUSES

The following will result in immediate rejection, regardless of financials:

- **D1:** Any company with primary revenue from crypto, NFTs, gambling, or adult content.
- **D2:** Companies with **pending litigation** from enterprise clients exceeding $500,000 in damages.
- **D3:** Founders with prior **fraud convictions** or SEC/SEBI enforcement actions.
- **D4:** Any company claiming AI capabilities without a verifiable, reproducible technical benchmark.
- **D5:** Cash burn rate exceeding 3x ARR (i.e., spending $3M+ to generate $1M ARR).

---

## 5. DUE DILIGENCE DOCUMENT CHECKLIST

For each startup, the AI system must extract and validate the following from their data room:

1. **Revenue Figures:** Confirm ARR from CSV financials. Cross-reference with pitch deck claims.
   - **RED FLAG:** Any discrepancy > 10% between pitch deck claimed revenue and CSV actuals must be flagged as a CONTRADICTION.
2. **Tech Stack:** Confirm from Architecture.md or equivalent document.
3. **Customer Count:** Extract number of paying enterprise customers.
4. **IP / Patent Status:** Check if any patents or proprietary tech is mentioned.
5. **Burn Rate:** Calculate monthly expense total from CSV. Flag if burn > (ARR / 4) per quarter.
6. **Compliance Certificates:** Confirm ISO 27001 / SOC2 evidence.

---

## 6. REQUIRED OUTPUT FORMAT

The AI system must produce a **5-section Markdown briefing** for each startup analyzed:

```
### [STARTUP NAME] — Investment Screening Brief
**Verdict:** [PASS / FAIL / NEEDS_REVIEW]
**Conviction Score:** [X/13]

**Section 1: Hard Filter Compliance**
[Table showing each F1-F8 criterion and PASS/FAIL for this startup]

**Section 2: Revenue Verification**
[Claimed ARR vs. Calculated ARR from CSV. Flag contradictions.]

**Section 3: Tech & Compliance Check**
[Tech stack, certifications, IP status]

**Section 4: Conviction Score Breakdown**
[Which preference criteria were met, with scores]

**Section 5: Critical Flags & Recommendations**
[Any RED FLAGS, contradictions, or missing data. Clear recommendation.]
```

---

*Horizon Ventures | Strictly Confidential | Not for distribution outside fund operations*
