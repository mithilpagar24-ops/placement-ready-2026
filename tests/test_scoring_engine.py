"""Comprehensive pytest unit tests for PlacementReady scoring, fallback coaching, and dataset integrity."""

from __future__ import annotations

import pandas as pd
import pytest

import sample_data
import scoring_engine


# ---------------------------------------------------------------------------
# 1. High-Readiness Student Profile Scoring
# ---------------------------------------------------------------------------
def test_high_readiness_student_profile_scores_interview_ready() -> None:
    profile_key = "Priya Nair — Final Year AI & DS (AI/ML Aspirant)"
    student = sample_data.SAMPLE_STUDENT_PROFILES[profile_key]
    role_profile = sample_data.ROLE_PROFILES[student["target_role"]]

    result = scoring_engine.evaluate_readiness(
        resume_text=student["resume_text"],
        cgpa=student["cgpa"],
        dsa_solved=student["dsa_solved"],
        deployed_projects=student["deployed_projects"],
        role_profile=role_profile,
    )

    assert 0.0 <= result["total_score"] <= 100.0
    assert result["total_score"] >= 78.0
    assert result["verdict"] == "Interview Ready"
    assert result["verdict_tier"] == "ready"
    assert result["eligible"] is True
    assert result["missing_must"] == []
    assert len(result["matched_must"]) == len(role_profile["must_have_skills"])
    assert result["has_quantified_impact"] is True
    for score in result["subscores"].values():
        assert 0.0 <= score <= 100.0

    recs = scoring_engine.build_assessment_recommendations(result, role_profile["title"])
    assert len(recs) >= 1
    assert all({"Priority", "Area", "Recommendation"}.issubset(r.keys()) for r in recs)

    roadmap = scoring_engine.generate_14_day_roadmap(result, role_profile["title"])
    assert len(roadmap) == 14
    md = scoring_engine.roadmap_to_markdown(roadmap, role_profile["title"], result)
    assert "PlacementReady — 14-Day Sprint Plan" in md


# ---------------------------------------------------------------------------
# 2. Empty or Minimal Skill Profile Scoring (Zero Exceptions)
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("resume_input", ["", "   ", None, "B.Tech student looking for internship"])
def test_empty_or_minimal_resume_handles_gracefully(resume_input: str | None) -> None:
    role_profile = sample_data.ROLE_PROFILES["SDE"]
    result = scoring_engine.evaluate_readiness(
        resume_text=resume_input or "",
        cgpa=0.0,
        dsa_solved=0,
        deployed_projects=0,
        role_profile=role_profile,
    )

    assert 0.0 <= result["total_score"] <= 100.0
    assert result["total_score"] < 55.0
    assert result["verdict_tier"] == "risk"
    assert result["eligible"] is False
    assert result["matched_must"] == []
    assert len(result["missing_must"]) == len(role_profile["must_have_skills"])

    recs = scoring_engine.build_assessment_recommendations(result, role_profile["title"])
    assert len(recs) >= 3  # Skills, Proof, DSA, CGPA gaps surfaced
    roadmap = scoring_engine.generate_14_day_roadmap(result, role_profile["title"])
    assert len(roadmap) == 14


def test_empty_role_profile_skills_no_zero_division() -> None:
    minimal_role = {
        "title": "Empty Benchmark",
        "min_cgpa": 0.0,
        "dsa_target": 0,
        "project_target": 0,
        "must_have_skills": [],
        "bonus_skills": [],
    }
    result = scoring_engine.evaluate_readiness(
        resume_text="",
        cgpa=7.5,
        dsa_solved=10,
        deployed_projects=1,
        role_profile=minimal_role,
    )
    assert 0.0 <= result["total_score"] <= 100.0
    assert result["subscores"]["Technical Skills"] == 100.0
    assert result["subscores"]["DSA & Aptitude"] == 100.0


# ---------------------------------------------------------------------------
# 3. Boundary, Clamping & Regex Edge-Case Validation
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("cgpa", "dsa", "projects"),
    [
        (-5.0, -100, -3),
        (15.0, 99999, 500),
        (7.0, 150, 2),
    ],
)
def test_scores_clamped_between_zero_and_hundred(cgpa: float, dsa: int, projects: int) -> None:
    role_profile = sample_data.ROLE_PROFILES["SDE"]
    result = scoring_engine.evaluate_readiness(
        resume_text="Python Java Data Structures & Algorithms SQL Git REST API React System Design Docker AWS GitHub deployed 45%",
        cgpa=cgpa,
        dsa_solved=dsa,
        deployed_projects=projects,
        role_profile=role_profile,
    )
    assert 0.0 <= result["total_score"] <= 100.0
    for sub_val in result["subscores"].values():
        assert 0.0 <= sub_val <= 100.0


def test_skill_boundary_matching_avoids_substring_false_positives() -> None:
    # "JavaScript" must not falsely match "Java"; "C++" and "Node.js" must match cleanly
    matched = scoring_engine.match_skills_in_text(
        "Built services with JavaScript, Node.js, C++, and CI/CD pipelines.",
        ["Java", "JavaScript", "Node.js", "C++", "CI/CD"],
    )
    assert "Java" not in matched
    assert set(matched) == {"JavaScript", "Node.js", "C++", "CI/CD"}


def test_custom_jd_extraction_handles_empty_and_structured_jds() -> None:
    empty_jd = scoring_engine.extract_custom_jd_requirements("   ")
    assert empty_jd["must_have_skills"]
    assert "AWS" in empty_jd["bonus_skills"]

    parsed_jd = scoring_engine.extract_custom_jd_requirements(
        "Required: Python, SQL, REST API, Git. Minimum CGPA 7.5. Preferred: Docker, Redis."
    )
    assert parsed_jd["min_cgpa"] == 7.5
    assert "Python" in parsed_jd["must_have_skills"]
    assert "SQL" in parsed_jd["must_have_skills"]
    assert "Docker" in parsed_jd["bonus_skills"]


def test_cohort_dataframe_edge_cases_and_interventions() -> None:
    edge_df = pd.DataFrame(
        [
            {
                "Department": "CSE",
                "Target_Role": "SDE",
                "CGPA": "not-a-number",
                "DSA_Solved": None,
                "Deployed_Projects": 2,
                "Resume_Text": "Python SQL Git React",
            },
            {
                "Student_ID": "X02",
                "Name": "Edge Student",
                "Department": "ECE",
                "Target_Role": "NonExistentRole",
                "CGPA": 8.4,
                "DSA_Solved": 160,
                "Deployed_Projects": 3,
                "Skills": "Python, Java, Data Structures & Algorithms, SQL, Git, REST API, React, System Design",
                "Has_Proof": True,
            },
        ]
    )
    scored = scoring_engine.evaluate_cohort_dataframe(edge_df)
    assert len(scored) == 2
    assert bool(scored["Has_Proof"].iloc[0]) is False
    assert bool(scored["Has_Proof"].iloc[1]) is True
    assert all(0.0 <= s <= 100.0 for s in scored["Readiness_Score"])

    interventions = scoring_engine.recommend_tpo_interventions(scored)
    assert len(interventions) >= 1
    assert scoring_engine.recommend_tpo_interventions(pd.DataFrame()) == []


# ---------------------------------------------------------------------------
# 4. Sample Dataset Integrity (sample_data.py)
# ---------------------------------------------------------------------------
def test_sample_data_integrity() -> None:
    expected_roles = {"SDE", "Data/Business Analyst", "AI/ML Engineer", "Automation & Robotics Engineer"}
    assert expected_roles.issubset(set(sample_data.ROLE_PROFILES.keys()))

    for role_key, role in sample_data.ROLE_PROFILES.items():
        assert role["title"]
        assert 0.0 <= role["min_cgpa"] <= 10.0
        assert role["dsa_target"] > 0
        assert role["project_target"] > 0
        assert len(role["must_have_skills"]) >= 5
        assert len(role["bonus_skills"]) >= 3
        assert set(role["benchmarks"].keys()) == {
            "Technical Skills",
            "Project Proof",
            "DSA & Aptitude",
            "Academic Eligibility",
        }

    assert len(sample_data.SAMPLE_STUDENT_PROFILES) >= 3
    for profile in sample_data.SAMPLE_STUDENT_PROFILES.values():
        assert profile["target_role"] in sample_data.ROLE_PROFILES
        assert profile["resume_text"].strip()

    assert len(sample_data.STRUCTURED_INTERVIEW_BANK) >= 15
    for q in sample_data.STRUCTURED_INTERVIEW_BANK:
        assert {"id", "roles", "topic", "type", "question", "hint", "expected_keywords", "model_answer"}.issubset(
            q.keys()
        )
        assert q["expected_keywords"]

    cohort_records = sample_data.get_synthetic_cohort_records()
    assert len(cohort_records) == 25
    cohort_df = pd.DataFrame(cohort_records)
    expected_cols = {
        "Student_ID",
        "Name",
        "Department",
        "Target_Role",
        "CGPA",
        "DSA_Solved",
        "Deployed_Projects",
        "Skills",
        "Has_Proof",
    }
    assert expected_cols.issubset(set(cohort_df.columns))
    scored_cohort = scoring_engine.evaluate_cohort_dataframe(cohort_df)
    assert len(scored_cohort) == 25


# ---------------------------------------------------------------------------
# 5. Deterministic Offline Fallback (No GEMINI_API_KEY)
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("role_key", list(sample_data.ROLE_PROFILES.keys()))
def test_mock_interview_deterministic_fallback_without_api_key(role_key: str) -> None:
    role_profile = sample_data.ROLE_PROFILES[role_key]
    questions, source_label = scoring_engine.generate_interview_questions(
        role_title=role_profile["title"],
        missing_skills=role_profile["must_have_skills"][:2],
        matched_skills=[],
        api_key=None,
        role_key=role_key,
        question_seed=0,
    )
    assert len(questions) == 3
    assert "No External AI Connected" in source_label
    assert "Gemini" not in source_label

    short_fb, guard_label = scoring_engine.evaluate_interview_answer(
        question_obj=questions[0],
        user_answer="ok",
        role_title=role_profile["title"],
        api_key=None,
    )
    assert short_fb["score"] == 1.0
    assert "No External AI Connected" in guard_label

    strong_answer = (
        f"First, for {questions[0]['topic']}, "
        + " ".join(questions[0]["expected_keywords"][:5])
        + ". Because of latency and scalability trade-offs, I implemented this in my campus project and improved reliability by 35% for 200 users."
    )
    strong_fb, eval_label = scoring_engine.evaluate_interview_answer(
        question_obj=questions[0],
        user_answer=strong_answer,
        role_title=role_profile["title"],
        api_key="",
    )
    assert "No External AI Connected" in eval_label
    assert "Gemini" not in eval_label
    assert strong_fb["score"] > short_fb["score"]
    assert 0.0 <= strong_fb["keyword_score"] <= 10.0
    assert 0.0 <= strong_fb["completeness_score"] <= 10.0
    assert 0.0 <= strong_fb["clarity_score"] <= 10.0
    assert len(strong_fb["improvement_suggestions"]) >= 1
    assert strong_fb["model_answer"]


def test_bullet_rewriter_deterministic_fallback_without_api_key() -> None:
    empty_res, empty_label = scoring_engine.rewrite_resume_bullet("", "SDE", api_key=None)
    assert len(empty_res) == 1
    assert "Validation" in empty_label

    bullets, engine_label = scoring_engine.rewrite_resume_bullet(
        "Made a weather app using React and API for college project.",
        "SDE",
        api_key=None,
    )
    assert len(bullets) == 3
    assert "No External AI Connected" in engine_label
    assert "Gemini" not in engine_label
