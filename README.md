# PlacementReady — Smart Campus Career Ecosystem

> **Hackathon Track:** Campus & Industries: Building Smarter Ecosystems  
> **Live Deployment Target:** Streamlit Community Cloud (`app.py` + `requirements.txt`)

**PlacementReady** is an intelligent, transparent placement-readiness decision engine, AI/rule-based mock interview coach, and institutional Training & Placement Cell (TPO) analytics platform. It bridges the gap between campus academic preparation and real-world industry recruiter expectations—working 100% deterministically out of the box even with zero API keys, and seamlessly upgrading with **Gemini 2.5 Flash** (`google-genai`) when `GEMINI_API_KEY` is configured.

---

## 1. Selected Vertical
**Campus Environment — Career Development, Placement Preparation & Academic Analytics**

PlacementReady serves both sides of the campus-to-industry bridge:
- **Students:** Receive transparent, role-calibrated readiness scores, verified skill breakdowns, a personalized 14-day upskilling sprint, targeted mock interviews, and ATS resume bullet optimization.
- **Training & Placement Officers (TPOs):** Gain a department-wide institutional radar showing `% Interview Ready` per branch, top campus-wide skill bottlenecks, and data-driven workshop recommendations.

---

## 2. Identified Problem
1. **Opaque "Black-Box" ATS Rejections:** Students apply to campus drives without understanding why their resumes fail shortlisting—whether due to missing core skills, unverified project deployment proof, insufficient DSA practice, or CGPA cut-offs.
2. **Generic Preparation Roadmaps:** One-size-fits-all prep advice wastes final-year sprint time instead of targeting the exact skills missing for a student's chosen role (e.g., SDE vs. Data Analyst vs. AI/ML vs. Automation & Robotics).
3. **Lack of Actionable Institutional Visibility:** Campus Placement Cells often discover skill bottlenecks *after* Day-0 recruiters reject candidates, rather than running targeted bootcamps weeks ahead of campus drives.
4. **Fragile AI-Only Tools:** Pure LLM wrappers break during evaluation when API keys are absent or rate-limited and often hallucinate inconsistent scores.

---

## 3. Proposed Solution
PlacementReady introduces a **hybrid deterministic + AI architecture** across three integrated modules:

1. **Tab 1 — Student Readiness & Skill-Gap Analyzer:**
   - Parses PDF resumes (`pypdf` with robust guards for empty, encrypted, or scanned PDFs) or text input, plus a **1-click "Load Sample Student Profile"** toggle for instant testing.
   - Evaluates against 4 pre-loaded campus recruiter profiles (**SDE**, **Data/Business Analyst**, **AI/ML Engineer**, **Automation & Robotics Engineer**) OR any **Custom Pasted Job Description**.
   - Outputs interactive Plotly Bar & Radar benchmark charts, color-coded skill pills (**Verified Strengths**, **Missing Must-Have Skills**, **Recommended Bonus Skills**), and a downloadable **14-Day Action Plan**.
2. **Tab 2 — Mock Interview & Resume Bullet Optimizer:**
   - Allows students to select any target campus role directly (or sync with Tab 1's custom JD) and generates **3 targeted technical/behavioral interview questions** from a structured question bank (`STRUCTURED_INTERVIEW_BANK`).
   - Evaluates typed responses via a **transparent rule-based rubric** (**40% Keyword Relevance**, **35% Answer Completeness**, **25% Clarity & Structure**) displaying sub-scores, matched/missing concepts, actionable improvement suggestions, and a model benchmark answer.
   - Converts passive project descriptions into quantified, ATS-ready action-verb bullets.
   - Clearly reports `Local Rule-Based Engine (No External AI Connected)` by default, and upgrades to `gemini-2.5-flash` only when `GEMINI_API_KEY` is configured and reachable.
3. **Tab 3 — Campus Placement Cell Analytics (Institutional View):**
   - Clearly distinguishes **DEMO / SAMPLE DATA ACTIVE** (pre-loaded 25-student synthetic cohort across `CSE`, `IT`, `AI & DS`, `ECE`, `Mechatronics`) from **UPLOADED INSTITUTIONAL DATA ACTIVE** (any uploaded campus CSV).
   - Highlights `% Interview Ready` per department, top campus-wide skill bottlenecks, prioritized TPO workshop interventions, and CSV export.

---

## 4. Approach & Decision-Making Logic

### Transparent Weighted Scoring Formula
Every candidate is evaluated deterministically on a `0–100` scale using four industry-aligned pillars in `scoring_engine.py`:

$$\text{Readiness Score} = 0.45 \cdot S_{\text{skills}} + 0.25 \cdot S_{\text{proof}} + 0.15 \cdot S_{\text{dsa}} + 0.15 \cdot S_{\text{academic}}$$

| Pillar | Weight | Decision Logic |
| :--- | :---: | :--- |
| **Technical Skill Alignment ($S_{\text{skills}}$)** | **45%** | Boundary-safe regex matching (`(?<![A-Za-z0-9_+#.])alias(?![A-Za-z0-9_+#])`) across canonical skills & synonyms (e.g., `C++`, `Node.js`, `CI/CD`, `ROS2`). Weighted `80%` Must-Have Skills + `20%` Bonus Skills. |
| **Project Proof & Deployment ($S_{\text{proof}}$)** | **25%** | `60 pts` from deployed project count relative to role target + `40 pts` from verifiable evidence in resume text (`github.com`, `deployed`, `vercel`, `streamlit`, `docker`, `aws`, quantified `%`/`latency`/`users` metrics). |
| **DSA & Quantitative Aptitude ($S_{\text{dsa}}$)** | **15%** | $\min\left(100,\; \frac{\text{DSA Problems Solved}}{\text{Role DSA Benchmark}} \times 100\right)$ calibrated per role (`150` SDE, `120` AI/ML, `75` Analyst, `60` Robotics). |
| **Academic Eligibility ($S_{\text{academic}}$)** | **15%** | If $\text{CGPA} \ge \text{Cut-off}$: maps `[Cut-off, 10.0]` to `[75, 100]` (`Eligible`). If below cut-off: scaled below `60` and flagged as `Below Cut-off`. |

### Readiness Tier Classification
- **`>= 78` — Interview Ready:** Strong alignment with campus recruiter benchmarks; focus on mock polish.
- **`55 – 77` — Moderate Gap — 14-Day Sprint Needed:** Solid baseline with targeted skill or proof gaps solvable via a focused 2-week plan.
- **`< 55` — High Risk — Core Upskilling Required:** Foundational skill, deployment proof, or eligibility gaps requiring immediate intervention.

---

## 5. Technology Stack
- **Frontend & Web App Framework:** `streamlit` (multi-tab layout, custom CSS cards, session state synchronization, file upload/download)
- **Data Processing & Cohort Analytics:** `pandas`
- **Interactive Visualizations:** `plotly` (`go.Bar`, `go.Scatterpolar` radar charts)
- **Resume PDF Extraction:** `pypdf`
- **Generative AI Coach (Optional Enhancement):** `google-genai` (`gemini-2.5-flash`) with full deterministic fallback
- **Core Logic & Regex NLP:** Python standard library (`re`, `json`, `io`, `os`)

---

## 6. Working Methodology & Architecture

```text
+-------------------------------------------------------------------+
|                        app.py (Streamlit UI)                      |
|  Tab 1: Readiness Analyzer | Tab 2: Mock Coach | Tab 3: TPO View  |
+--------------+------------------------+---------------------------+
               |                        |
               v                        v
+------------------------------+  +---------------------------------+
|      scoring_engine.py       |  |         sample_data.py          |
| - Boundary-safe skill regex  |  | - 4 Campus Role JDs & cut-offs  |
| - Custom JD keyword parser   |  | - 3 Realistic Student Profiles  |
| - 45/25/15/15 weighted score |  | - Weak resume bullets           |
| - 14-day sprint generator    |  | - 25-student multi-dept cohort  |
| - Gemini 2.5 + Rule fallback |  +---------------------------------+
| - Cohort & TPO recommender   |
+------------------------------+
```

1. **Input Ingestion:** Accepts PDF resumes (`pypdf`), raw resume text, 1-click sample student profiles, or batch CSV files.
2. **Target Calibration:** Loads structured recruiter role benchmarks or dynamically parses custom pasted JDs (detecting core vs. preferred skills and CGPA requirements).
3. **Deterministic Scoring & Roadmap:** Computes sub-scores, overall verdict, skill pills, and generates a 14-day execution schedule downloadable as Markdown.
4. **Adaptive Coaching:** Shares Tab 1's missing skills via `st.session_state` into Tab 2 so mock questions and ATS bullet rewrites directly target the student's actual bottlenecks.
5. **Institutional Aggregation:** Evaluates every student row in Tab 3 through the exact same `evaluate_readiness()` engine to guarantee student-level and campus-level consistency.

---

## 7. Assumptions & Limitations
- **Keyword & Synonym Boundary Matching:** Skill extraction relies on curated canonical skill patterns and regex word boundaries; highly unconventional abbreviations or image-only scanned PDFs without OCR text layers require pasting plain text.
- **Self-Reported Quantitative Inputs:** CGPA, DSA problem count, and deployed project count are self-reported via UI controls or batch CSVs (cross-checked on projects via resume URL/deployment keyword verification).
- **Synthetic Institutional Dataset:** The default 25-student cohort in Tab 3 is synthetic for demonstration purposes; TPOs can upload real anonymized institutional CSVs using the downloadable template schema.
- **Offline Fallback vs. Live LLM:** Without `GEMINI_API_KEY`, Tab 2 uses a deterministic skill-bank and rubric evaluator so 100% of workflows stay functional, though live Gemini responses provide broader open-ended conversational variety.

---

## 8. Local Setup & Deployment Instructions

### Run Locally
```bash
# 1. Clone the repository (main branch)
git clone https://github.com/mithilpagar24-ops/placement-ready-2026.git
cd placement-ready-2026

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Set Gemini API Key for live LLM coaching
# Windows PowerShell: $env:GEMINI_API_KEY="your_api_key_here"
# macOS / Linux: export GEMINI_API_KEY="your_api_key_here"

# 5. Launch the app
streamlit run app.py
```

### Deploy on Streamlit Community Cloud (`share.streamlit.io`)
1. Push your `main` branch to GitHub (verify `.venv/` and secrets are excluded by `.gitignore`).
2. Go to [share.streamlit.io](https://share.streamlit.io/) -> **New app**.
3. Select repository `mithilpagar24-ops/placement-ready-2026`, branch `main`, and main file path `app.py`.
4. *(Optional)* In **App Settings -> Secrets**, add:
   ```toml
   GEMINI_API_KEY = "your_gemini_api_key"
   ```
5. Click **Deploy**. The app runs immediately with or without an API key.

---

## 9. Testing & Quality Assurance

Run the automated `pytest` unit test suite locally from the repository root:

```bash
pytest -v
```

### Covered Unit & Edge-Case Scenarios (`tests/test_scoring_engine.py`)
- **High-Readiness Profile Scoring:** Validates that strong student profiles score in `[0, 100]`, reach the `Interview Ready (>= 78)` tier, pass academic eligibility, and generate complete 14-day roadmaps and assessment-driven recommendations.
- **Empty & Minimal Skill Profiles:** Tests empty strings, whitespace, `None`-normalized inputs, minimal resumes, and zero-skill benchmarks to confirm graceful handling with zero `ZeroDivisionError`, `KeyError`, or `TypeError`.
- **Boundary & Clamping Validation:** Ensures extreme CGPA, DSA, and project inputs clamp strictly within `0–100`, regex boundary matching avoids false positives (e.g., `Java` vs. `JavaScript`, `C++`, `Node.js`, `CI/CD`), custom JD parsing handles empty/structured inputs, and malformed cohort CSV rows are sanitized safely.
- **Sample Dataset Integrity:** Verifies `ROLE_PROFILES`, `SAMPLE_STUDENT_PROFILES`, `STRUCTURED_INTERVIEW_BANK`, and `get_synthetic_cohort_records()` load all required columns, roles, and non-empty rows.
- **Deterministic Offline Fallback:** Confirms mock interview generation, transparent rule-based rubric scoring (Keyword Relevance, Completeness, Clarity), and ATS bullet rewriting operate deterministically without `GEMINI_API_KEY` and never claim an external AI model is connected when none is present.

### Accessibility (WCAG AA & Screen-Reader Support)
- **Descriptive Widget Labels & Tooltips:** Every interactive Streamlit widget includes a clear non-empty label and contextual `help` tooltip.
- **Semantic Landmarks & Live Regions:** Custom HTML hero banner, KPI cards, skill pill lists, and interview feedback panels use `role="banner"`, `role="region"`, `role="list"` / `role="listitem"`, and `aria-live="polite"`.
- **WCAG AA Color Contrast:** Custom CSS surfaces enforce explicit dark-on-light text colors and darkened gradient stops (`>= 4.5:1` contrast ratio).
- **Accessible Charts & Text Summaries:** All Plotly figures include explicit `title`, `xaxis_title`, and `yaxis_title` labels paired with concise `st.caption` screen-reader summaries beneath metrics and charts.
