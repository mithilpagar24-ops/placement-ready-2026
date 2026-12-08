"""PlacementReady — Smart Campus Career Ecosystem & Placement Readiness Platform."""

from __future__ import annotations

import io
import os
from typing import Any, Dict, List, Optional

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from pypdf import PdfReader

from sample_data import (
    ROLE_PROFILES,
    SAMPLE_STUDENT_PROFILES,
    SAMPLE_WEAK_BULLETS,
    get_synthetic_cohort_records,
)
from scoring_engine import (
    build_assessment_recommendations,
    evaluate_cohort_dataframe,
    evaluate_interview_answer,
    evaluate_readiness,
    extract_custom_jd_requirements,
    generate_14_day_roadmap,
    generate_interview_questions,
    recommend_tpo_interventions,
    rewrite_resume_bullet,
    roadmap_to_markdown,
)

st.set_page_config(
    page_title="PlacementReady | Smart Campus Career Ecosystem",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CUSTOM_CSS = """
<style>
    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 2.5rem;
        max-width: 1280px;
    }
    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #0369a1 100%);
        padding: 1.5rem 1.8rem;
        border-radius: 14px;
        color: #ffffff;
        margin-bottom: 1.2rem;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.14);
    }
    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .hero-subtitle {
        font-size: 0.98rem;
        color: #e0f2fe;
        margin-top: 0.35rem;
        margin-bottom: 0;
    }
    .kpi-card {
        background: #ffffff;
        color: #0f172a;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1rem 1.1rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        height: 100%;
    }
    .kpi-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #475569;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    .kpi-value {
        font-size: 1.65rem;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.15;
    }
    .kpi-sub {
        font-size: 0.82rem;
        color: #475569;
        margin-top: 0.25rem;
    }
    .badge-ready {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        background: #dcfce7;
        color: #166534;
        font-weight: 700;
        font-size: 0.82rem;
    }
    .badge-moderate {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        background: #fef3c7;
        color: #92400e;
        font-weight: 700;
        font-size: 0.82rem;
    }
    .badge-risk {
        display: inline-block;
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        background: #fee2e2;
        color: #991b1b;
        font-weight: 700;
        font-size: 0.82rem;
    }
    .skill-pill {
        display: inline-block;
        padding: 0.28rem 0.7rem;
        margin: 0.2rem 0.25rem 0.2rem 0;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .pill-green {
        background: #dcfce7;
        color: #166534;
        border: 1px solid #bbf7d0;
    }
    .pill-red {
        background: #fee2e2;
        color: #991b1b;
        border: 1px solid #fecaca;
    }
    .pill-amber {
        background: #fef3c7;
        color: #92400e;
        border: 1px solid #fde68a;
    }
    .pill-blue {
        background: #dbeafe;
        color: #1e40af;
        border: 1px solid #bfdbfe;
    }
    .feedback-box {
        background: #f8fafc;
        color: #0f172a;
        border-left: 4px solid #1d4ed8;
        padding: 0.9rem 1.1rem;
        border-radius: 8px;
        margin-top: 0.6rem;
    }
    .section-card {
        background: #ffffff;
        color: #0f172a;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
    }
</style>
"""


def get_gemini_api_key() -> Optional[str]:
    """Safely retrieve GEMINI_API_KEY from environment or Streamlit secrets without failing."""
    env_key = os.getenv("GEMINI_API_KEY", "").strip()
    if env_key:
        return env_key
    try:
        if "GEMINI_API_KEY" in st.secrets:
            secret_val = str(st.secrets["GEMINI_API_KEY"]).strip()
            return secret_val if secret_val else None
    except Exception:
        pass
    return None


def extract_pdf_text(uploaded_file: Any) -> tuple[str, Optional[str]]:
    """Extract text safely from an uploaded PDF file; returns (text, error_or_warning)."""
    try:
        raw_bytes = uploaded_file.read()
        if not raw_bytes:
            return "", "The uploaded PDF file is empty. Please upload a valid resume PDF or paste your resume text."
        reader = PdfReader(io.BytesIO(raw_bytes))
        if getattr(reader, "is_encrypted", False):
            try:
                reader.decrypt("")
            except Exception:
                return "", "This PDF is password-protected. Please upload an unlocked PDF or paste your resume text below."
        pages_text = []
        for page in reader.pages:
            page_txt = page.extract_text() or ""
            if page_txt.strip():
                pages_text.append(page_txt.strip())
        combined = "\n".join(pages_text).strip()
        if not combined:
            return (
                "",
                "No selectable text was found in this PDF (it appears to be a scanned image PDF). "
                "Please paste your resume text directly or toggle 'Load Sample Student Profile'.",
            )
        return combined, None
    except Exception:
        return (
            "",
            "Could not parse this PDF file (the file may be corrupted or non-standard). "
            "Please paste your resume text below to continue.",
        )


def render_skill_pills(
    skills: List[str],
    css_class: str,
    empty_msg: str,
    list_label: str = "Skill list",
) -> None:
    if not skills:
        st.caption(empty_msg)
        return
    html_pills = "".join(f'<span class="skill-pill {css_class}" role="listitem">{s}</span>' for s in skills)
    st.markdown(f'<div role="list" aria-label="{list_label}">{html_pills}</div>', unsafe_allow_html=True)


def build_bar_comparison_chart(subscores: Dict[str, float], benchmarks: Dict[str, int]) -> go.Figure:
    categories = list(subscores.keys())
    student_vals = [subscores[c] for c in categories]
    target_vals = [benchmarks.get(c, 80) for c in categories]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            y=categories,
            x=student_vals,
            name="Your Score",
            orientation="h",
            marker_color="#2563eb",
            text=[f"{v:.0f}%" for v in student_vals],
            textposition="auto",
        )
    )
    fig.add_trace(
        go.Bar(
            y=categories,
            x=target_vals,
            name="Recruiter Benchmark",
            orientation="h",
            marker_color="#cbd5e1",
            text=[f"{v}%" for v in target_vals],
            textposition="auto",
        )
    )
    fig.update_layout(
        title="Weighted Dimension Comparison vs. Recruiter Benchmark",
        barmode="group",
        xaxis_title="Score (0–100)",
        yaxis_title="Evaluation Dimension",
        xaxis=dict(range=[0, 108]),
        yaxis=dict(autorange="reversed"),
        height=340,
        margin=dict(l=10, r=15, t=42, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def build_radar_chart(subscores: Dict[str, float], benchmarks: Dict[str, int]) -> go.Figure:
    categories = list(subscores.keys())
    student_vals = [subscores[c] for c in categories]
    target_vals = [benchmarks.get(c, 80) for c in categories]

    # Close the radar loop
    cats_closed = categories + [categories[0]]
    student_closed = student_vals + [student_vals[0]]
    target_closed = target_vals + [target_vals[0]]

    fig = go.Figure()
    fig.add_trace(
        go.Scatterpolar(
            r=target_closed,
            theta=cats_closed,
            fill="toself",
            name="Recruiter Target",
            line=dict(color="#64748b", dash="dash"),
            fillcolor="rgba(148, 163, 184, 0.18)",
        )
    )
    fig.add_trace(
        go.Scatterpolar(
            r=student_closed,
            theta=cats_closed,
            fill="toself",
            name="Student Profile",
            line=dict(color="#0284c7", width=2.5),
            fillcolor="rgba(2, 132, 199, 0.25)",
        )
    )
    fig.update_layout(
        title="Readiness Radar vs. Campus Target",
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        height=340,
        margin=dict(l=35, r=35, t=42, b=25),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig


def init_session_state() -> None:
    default_profile_name = list(SAMPLE_STUDENT_PROFILES.keys())[0]
    default_profile = SAMPLE_STUDENT_PROFILES[default_profile_name]

    defaults = {
        "use_sample_profile": True,
        "selected_sample_name": default_profile_name,
        "target_mode": default_profile["target_role"],
        "custom_jd_text": "",
        "cgpa_input": float(default_profile["cgpa"]),
        "dsa_input": int(default_profile["dsa_solved"]),
        "projects_input": int(default_profile["deployed_projects"]),
        "resume_text_input": default_profile["resume_text"],
        "latest_eval": None,
        "latest_role_key": default_profile["target_role"],
        "latest_role_title": ROLE_PROFILES[default_profile["target_role"]]["title"],
        "mock_role_choice": default_profile["target_role"],
        "interview_questions": None,
        "interview_engine_label": "",
        "interview_context_sig": "",
        "interview_seed": 0,
        "interview_feedback": {},
        "rewritten_bullets": None,
        "bullet_engine_label": "",
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def apply_sample_profile(profile_name: str) -> None:
    profile = SAMPLE_STUDENT_PROFILES[profile_name]
    st.session_state["target_mode"] = profile["target_role"]
    st.session_state["cgpa_input"] = float(profile["cgpa"])
    st.session_state["dsa_input"] = int(profile["dsa_solved"])
    st.session_state["projects_input"] = int(profile["deployed_projects"])
    st.session_state["resume_text_input"] = profile["resume_text"]


def render_tab1_readiness(api_key: Optional[str]) -> None:
    st.subheader("Student Readiness & Skill-Gap Analyzer")

    # Top Sample Toggle & Mode Selection
    ctrl_col1, ctrl_col2 = st.columns([1.2, 2.2])
    with ctrl_col1:
        use_sample = st.toggle(
            "Load Sample Student Profile",
            value=st.session_state["use_sample_profile"],
            help="Toggle ON for 1-click realistic student evaluation; toggle OFF to enter or upload your own resume.",
        )
        if use_sample != st.session_state["use_sample_profile"]:
            st.session_state["use_sample_profile"] = use_sample
            if use_sample:
                apply_sample_profile(st.session_state["selected_sample_name"])
            else:
                st.session_state["resume_text_input"] = ""
            st.rerun()

    with ctrl_col2:
        if st.session_state["use_sample_profile"]:
            sample_names = list(SAMPLE_STUDENT_PROFILES.keys())
            chosen_sample = st.selectbox(
                "Select Demo Student Profile",
                options=sample_names,
                index=sample_names.index(st.session_state["selected_sample_name"]),
                help="Choose a pre-loaded student persona to auto-fill role, CGPA, DSA, projects, and resume text.",
            )
            if chosen_sample != st.session_state["selected_sample_name"]:
                st.session_state["selected_sample_name"] = chosen_sample
                apply_sample_profile(chosen_sample)
                st.rerun()

    # Input Deck
    input_left, input_right = st.columns([1.15, 1.35], gap="large")

    with input_left:
        role_options = list(ROLE_PROFILES.keys()) + ["Custom Job Description"]
        current_mode = st.session_state["target_mode"]
        mode_idx = role_options.index(current_mode) if current_mode in role_options else 0
        target_mode = st.selectbox(
            "Target Campus Role / JD Mode",
            options=role_options,
            index=mode_idx,
            help="Select a benchmark campus role or switch to Custom Job Description to paste any recruiter JD.",
        )
        st.session_state["target_mode"] = target_mode

        if target_mode == "Custom Job Description":
            custom_jd = st.text_area(
                "Paste Recruiter Job Description",
                value=st.session_state["custom_jd_text"],
                height=145,
                placeholder="Paste any company JD here (required skills, CGPA cutoff, preferred tech stack)...",
                help="Paste any recruiter JD to dynamically extract must-have skills, bonus skills, and CGPA cut-offs.",
            )
            st.session_state["custom_jd_text"] = custom_jd
            role_profile = extract_custom_jd_requirements(custom_jd)
            if not custom_jd.strip():
                st.info("Paste a recruiter JD above to dynamically extract must-have skills and eligibility cutoffs.")
        else:
            role_profile = ROLE_PROFILES[target_mode]
            with st.expander(f"View Campus Recruiter Benchmark: {role_profile['title']}", expanded=False):
                st.caption(role_profile["company_archetype"])
                st.text(role_profile["jd_text"])

        m1, m2, m3 = st.columns(3)
        with m1:
            cgpa = st.slider(
                "Current CGPA",
                min_value=0.0,
                max_value=10.0,
                step=0.1,
                value=float(st.session_state["cgpa_input"]),
                help="Enter your cumulative GPA on a 0.0 to 10.0 scale for eligibility cut-off checks.",
            )
            st.session_state["cgpa_input"] = cgpa
        with m2:
            dsa_solved = st.number_input(
                "DSA / Aptitude Solved",
                min_value=0,
                max_value=2000,
                step=5,
                value=int(st.session_state["dsa_input"]),
                help="Total Data Structures, Algorithms, or quantitative aptitude problems solved.",
            )
            st.session_state["dsa_input"] = int(dsa_solved)
        with m3:
            deployed_projects = st.number_input(
                "Deployed Projects",
                min_value=0,
                max_value=30,
                step=1,
                value=int(st.session_state["projects_input"]),
                help="Number of projects with live demos, GitHub repositories, or hardware prototypes.",
            )
            st.session_state["projects_input"] = int(deployed_projects)

    with input_right:
        uploaded_pdf = st.file_uploader(
            "Upload Resume PDF (optional — overrides text box when uploaded)",
            type=["pdf"],
            help="Supports text-based PDF resumes via pypdf.",
        )
        pdf_extracted = ""
        if uploaded_pdf is not None:
            pdf_extracted, pdf_err = extract_pdf_text(uploaded_pdf)
            if pdf_err:
                st.warning(pdf_err)
            else:
                st.success(f"Extracted {len(pdf_extracted.split())} words from `{uploaded_pdf.name}`.")

        resume_text = st.text_area(
            "Resume Content (Editable)",
            value=pdf_extracted if pdf_extracted else st.session_state["resume_text_input"],
            height=235,
            placeholder="Paste your resume text (skills, projects, GitHub/live deployment links, achievements)...",
            help="Paste or edit resume text directly; uploading a PDF above overrides this field.",
        )
        if not pdf_extracted:
            st.session_state["resume_text_input"] = resume_text

    # Handle empty resume or empty custom JD gracefully
    effective_resume = (pdf_extracted or resume_text or "").strip()
    if target_mode == "Custom Job Description" and not st.session_state["custom_jd_text"].strip():
        st.warning("Custom Job Description mode is active. Paste a Job Description on the left to evaluate alignment.")
        return

    if not effective_resume:
        st.info(
            "Upload a resume PDF, paste your resume text, or switch ON **Load Sample Student Profile** above "
            "to compute your weighted Placement Readiness Score."
        )
        return

    # Run Deterministic Evaluation
    evaluation = evaluate_readiness(
        resume_text=effective_resume,
        cgpa=cgpa,
        dsa_solved=int(dsa_solved),
        deployed_projects=int(deployed_projects),
        role_profile=role_profile,
    )
    st.session_state["latest_eval"] = evaluation
    st.session_state["latest_role_key"] = target_mode
    st.session_state["latest_role_title"] = role_profile["title"]

    st.divider()

    # Top KPI Cards
    badge_class = {
        "ready": "badge-ready",
        "moderate": "badge-moderate",
        "risk": "badge-risk",
    }[evaluation["verdict_tier"]]

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""
            <section class="kpi-card" role="region" aria-label="Placement Readiness Score">
                <div class="kpi-label">Placement Readiness Score</div>
                <div class="kpi-value">{evaluation['total_score']} <span style="font-size:1rem;color:#475569;">/ 100</span></div>
                <div class="kpi-sub">Weighted 45 / 25 / 15 / 15 model</div>
            </section>
            """,
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""
            <section class="kpi-card" role="region" aria-label="Readiness Verdict">
                <div class="kpi-label">Readiness Verdict</div>
                <div style="margin-top:0.3rem;"><span class="{badge_class}">{evaluation['verdict']}</span></div>
                <div class="kpi-sub" style="margin-top:0.45rem;">{evaluation['verdict_note'][:78]}...</div>
            </section>
            """,
            unsafe_allow_html=True,
        )
    with k3:
        gap_count = len(evaluation["missing_must"])
        gap_color = "#166534" if gap_count == 0 else ("#92400e" if gap_count <= 2 else "#991b1b")
        st.markdown(
            f"""
            <section class="kpi-card" role="region" aria-label="Critical Skill Gaps">
                <div class="kpi-label">Critical Skill Gaps</div>
                <div class="kpi-value" style="color:{gap_color};">{gap_count}</div>
                <div class="kpi-sub">{len(evaluation['matched_must'])} of {len(evaluation['matched_must']) + gap_count} must-have skills verified</div>
            </section>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        elig_color = "#166534" if evaluation["eligible"] else "#991b1b"
        st.markdown(
            f"""
            <section class="kpi-card" role="region" aria-label="Eligibility Status">
                <div class="kpi-label">Eligibility Status</div>
                <div class="kpi-value" style="font-size:1.25rem;color:{elig_color};margin-top:0.2rem;">
                    {"Eligible" if evaluation["eligible"] else "Below Cut-off"}
                </div>
                <div class="kpi-sub">{evaluation['eligibility_label']}</div>
            </section>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    # Visual Analytics: Bar + Radar Charts
    chart_c1, chart_c2 = st.columns(2)
    with chart_c1:
        st.plotly_chart(
            build_bar_comparison_chart(evaluation["subscores"], role_profile["benchmarks"]),
            use_container_width=True,
        )
    with chart_c2:
        st.plotly_chart(
            build_radar_chart(evaluation["subscores"], role_profile["benchmarks"]),
            use_container_width=True,
        )

    sub_summary = " | ".join(
        f"{dim}: {val:.0f}% (Target {role_profile['benchmarks'].get(dim, 80)}%)"
        for dim, val in evaluation["subscores"].items()
    )
    st.caption(f"Accessible Chart Summary — {sub_summary}")

    # Color-coded Skill Breakdown
    st.markdown("### Skill & Evidence Breakdown")
    sk1, sk2, sk3 = st.columns(3)
    with sk1:
        st.markdown("**Verified Strengths**")
        verified = evaluation["matched_must"] + [f"{s} (Bonus)" for s in evaluation["matched_bonus"]]
        render_skill_pills(
            verified,
            "pill-green",
            "No target skills matched yet—add core skills to your resume.",
            list_label="Verified Strengths",
        )
    with sk2:
        st.markdown("**Missing Must-Have Skills**")
        render_skill_pills(
            evaluation["missing_must"],
            "pill-red",
            "Zero critical gaps! All must-have skills verified.",
            list_label="Missing Must-Have Skills",
        )
    with sk3:
        st.markdown("**Recommended Bonus Skills**")
        render_skill_pills(
            evaluation["missing_bonus"],
            "pill-amber",
            "All bonus differentiator skills covered!",
            list_label="Recommended Bonus Skills",
        )

    proof_list = evaluation["proof_keywords_found"]
    impact_status = "Quantified impact metrics detected" if evaluation["has_quantified_impact"] else "No quantified metrics (%, latency, users) detected yet"
    st.caption(
        f"**Deployment Proof Signals:** {', '.join(proof_list) if proof_list else 'None found (add GitHub/Live URLs)'}  |  "
        f"**Impact Signal:** {impact_status}"
    )

    # Assessment-Driven Skill-Gap Recommendations
    st.markdown("### Personalized Skill-Gap & Readiness Recommendations")
    recommendations = build_assessment_recommendations(evaluation, role_profile["title"])
    st.dataframe(
        pd.DataFrame(recommendations),
        use_container_width=True,
        hide_index=True,
        column_config={
            "Priority": st.column_config.TextColumn(width="small"),
            "Area": st.column_config.TextColumn(width="medium"),
            "Recommendation": st.column_config.TextColumn(width="large"),
        },
    )

    st.divider()

    # Prioritized 14-Day Action Plan
    roadmap = generate_14_day_roadmap(evaluation, role_profile["title"])
    roadmap_md = roadmap_to_markdown(roadmap, role_profile["title"], evaluation)

    plan_hdr, plan_dl = st.columns([3, 1])
    with plan_hdr:
        st.markdown("### Prioritized 14-Day Action Plan")
        st.caption("Tailored day-by-day sprint targeting your missing must-have skills, deployment proof, and interview benchmarks.")
    with plan_dl:
        st.download_button(
            label="Download 14-Day Study Plan (.md)",
            data=roadmap_md,
            file_name="PlacementReady_14_Day_Plan.md",
            mime="text/markdown",
            use_container_width=True,
            help="Export your personalized 14-day study and project roadmap as a Markdown file.",
        )

    roadmap_df = pd.DataFrame(roadmap)
    st.dataframe(
        roadmap_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Day": st.column_config.TextColumn(width="small"),
            "Phase": st.column_config.TextColumn(width="medium"),
            "Focus": st.column_config.TextColumn(width="medium"),
            "Action Plan": st.column_config.TextColumn(width="large"),
            "Deliverable": st.column_config.TextColumn(width="large"),
        },
    )


def render_tab2_mock_interview(api_key: Optional[str]) -> None:
    st.subheader("Mock Interview & Resume Bullet Optimizer")

    evaluation = st.session_state.get("latest_eval")
    tab1_role_key = st.session_state.get("latest_role_key", "SDE")
    tab1_role_title = st.session_state.get("latest_role_title", "Software Development Engineer (SDE)")

    # Allow students to select a target job role directly in Tab 2
    role_choices = list(ROLE_PROFILES.keys())
    if tab1_role_key == "Custom Job Description" and evaluation:
        role_choices = ["Tab 1 Custom Job Description"] + role_choices
        default_choice = "Tab 1 Custom Job Description"
    else:
        default_choice = tab1_role_key if tab1_role_key in role_choices else "SDE"

    rc1, rc2 = st.columns([1.4, 2.2])
    with rc1:
        selected_mock_role = st.selectbox(
            "Select Target Job Role for Mock Interview",
            options=role_choices,
            index=role_choices.index(default_choice),
            key="mock_role_selector",
            help="Choose which job role's interview rubric and question bank to practice against.",
        )

    if selected_mock_role == "Tab 1 Custom Job Description" and evaluation:
        active_role_key = "Custom Job Description"
        active_role_title = tab1_role_title
        missing_skills = evaluation.get("missing_must", []) or evaluation.get("missing_bonus", [])
        matched_skills = evaluation.get("matched_must", [])
    else:
        active_role_key = selected_mock_role
        active_profile = ROLE_PROFILES[active_role_key]
        active_role_title = active_profile["title"]
        # Re-use Tab 1 gaps if same role, or check current resume text against selected role
        if evaluation and tab1_role_key == active_role_key:
            missing_skills = evaluation.get("missing_must", []) or evaluation.get("missing_bonus", [])
            matched_skills = evaluation.get("matched_must", [])
        else:
            resume_snippet = st.session_state.get("resume_text_input", "").strip()
            if resume_snippet:
                quick_eval = evaluate_readiness(
                    resume_text=resume_snippet,
                    cgpa=float(st.session_state.get("cgpa_input", 7.0)),
                    dsa_solved=int(st.session_state.get("dsa_input", 50)),
                    deployed_projects=int(st.session_state.get("projects_input", 1)),
                    role_profile=active_profile,
                )
                missing_skills = quick_eval.get("missing_must", []) or quick_eval.get("missing_bonus", [])
                matched_skills = quick_eval.get("matched_must", [])
            else:
                missing_skills = active_profile["must_have_skills"][:3]
                matched_skills = []

    with rc2:
        engine_mode = (
            "External AI Connected: Gemini 2.5 Flash"
            if api_key
            else "Local Rule-Based Engine (No External AI Connected)"
        )
        readiness_tag = f" | Tab 1 Readiness: **{evaluation['total_score']}/100**" if (evaluation and tab1_role_key == active_role_key) else ""
        st.info(
            f"**Interview Target:** `{active_role_title}`{readiness_tag}  \n"
            f"**Focus Areas / Gaps Probed:** {', '.join(missing_skills[:3]) if missing_skills else 'Role Core & Behavioral'}  \n"
            f"**Evaluation Mode:** `{engine_mode}`"
        )

    context_sig = (
        f"{active_role_key}|{active_role_title}|{'-'.join(missing_skills[:3])}|"
        f"{st.session_state['interview_seed']}|{'yes' if api_key else 'no'}"
    )
    top_q1, top_q2 = st.columns([3, 1])
    with top_q1:
        st.markdown("### 1. Targeted 3-Question Mock Interview")
        st.caption(
            "Transparent rubric weights: **40% Keyword Relevance** · **35% Answer Completeness** · **25% Clarity & Structure**."
        )
    with top_q2:
        regen_clicked = st.button(
            "Regenerate Questions",
            use_container_width=True,
            help="Rotate to a fresh set of questions from the structured interview bank.",
        )

    if regen_clicked:
        st.session_state["interview_seed"] = int(st.session_state.get("interview_seed", 0)) + 1
        context_sig = (
            f"{active_role_key}|{active_role_title}|{'-'.join(missing_skills[:3])}|"
            f"{st.session_state['interview_seed']}|{'yes' if api_key else 'no'}"
        )

    if (
        st.session_state.get("interview_questions") is None
        or st.session_state.get("interview_context_sig") != context_sig
    ):
        qs, engine_used = generate_interview_questions(
            role_title=active_role_title,
            missing_skills=missing_skills,
            matched_skills=matched_skills,
            api_key=api_key,
            role_key=active_role_key,
            question_seed=int(st.session_state.get("interview_seed", 0)),
        )
        st.session_state["interview_questions"] = qs
        st.session_state["interview_engine_label"] = engine_used
        st.session_state["interview_context_sig"] = context_sig
        st.session_state["interview_feedback"] = {}

    st.caption(f"Question Source: {st.session_state['interview_engine_label']}")

    # Session Progress Summary once >= 1 answer is evaluated
    evaluated_fb = st.session_state.get("interview_feedback", {})
    if evaluated_fb:
        scores = [fb["score"] for fb, _ in evaluated_fb.values()]
        avg_mock = round(sum(scores) / len(scores), 1)
        s1, s2, s3 = st.columns(3)
        s1.metric("Questions Evaluated", f"{len(scores)} / 3")
        s2.metric("Average Mock Score", f"{avg_mock} / 10")
        s3.metric(
            "Mock Readiness Signal",
            "Strong" if avg_mock >= 7.5 else ("Developing" if avg_mock >= 5.0 else "Needs Practice"),
        )

    questions = st.session_state["interview_questions"] or []
    for idx, q in enumerate(questions):
        with st.container(border=True):
            diff_badge = f" · `{q['difficulty']}`" if q.get("difficulty") else ""
            st.markdown(f"**Q{idx + 1}. [{q['type']}] — Focus: `{q['topic']}`{diff_badge}**")
            st.write(q["question"])
            with st.expander("Need a quick hint?", expanded=False):
                st.caption(q["hint"])

            ans_key = f"mock_ans_{idx}_{active_role_key}_{st.session_state['interview_seed']}"
            user_answer = st.text_area(
                f"Your Answer for Q{idx + 1}",
                key=ans_key,
                height=110,
                placeholder="Type your structured technical or STAR response here (aim for 3–5 clear sentences with trade-offs & metrics)...",
                help="Write your interview response covering domain terms, trade-offs, and a concrete example.",
            )
            if st.button(
                f"Evaluate Q{idx + 1} Answer",
                key=f"eval_btn_{idx}",
                help="Score your answer on Keyword Relevance (40%), Completeness (35%), and Clarity (25%).",
            ):
                fb, eval_engine = evaluate_interview_answer(
                    question_obj=q,
                    user_answer=user_answer,
                    role_title=active_role_title,
                    api_key=api_key,
                )
                st.session_state["interview_feedback"][idx] = (fb, eval_engine)
                st.rerun()

            if idx in st.session_state["interview_feedback"]:
                fb, eval_engine = st.session_state["interview_feedback"][idx]
                score_val = fb["score"]
                kw_s = fb.get("keyword_score", score_val)
                comp_s = fb.get("completeness_score", score_val)
                clar_s = fb.get("clarity_score", score_val)

                sc1, sc2, sc3, sc4 = st.columns(4)
                sc1.metric("Overall Score", f"{score_val} / 10")
                sc2.metric("Keyword Relevance (40%)", f"{kw_s} / 10")
                sc3.metric("Completeness (35%)", f"{comp_s} / 10")
                sc4.metric("Clarity & Structure (25%)", f"{clar_s} / 10")

                matched_kws = fb.get("matched_keywords", [])
                missing_kws = fb.get("missing_keywords", [])
                suggestions = fb.get("improvement_suggestions", [])
                suggestions_html = "".join(f"<li>{item}</li>" for item in suggestions)

                st.markdown(
                    f"""
                    <section class="feedback-box" role="region" aria-live="polite" aria-label="Mock interview evaluation feedback">
                        <span style="color:#475569;font-size:0.85rem;"><strong>Evaluator:</strong> {eval_engine}</span><br/>
                        <p style="margin:0.45rem 0 0.25rem 0;"><strong>What Worked:</strong> {fb['worked']}</p>
                        <p style="margin:0.25rem 0;"><strong>What Was Missing:</strong> {fb['missing']}</p>
                        <p style="margin:0.25rem 0;"><strong>Matched Concepts:</strong> {', '.join(matched_kws) if matched_kws else 'None detected'} &nbsp;|&nbsp;
                        <strong>Suggested Concepts to Add:</strong> {', '.join(missing_kws) if missing_kws else 'None — strong coverage'}</p>
                        <p style="margin:0.35rem 0 0.15rem 0;"><strong>Improvement Suggestions:</strong></p>
                        <ul style="margin:0 0 0.35rem 1.2rem;padding:0;">{suggestions_html}</ul>
                        <p style="margin:0.25rem 0 0 0;"><strong>Model Benchmark Answer:</strong> {fb['model_answer']}</p>
                    </section>
                    """,
                    unsafe_allow_html=True,
                )

    st.divider()

    # Section 2: Resume Impact Bullet Rewriter
    st.markdown("### 2. Resume Impact Bullet Rewriter (ATS Optimizer)")
    st.caption("Transform passive project descriptions into quantified, action-verb resume bullets.")

    preset_col, input_col = st.columns([1.2, 2.0])
    with preset_col:
        chosen_weak = st.selectbox(
            "Sample Weak Resume Bullet Preset",
            options=["Custom input"] + SAMPLE_WEAK_BULLETS,
            help="Select a sample passive project bullet or choose Custom input to type your own.",
        )
    with input_col:
        default_weak = "" if chosen_weak == "Custom input" else chosen_weak
        weak_bullet_input = st.text_input(
            "Weak Resume / Project Bullet",
            value=default_weak,
            placeholder="e.g., Made a weather app using React and API for college project.",
            help="Enter a passive or unquantified project description to rewrite with strong action verbs.",
        )

    if st.button(
        "Rewrite into ATS-Ready Impact Bullets",
        type="primary",
        help="Generate 3 quantified, ATS-ready resume bullet alternatives tailored to the selected role.",
    ):
        bullets, bullet_engine = rewrite_resume_bullet(
            weak_bullet=weak_bullet_input,
            target_role=active_role_title,
            api_key=api_key,
        )
        st.session_state["rewritten_bullets"] = bullets
        st.session_state["bullet_engine_label"] = bullet_engine

    if st.session_state.get("rewritten_bullets"):
        st.caption(f"Optimizer Engine: {st.session_state['bullet_engine_label']}")
        for idx, bullet in enumerate(st.session_state["rewritten_bullets"], start=1):
            st.success(f"**Option {idx}:** {bullet}")


def render_tab3_placement_cell() -> None:
    st.subheader("Campus Placement Cell Analytics (Institutional View)")
    st.caption("Decision-support dashboard for Training & Placement Officers (TPOs) to track department readiness and schedule targeted interventions.")

    sample_raw_df = pd.DataFrame(get_synthetic_cohort_records())

    src_c1, src_c2 = st.columns([2.2, 1.0])
    with src_c1:
        uploaded_csv = st.file_uploader(
            "Upload Batch Cohort CSV (optional — defaults to 25-student synthetic demo cohort)",
            type=["csv"],
            help="Upload a CSV with Department, CGPA, DSA_Solved, Deployed_Projects, and Skills/Resume_Text columns.",
        )
    with src_c2:
        st.write("")
        st.download_button(
            label="Download Sample Cohort CSV",
            data=sample_raw_df.to_csv(index=False),
            file_name="campus_cohort_template.csv",
            mime="text/csv",
            use_container_width=True,
            help="Download a template CSV matching the expected institutional batch schema.",
        )

    cohort_df = sample_raw_df
    is_demo_data = True
    uploaded_source_name = ""
    if uploaded_csv is not None:
        try:
            user_df = pd.read_csv(uploaded_csv)
            required_cols = {"Department", "CGPA", "DSA_Solved", "Deployed_Projects"}
            if not required_cols.issubset(set(user_df.columns)):
                st.warning(
                    f"Uploaded CSV is missing required columns {sorted(required_cols - set(user_df.columns))}. "
                    "Showing synthetic demo cohort instead. Download the template CSV on the right for the exact schema."
                )
            elif user_df.empty:
                st.warning("Uploaded CSV has 0 rows. Showing synthetic demo cohort.")
            else:
                cohort_df = user_df
                is_demo_data = False
                uploaded_source_name = uploaded_csv.name
        except Exception:
            st.warning("Could not read uploaded CSV. Showing synthetic demo cohort.")

    # Clearly distinguish Sample/Demo data from Real/Uploaded Placement data
    if is_demo_data:
        st.warning(
            "**DEMO / SAMPLE DATA ACTIVE:** Displaying a simulated 25-student synthetic campus cohort across 5 departments "
            "for demonstration. Upload an institutional CSV above to analyze real campus placement data."
        )
    else:
        st.success(
            f"**UPLOADED INSTITUTIONAL DATA ACTIVE:** Analyzing **{len(cohort_df)}** student records from `{uploaded_source_name}`."
        )

    scored_df = evaluate_cohort_dataframe(cohort_df)

    # Department & Role filters
    f1, f2 = st.columns(2)
    with f1:
        all_depts = sorted(scored_df["Department"].unique().tolist())
        selected_depts = st.multiselect(
            "Filter by Department",
            options=all_depts,
            default=all_depts,
            help="Include or exclude academic departments from cohort metrics and charts.",
        )
    with f2:
        all_roles = sorted(scored_df["Target_Role"].unique().tolist())
        selected_roles = st.multiselect(
            "Filter by Target Role",
            options=all_roles,
            default=all_roles,
            help="Filter institutional analytics by target campus job role.",
        )

    filtered_df = scored_df[
        scored_df["Department"].isin(selected_depts) & scored_df["Target_Role"].isin(selected_roles)
    ].copy()

    if filtered_df.empty:
        st.info("No students match the selected filters. Adjust Department or Target Role filters above.")
        return

    total_students = len(filtered_df)
    ready_count = int((filtered_df["Readiness_Score"] >= 78.0).sum())
    ready_pct = round((ready_count / total_students) * 100.0, 1)
    avg_score = round(float(filtered_df["Readiness_Score"].mean()), 1)
    eligible_pct = round(float(filtered_df["Eligible"].mean()) * 100.0, 1)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Cohort Size", f"{total_students} Students")
    m2.metric("Interview Ready (>=78)", f"{ready_pct}%", f"{ready_count} ready")
    m3.metric("Avg Readiness Score", f"{avg_score} / 100")
    m4.metric("Academic Eligibility", f"{eligible_pct}%")
    st.caption(
        f"Accessible Cohort Summary — {total_students} students evaluated, {ready_count} ({ready_pct}%) Interview Ready, "
        f"average readiness {avg_score}/100, and {eligible_pct}% academically eligible."
    )

    # Department Readiness & Skill Bottlenecks Charts
    dept_summary = (
        filtered_df.groupby("Department", as_index=False)
        .agg(
            Students=("Readiness_Score", "count"),
            Avg_Score=("Readiness_Score", "mean"),
            Ready_Count=("Readiness_Score", lambda s: int((s >= 78.0).sum())),
        )
    )
    dept_summary["Ready_Pct"] = (dept_summary["Ready_Count"] / dept_summary["Students"] * 100.0).round(1)
    dept_summary["Avg_Score"] = dept_summary["Avg_Score"].round(1)

    skill_counts: Dict[str, int] = {}
    for missing_str in filtered_df["Missing_Skills"].dropna():
        for skill in [s.strip() for s in str(missing_str).split(",") if s.strip()]:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
    top_bottlenecks = sorted(skill_counts.items(), key=lambda kv: kv[1], reverse=True)[:8]

    data_tag = "Synthetic Demo Cohort" if is_demo_data else f"Uploaded: {uploaded_source_name}"

    c_left, c_right = st.columns(2)
    with c_left:
        fig_dept = go.Figure()
        fig_dept.add_trace(
            go.Bar(
                x=dept_summary["Department"],
                y=dept_summary["Ready_Pct"],
                name="% Interview Ready",
                marker_color="#10b981",
                text=[f"{v}%" for v in dept_summary["Ready_Pct"]],
                textposition="auto",
            )
        )
        fig_dept.add_trace(
            go.Bar(
                x=dept_summary["Department"],
                y=dept_summary["Avg_Score"],
                name="Avg Readiness Score",
                marker_color="#2563eb",
                text=[f"{v}" for v in dept_summary["Avg_Score"]],
                textposition="auto",
            )
        )
        fig_dept.update_layout(
            title=f"Department Readiness (%) & Average Score ({data_tag})",
            barmode="group",
            xaxis_title="Academic Department",
            yaxis_title="Percentage Ready / Average Score",
            yaxis=dict(range=[0, 108]),
            height=350,
            margin=dict(l=15, r=15, t=42, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_dept, use_container_width=True)
        dept_cap = " | ".join(
            f"{row['Department']}: {row['Ready_Pct']}% ready (avg {row['Avg_Score']})"
            for _, row in dept_summary.iterrows()
        )
        st.caption(f"Department Breakdown — {dept_cap}")

    with c_right:
        if top_bottlenecks:
            skills_x = [kv[1] for kv in reversed(top_bottlenecks)]
            skills_y = [kv[0] for kv in reversed(top_bottlenecks)]
            fig_gap = go.Figure(
                go.Bar(
                    x=skills_x,
                    y=skills_y,
                    orientation="h",
                    marker_color="#ef4444",
                    text=skills_x,
                    textposition="auto",
                )
            )
            fig_gap.update_layout(
                title=f"Top Campus-Wide Skill Bottlenecks ({data_tag})",
                xaxis_title="Number of Students Missing Skill",
                yaxis_title="Missing Must-Have Skill",
                height=350,
                margin=dict(l=15, r=15, t=42, b=20),
            )
            st.plotly_chart(fig_gap, use_container_width=True)
            gap_cap = ", ".join(f"{sk} ({cnt})" for sk, cnt in top_bottlenecks[:4])
            st.caption(f"Top Missing Skills — {gap_cap}")
        else:
            st.success("Zero skill bottlenecks across the filtered cohort!")

    # Recommended TPO Workshop Interventions
    st.markdown("### Recommended Campus Workshop Interventions")
    interventions = recommend_tpo_interventions(filtered_df)
    if interventions:
        st.dataframe(pd.DataFrame(interventions), use_container_width=True, hide_index=True)
    else:
        st.info("No immediate workshop interventions required for this cohort slice.")

    # Scored Cohort Table + Export
    roster_hdr, roster_dl = st.columns([3, 1])
    with roster_hdr:
        st.markdown(f"### Student Cohort Readiness Roster ({data_tag})")
    with roster_dl:
        st.download_button(
            label="Export Scored Cohort (.csv)",
            data=filtered_df.sort_values(by="Readiness_Score", ascending=False).to_csv(index=False),
            file_name="PlacementReady_Scored_Cohort.csv",
            mime="text/csv",
            use_container_width=True,
            help="Download the evaluated student cohort readiness scores and missing skills as CSV.",
        )

    display_cols = [
        "Student_ID",
        "Name",
        "Department",
        "Target_Role",
        "CGPA",
        "DSA_Solved",
        "Deployed_Projects",
        "Readiness_Score",
        "Verdict",
        "Eligible",
        "Missing_Skills",
    ]
    st.dataframe(
        filtered_df[display_cols].sort_values(by="Readiness_Score", ascending=False),
        use_container_width=True,
        hide_index=True,
    )


def main() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    init_session_state()
    api_key = get_gemini_api_key()

    ai_status = (
        "External AI Connected: Gemini 2.5 Flash"
        if api_key
        else "Local Rule-Based Engine (No External AI Connected)"
    )
    st.markdown(
        f"""
        <header class="hero-banner" role="banner" aria-label="PlacementReady application header">
            <p class="hero-title">🎯 PlacementReady — Smart Campus Career Ecosystem</p>
            <p class="hero-subtitle">
                Connecting Campus Talent with Industry Benchmarks · Weighted Readiness Engine · Structured Mock Coach · TPO Analytics
                <span role="status" aria-live="polite" style="float:right;font-size:0.82rem;background:rgba(15,23,42,0.5);color:#ffffff;padding:0.2rem 0.65rem;border-radius:999px;">
                    {ai_status}
                </span>
            </p>
        </header>
        """,
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3 = st.tabs(
        [
            "1. Student Readiness & Skill-Gap Analyzer",
            "2. AI Mock Interview & Bullet Optimizer",
            "3. Campus Placement Cell Analytics",
        ]
    )

    with tab1:
        render_tab1_readiness(api_key)
    with tab2:
        render_tab2_mock_interview(api_key)
    with tab3:
        render_tab3_placement_cell()


if __name__ == "__main__":
    main()
