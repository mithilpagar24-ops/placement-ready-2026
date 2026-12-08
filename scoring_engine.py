"""Deterministic weighted readiness scoring, JD parsing, 14-day roadmap, AI/fallback interview & cohort analytics."""

from __future__ import annotations

import json
import re
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd

from sample_data import ROLE_PROFILES, STRUCTURED_INTERVIEW_BANK

# Canonical skill -> regex-safe match aliases
SKILL_ALIASES: Dict[str, List[str]] = {
    "Python": ["python", "python3"],
    "Java": ["java"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "csharp"],
    "C": ["c language", "ansi c"],
    "JavaScript": ["javascript", "js", "es6"],
    "TypeScript": ["typescript", "ts"],
    "Data Structures & Algorithms": [
        "data structures",
        "algorithms",
        "dsa",
        "leetcode",
        "codechef",
        "codeforces",
        "hackerrank",
    ],
    "SQL": ["sql", "mysql", "postgresql", "postgres", "sqlite", "t-sql"],
    "Git": ["git", "github", "gitlab", "bitbucket"],
    "REST API": ["rest api", "restful", "rest apis", "fastapi", "flask", "django", "express", "spring boot"],
    "React": ["react", "reactjs", "react.js", "next.js", "nextjs"],
    "Node.js": ["node.js", "nodejs", "express.js", "expressjs"],
    "System Design": ["system design", "low level design", "lld", "hld", "microservices", "load balancing"],
    "Docker": ["docker", "containerization", "containers"],
    "Kubernetes": ["kubernetes", "k8s"],
    "AWS": ["aws", "amazon web services", "ec2", "s3", "lambda"],
    "Azure": ["azure"],
    "GCP": ["gcp", "google cloud"],
    "Redis": ["redis", "caching"],
    "CI/CD": ["ci/cd", "cicd", "github actions", "jenkins", "gitlab ci"],
    "Unit Testing": ["unit testing", "pytest", "junit", "jest", "tdd"],
    "Excel": ["excel", "ms excel", "vlookup", "pivot tables"],
    "Power BI": ["power bi", "powerbi", "dax"],
    "Tableau": ["tableau"],
    "Statistics": ["statistics", "statistical", "hypothesis testing", "probability", "regression"],
    "Data Cleaning": ["data cleaning", "data wrangling", "preprocessing", "feature engineering"],
    "Data Visualization": ["data visualization", "matplotlib", "seaborn", "plotly", "dashboards"],
    "A/B Testing": ["a/b testing", "ab testing", "experimentation"],
    "Pandas": ["pandas", "numpy"],
    "ETL": ["etl", "elt", "airflow", "data pipeline", "data pipelines"],
    "Forecasting": ["forecasting", "time series", "arima", "prophet"],
    "BigQuery": ["bigquery", "snowflake", "redshift"],
    "Storytelling": ["storytelling", "stakeholder", "executive summary", "business insights"],
    "Machine Learning": ["machine learning", "ml", "supervised learning", "xgboost", "random forest"],
    "Deep Learning": ["deep learning", "neural network", "neural networks", "cnn", "rnn", "transformers"],
    "PyTorch": ["pytorch", "torch"],
    "TensorFlow": ["tensorflow", "keras"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "NLP": ["nlp", "natural language processing", "spacy", "huggingface", "bert"],
    "LLM": ["llm", "llms", "large language model", "large language models", "generative ai", "genai", "gemini", "openai"],
    "RAG": ["rag", "retrieval augmented generation", "retrieval-augmented"],
    "FastAPI": ["fastapi"],
    "MLOps": ["mlops", "mlflow", "weights & biases", "model monitoring"],
    "Vector Database": ["vector database", "vector db", "faiss", "pinecone", "chromadb", "qdrant"],
    "ROS": ["ros", "ros2", "robot operating system"],
    "Control Systems": ["control systems", "control theory", "state space", "kalman filter"],
    "Embedded Systems": ["embedded systems", "embedded c", "microcontroller", "stm32", "esp32", "rtos"],
    "PLC": ["plc", "scada", "ladder logic", "siemens tia"],
    "Computer Vision": ["computer vision", "opencv", "yolo", "object detection", "image processing"],
    "Linux": ["linux", "ubuntu", "bash", "shell scripting"],
    "PID": ["pid", "pid controller", "pid tuning"],
    "SLAM": ["slam", "lidar", "odometry", "path planning", "navigation stack"],
    "MATLAB": ["matlab", "simulink"],
    "Arduino": ["arduino", "raspberry pi"],
    "MQTT": ["mqtt", "iot", "modbus", "can bus"],
    "MongoDB": ["mongodb", "nosql"],
    "HTML/CSS": ["html", "css", "tailwind"],
    "Agile": ["agile", "scrum", "jira"],
}

PROOF_CATEGORIES: Dict[str, List[str]] = {
    "Source Repo (GitHub/GitLab)": ["github.com", "github", "gitlab", "bitbucket"],
    "Live Deployment / URL": [
        "deployed",
        "deployment",
        "live demo",
        "live on",
        "vercel",
        "netlify",
        "render",
        "heroku",
        "streamlit",
        "https://",
    ],
    "Container / Cloud / Demo": ["docker", "aws", "huggingface", "kaggle", "portfolio", "prototype", "production"],
}

PROOF_KEYWORDS: List[str] = [kw for kws in PROOF_CATEGORIES.values() for kw in kws]

QUANTIFIED_IMPACT_PATTERN = re.compile(
    r"(\b\d+\s*%|\b\d+x\b|\b\d+\+?\s*(users|students|queries|requests|ms|seconds|sec|projects|fps|f1)\b|\breduced\b|\bimproved\b|\bincreased\b|\bachieved\b)",
    re.IGNORECASE,
)

SKILL_LEARNING_GUIDES: Dict[str, str] = {
    "Python": "Write clean OOP modules, file I/O scripts, and solve 15 Pythonic coding exercises.",
    "Java": "Revise Collections Framework, Streams, multithreading basics, and OOP design patterns.",
    "C++": "Practice STL containers, pointers/references, memory management, and OOP.",
    "Data Structures & Algorithms": "Master arrays, hash maps, trees, graphs, and dynamic programming patterns.",
    "SQL": "Practice multi-table JOINs, CTEs, window functions (ROW_NUMBER, RANK), and query indexing.",
    "Git": "Practice branching, pull requests, interactive rebase, and resolving merge conflicts.",
    "REST API": "Build a FastAPI/Flask or Express REST service with validation, status codes, and OpenAPI docs.",
    "React": "Build a responsive component-driven UI with hooks, state management, and API integration.",
    "System Design": "Study caching, rate limiting, database sharding, load balancers, and URL-shortener HLD.",
    "Docker": "Containerize an existing project with a multi-stage Dockerfile and docker-compose.yml.",
    "AWS": "Deploy a web app or API to EC2/Lambda with S3 storage and basic IAM least-privilege roles.",
    "TypeScript": "Add strict interfaces and typed API responses to a frontend/backend module.",
    "Redis": "Add Redis caching with TTL invalidation to reduce repeated database reads.",
    "CI/CD": "Create a GitHub Actions workflow that runs linting and pytest/unit tests on every push.",
    "Unit Testing": "Write 10+ pytest/JUnit tests covering happy paths, edge cases, and mocked API calls.",
    "Excel": "Build a dynamic workbook using XLOOKUP, PivotTables, and conditional formatting.",
    "Power BI": "Build an interactive 3-page Power BI report with DAX measures and drill-through filters.",
    "Tableau": "Create a calculated-field KPI dashboard with parameter controls and story points.",
    "Statistics": "Revise p-values, confidence intervals, Bayes theorem, and linear/logistic regression assumptions.",
    "Data Cleaning": "Handle missingness, outliers, deduplication, and schema validation on a messy dataset.",
    "Data Visualization": "Design executive-ready Plotly/Seaborn charts with clear titles, annotations, and baselines.",
    "A/B Testing": "Calculate sample size, MDE, statistical power, and interpret experiment lift results.",
    "Pandas": "Practice groupby aggregations, pivot_table, merge strategies, and vectorized transformations.",
    "ETL": "Build a modular Python extract-transform-load script writing clean Parquet/SQLite tables.",
    "Forecasting": "Train a time-series baseline (moving average / Prophet / ARIMA) and evaluate MAPE/RMSE.",
    "BigQuery": "Write partitioned analytical SQL queries over public cloud datasets.",
    "Storytelling": "Convert dashboard metrics into a 1-page Problem -> Insight -> Business Action brief.",
    "Machine Learning": "Implement end-to-end cross-validation, hyperparameter tuning, and ROC-AUC/F1 evaluation.",
    "Deep Learning": "Implement a PyTorch training loop with custom Dataset, loss tracking, and regularization.",
    "PyTorch": "Build and evaluate a PyTorch classifier/regressor with checkpoint saving.",
    "Scikit-learn": "Build a ColumnTransformer + Pipeline to prevent data leakage during preprocessing.",
    "NLP": "Build a text classification or semantic search pipeline with tokenization and embeddings.",
    "LLM": "Build a structured-output LLM workflow with prompt validation and deterministic fallback.",
    "RAG": "Implement document chunking, vector indexing, top-k retrieval, and grounded citation checks.",
    "FastAPI": "Expose an ML/LLM inference endpoint with Pydantic schemas and latency logging.",
    "MLOps": "Track experiments, model versions, and validation metrics reproducibly.",
    "Vector Database": "Index embeddings in FAISS/ChromaDB and benchmark cosine similarity recall.",
    "ROS": "Create ROS2 publisher/subscriber nodes, launch files, and inspect topics with ros2 cli.",
    "Control Systems": "Simulate step response, stability margins, and state-feedback control.",
    "Embedded Systems": "Configure GPIO, PWM, UART/I2C interrupts on microcontroller firmware.",
    "PLC": "Write and simulate ladder logic for conveyor interlocks and fault-reset sequences.",
    "Computer Vision": "Implement OpenCV contour/edge detection or real-time YOLO object tracking.",
    "Linux": "Practice systemd services, bash automation scripts, process monitoring, and permissions.",
    "PID": "Tune Kp, Ki, Kd gains in simulation to minimize overshoot and settling time.",
    "SLAM": "Run 2D occupancy-grid mapping and A*/DWA path planning in simulation.",
    "MATLAB": "Model a closed-loop plant controller in Simulink and export response plots.",
    "Arduino": "Interface ultrasonic/IMU sensors with debounced interrupt handling and serial telemetry.",
    "MQTT": "Publish and subscribe sensor telemetry packets over a local Mosquitto MQTT broker.",
}


def _compile_alias_pattern(alias: str) -> re.Pattern:
    escaped = re.escape(alias.strip())
    return re.compile(rf"(?<![A-Za-z0-9_+#.]){escaped}(?![A-Za-z0-9_+#])", re.IGNORECASE)


def match_skills_in_text(text: str, candidate_skills: Optional[List[str]] = None) -> List[str]:
    """Return canonical skills matched in text via strict boundary-safe regex."""
    if not text or not text.strip():
        return []
    skills_to_check = candidate_skills if candidate_skills is not None else list(SKILL_ALIASES.keys())
    found: List[str] = []
    for skill in skills_to_check:
        aliases = SKILL_ALIASES.get(skill, [skill.lower()])
        for alias in aliases:
            if _compile_alias_pattern(alias).search(text):
                found.append(skill)
                break
    return found


def extract_custom_jd_requirements(jd_text: str) -> Dict[str, Any]:
    """Dynamically extract must-have skills, bonus skills, CGPA cutoff, and targets from any custom JD."""
    cleaned = (jd_text or "").strip()
    if not cleaned:
        return {
            "title": "Custom Recruiter Role",
            "company_archetype": "Custom Pasted Job Description",
            "min_cgpa": 7.0,
            "dsa_target": 100,
            "project_target": 2,
            "must_have_skills": ["Python", "SQL", "Git", "Data Structures & Algorithms"],
            "bonus_skills": ["Docker", "REST API", "AWS"],
            "benchmarks": {
                "Technical Skills": 80,
                "Project Proof": 78,
                "DSA & Aptitude": 75,
                "Academic Eligibility": 80,
            },
            "jd_text": "",
        }

    # Split JD into required vs preferred sections if possible
    preferred_split = re.split(
        r"\b(preferred|nice to have|good to have|bonus|plus|optional)\b",
        cleaned,
        maxsplit=1,
        flags=re.IGNORECASE,
    )
    core_section = preferred_split[0]
    bonus_section = preferred_split[2] if len(preferred_split) > 2 else ""

    core_matches = match_skills_in_text(core_section)
    bonus_matches = [s for s in match_skills_in_text(bonus_section) if s not in core_matches]

    all_matches = match_skills_in_text(cleaned)
    if not core_matches and all_matches:
        split_idx = max(1, (len(all_matches) * 2) // 3)
        core_matches = all_matches[:split_idx]
        bonus_matches = all_matches[split_idx:]
    elif not bonus_matches and len(core_matches) > 5:
        split_idx = max(4, (len(core_matches) * 2) // 3)
        bonus_matches = core_matches[split_idx:]
        core_matches = core_matches[:split_idx]

    # Fallback: extract capitalized technical keywords if JD uses niche tools outside taxonomy
    if not core_matches:
        tokens = re.findall(r"\b[A-Z][A-Za-z0-9+#.-]{1,18}\b", cleaned)
        stopwords = {"The", "And", "For", "With", "You", "Will", "Role", "Must", "Have", "Skills", "Experience"}
        unique_tokens: List[str] = []
        for tok in tokens:
            if tok not in stopwords and tok not in unique_tokens:
                unique_tokens.append(tok)
        core_matches = unique_tokens[:6] or ["Python", "SQL", "Git", "Problem Solving"]

    # Detect CGPA cutoff from text
    min_cgpa = 7.0
    cgpa_match = re.search(r"(?:cgpa|gpa)\s*(?:of|>=|>|:|minimum|min)?\s*([5-9](?:\.\d+)?)", cleaned, re.IGNORECASE)
    if not cgpa_match:
        cgpa_match = re.search(r"([5-9](?:\.\d+)?)\s*\+?\s*(?:cgpa|gpa)", cleaned, re.IGNORECASE)
    if cgpa_match:
        try:
            parsed = float(cgpa_match.group(1))
            if 4.0 <= parsed <= 9.5:
                min_cgpa = parsed
        except ValueError:
            pass

    # Detect DSA & project expectations from context
    dsa_target = 120 if "Data Structures & Algorithms" in core_matches else 80
    project_target = 3 if any(s in core_matches for s in ["Machine Learning", "Deep Learning", "React", "ROS"]) else 2

    return {
        "title": "Custom Job Description Target",
        "company_archetype": "Dynamic JD Keyword Extraction",
        "min_cgpa": min_cgpa,
        "dsa_target": dsa_target,
        "project_target": project_target,
        "must_have_skills": core_matches,
        "bonus_skills": bonus_matches,
        "benchmarks": {
            "Technical Skills": 82,
            "Project Proof": 80,
            "DSA & Aptitude": 78,
            "Academic Eligibility": 82,
        },
        "jd_text": cleaned,
    }


def evaluate_readiness(
    resume_text: str,
    cgpa: float,
    dsa_solved: int,
    deployed_projects: int,
    role_profile: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Transparent Weighted Decision Engine (0-100):
    - 45% Core & Bonus Technical Skill Alignment (80% must-have + 20% bonus)
    - 25% Project Proof & Deployment Verification (60% project count + 40% proof/impact evidence)
    - 15% DSA & Quantitative Aptitude Benchmark
    - 15% Academic Eligibility & Cut-off Compliance
    """
    text = (resume_text or "").strip()
    must_have = role_profile.get("must_have_skills", [])
    bonus = role_profile.get("bonus_skills", [])
    min_cgpa = float(role_profile.get("min_cgpa", 7.0))
    dsa_target = max(1, int(role_profile.get("dsa_target", 100)))
    project_target = max(1, int(role_profile.get("project_target", 2)))

    matched_must = match_skills_in_text(text, must_have)
    missing_must = [s for s in must_have if s not in matched_must]
    matched_bonus = match_skills_in_text(text, bonus)
    missing_bonus = [s for s in bonus if s not in matched_bonus]

    # 1. Technical Skill Alignment (45%)
    must_ratio = (len(matched_must) / len(must_have)) if must_have else 1.0
    if bonus:
        bonus_ratio = len(matched_bonus) / len(bonus)
        skill_subscore = round((0.80 * must_ratio + 0.20 * bonus_ratio) * 100.0, 1)
    else:
        skill_subscore = round(must_ratio * 100.0, 1)

    # 2. Project Proof & Deployment Verification (25%)
    count_component = min(1.0, max(0, deployed_projects) / project_target) * 60.0
    lower_text = text.lower()
    proof_categories_hit = [
        cat for cat, kws in PROOF_CATEGORIES.items() if any(kw in lower_text for kw in kws)
    ]
    proof_hits = [kw for kw in PROOF_KEYWORDS if kw in lower_text]
    has_quantified_impact = bool(QUANTIFIED_IMPACT_PATTERN.search(text))

    evidence_score = 0.0
    if text:
        # Up to 25 pts across the 3 distinct proof categories (no double-counting same link)
        evidence_score += min(25.0, len(proof_categories_hit) * 8.5)
        if has_quantified_impact:
            evidence_score += 15.0
    if deployed_projects == 0:
        evidence_score = min(evidence_score, 15.0)
    project_subscore = round(min(100.0, count_component + evidence_score), 1)

    # 3. DSA & Quantitative Aptitude Benchmark (15%)
    dsa_subscore = round(min(100.0, (max(0, dsa_solved) / dsa_target) * 100.0), 1)

    # 4. Academic Eligibility & Cut-off Compliance (15%)
    eligible = cgpa >= min_cgpa
    if eligible:
        headroom = (cgpa - min_cgpa) / max(0.5, 10.0 - min_cgpa)
        academic_subscore = round(min(100.0, 75.0 + headroom * 25.0), 1)
        eligibility_label = f"Eligible (>= {min_cgpa:.1f} CGPA)"
    else:
        academic_subscore = round(max(0.0, (cgpa / max(1.0, min_cgpa)) * 60.0), 1)
        eligibility_label = f"Below Cut-off ({cgpa:.2f} < {min_cgpa:.1f})"

    total_score = round(
        0.45 * skill_subscore
        + 0.25 * project_subscore
        + 0.15 * dsa_subscore
        + 0.15 * academic_subscore,
        1,
    )

    if total_score >= 78.0:
        verdict = "Interview Ready"
        verdict_tier = "ready"
        verdict_note = "Strong alignment with campus recruiter benchmarks. Focus on mock interviews and system polish."
    elif total_score >= 55.0:
        verdict = "Moderate Gap — 14-Day Sprint Needed"
        verdict_tier = "moderate"
        verdict_note = "Solid baseline, but targeted missing skills or deployment proof need a focused 2-week sprint."
    else:
        verdict = "High Risk — Core Upskilling Required"
        verdict_tier = "risk"
        verdict_note = "Significant skill, project proof, or eligibility gaps detected. Prioritize core fundamentals immediately."

    return {
        "total_score": total_score,
        "verdict": verdict,
        "verdict_tier": verdict_tier,
        "verdict_note": verdict_note,
        "eligible": eligible,
        "eligibility_label": eligibility_label,
        "subscores": {
            "Technical Skills": skill_subscore,
            "Project Proof": project_subscore,
            "DSA & Aptitude": dsa_subscore,
            "Academic Eligibility": academic_subscore,
        },
        "weights": {
            "Technical Skills": 45,
            "Project Proof": 25,
            "DSA & Aptitude": 15,
            "Academic Eligibility": 15,
        },
        "matched_must": matched_must,
        "missing_must": missing_must,
        "matched_bonus": matched_bonus,
        "missing_bonus": missing_bonus,
        "proof_keywords_found": sorted(set(proof_hits)),
        "proof_categories_hit": proof_categories_hit,
        "has_quantified_impact": has_quantified_impact,
        "dsa_solved": max(0, int(dsa_solved)),
        "deployed_projects": max(0, int(deployed_projects)),
        "cgpa": float(cgpa),
        "dsa_target": dsa_target,
        "project_target": project_target,
        "min_cgpa": min_cgpa,
    }


def build_assessment_recommendations(evaluation: Dict[str, Any], role_title: str) -> List[Dict[str, str]]:
    """Generate prioritized skill-gap and pillar recommendations grounded strictly in actual assessment results."""
    recs: List[Dict[str, str]] = []
    subscores = evaluation.get("subscores", {})
    missing_must = evaluation.get("missing_must", [])
    missing_bonus = evaluation.get("missing_bonus", [])

    if missing_must:
        top_must = missing_must[:3]
        guides = " ".join(
            f"**{s}:** {SKILL_LEARNING_GUIDES.get(s, f'Build a practical {s} mini-module.')}"
            for s in top_must
        )
        recs.append(
            {
                "Priority": "High (45% Skill Weight)",
                "Area": f"Close {len(missing_must)} Missing Must-Have Skill(s)",
                "Recommendation": f"Prioritize {', '.join(missing_must)} for {role_title}. {guides}",
            }
        )

    proof_score = subscores.get("Project Proof", 0.0)
    deployed_projects = int(evaluation.get("deployed_projects", 0))
    project_target = int(evaluation.get("project_target", 2))
    proof_cats = evaluation.get("proof_categories_hit", [])
    has_impact = bool(evaluation.get("has_quantified_impact", False))
    if proof_score < 85.0:
        proof_actions: List[str] = []
        if deployed_projects < project_target:
            proof_actions.append(
                f"ship {project_target - deployed_projects} more deployed project(s) to hit the {project_target}-project benchmark"
            )
        if not proof_cats:
            proof_actions.append("add clickable GitHub repository and live deployment URLs (Vercel/Streamlit/Render)")
        elif len(proof_cats) < 2:
            proof_actions.append("host at least one project live or containerize with Docker in addition to GitHub")
        if not has_impact:
            proof_actions.append("add quantified impact numbers (e.g., latency %, F1 score, users served)")
        if proof_actions:
            recs.append(
                {
                    "Priority": "High (25% Proof Weight)" if proof_score < 65.0 else "Medium (25% Proof Weight)",
                    "Area": f"Strengthen Project Proof ({proof_score:.0f}/100)",
                    "Recommendation": "To maximize recruiter trust: " + "; ".join(proof_actions) + ".",
                }
            )

    dsa_solved = int(evaluation.get("dsa_solved", 0))
    dsa_target = int(evaluation.get("dsa_target", 100))
    dsa_score = subscores.get("DSA & Aptitude", 0.0)
    if dsa_solved < dsa_target:
        deficit = dsa_target - dsa_solved
        recs.append(
            {
                "Priority": "Medium (15% DSA Weight)" if dsa_score >= 60.0 else "High (15% DSA Weight)",
                "Area": f"DSA & Aptitude Gap ({dsa_solved}/{dsa_target} solved)",
                "Recommendation": (
                    f"Solve {deficit} more timed problems (focus on medium patterns & quantitative aptitude) "
                    f"to reach the {role_title} benchmark of {dsa_target}."
                ),
            }
        )

    if not evaluation.get("eligible", True):
        cgpa_gap = round(float(evaluation.get("min_cgpa", 7.0)) - float(evaluation.get("cgpa", 0.0)), 2)
        recs.append(
            {
                "Priority": "Critical (15% Academic Weight)",
                "Area": f"CGPA Below Cut-off (-{cgpa_gap:.2f})",
                "Recommendation": (
                    "Target off-campus startups and skill-first hackathons/internships that waive strict CGPA cut-offs, "
                    "and compensate with 3+ live deployed projects."
                ),
            }
        )

    if missing_bonus:
        recs.append(
            {
                "Priority": "Bonus Differentiator",
                "Area": f"Add {len(missing_bonus)} Bonus Skill(s)",
                "Recommendation": f"Stand out in shortlist reviews by adding {', '.join(missing_bonus[:3])} to a capstone project.",
            }
        )

    if not recs:
        recs.append(
            {
                "Priority": "Maintenance",
                "Area": "All Core Benchmarks Met",
                "Recommendation": "Profile meets or exceeds target benchmarks across all 4 pillars. Focus on timed mock interviews in Tab 2.",
            }
        )

    return recs


def generate_14_day_roadmap(evaluation: Dict[str, Any], role_title: str) -> List[Dict[str, str]]:
    """Generate a personalized day-by-day 14-day upskilling and project sprint plan."""
    missing_must: List[str] = evaluation.get("missing_must", [])
    missing_bonus: List[str] = evaluation.get("missing_bonus", [])
    subscores: Dict[str, float] = evaluation.get("subscores", {})
    dsa_gap = subscores.get("DSA & Aptitude", 100.0) < 80.0
    proof_gap = subscores.get("Project Proof", 100.0) < 80.0

    priority_skills = missing_must + missing_bonus
    if not priority_skills:
        priority_skills = ["System Design", "Unit Testing", "CI/CD"]

    roadmap: List[Dict[str, str]] = []

    # Days 1-6: Core missing skills closing
    for day in range(1, 7):
        skill = priority_skills[(day - 1) % len(priority_skills)]
        guide = SKILL_LEARNING_GUIDES.get(
            skill,
            f"Study core {skill} concepts, read official documentation, and build a small hands-on exercise.",
        )
        phase = "Phase 1: Core Skill Closure"
        if skill in missing_must:
            deliverable = f"Push a clean `{skill}` practice module + README notes to GitHub."
        else:
            deliverable = f"Complete a working `{skill}` integration snippet."
        roadmap.append(
            {
                "Day": f"Day {day}",
                "Phase": phase,
                "Focus": skill,
                "Action Plan": guide,
                "Deliverable": deliverable,
            }
        )

    # Days 7-10: Capstone Mini-Project & Deployment Proof
    top_gap_1 = priority_skills[0]
    top_gap_2 = priority_skills[1] if len(priority_skills) > 1 else top_gap_1
    roadmap.extend(
        [
            {
                "Day": "Day 7",
                "Phase": "Phase 2: Capstone Build",
                "Focus": f"{role_title} Mini-Project Architecture",
                "Action Plan": f"Design a focused portfolio project combining {top_gap_1} and {top_gap_2} with clear problem metrics.",
                "Deliverable": "Architecture diagram + initialized GitHub repo with clean folder layout.",
            },
            {
                "Day": "Day 8",
                "Phase": "Phase 2: Capstone Build",
                "Focus": f"Core Implementation ({top_gap_1})",
                "Action Plan": f"Implement the core {top_gap_1} pipeline/feature with proper error handling and logging.",
                "Deliverable": "Working local prototype passing sample test inputs.",
            },
            {
                "Day": "Day 9",
                "Phase": "Phase 2: Capstone Build",
                "Focus": "Testing & Quantified Benchmarking",
                "Action Plan": "Add automated tests and benchmark latency, accuracy, or throughput to produce resume-ready numbers.",
                "Deliverable": "Passing test suite + recorded benchmark metrics.",
            },
            {
                "Day": "Day 10",
                "Phase": "Phase 2: Deployment Proof",
                "Focus": "Live Cloud Hosting & README",
                "Action Plan": (
                    "Deploy live on Streamlit Cloud / Render / Vercel (or publish hardware demo video + schematic) and add screenshots."
                    if proof_gap
                    else "Polish live deployment URL, add architecture badge, and document edge-case handling."
                ),
                "Deliverable": "Public live demo URL + quantified resume bullets.",
            },
        ]
    )

    # Days 11-12: DSA & Quantitative Aptitude Sprint
    dsa_focus = "Timed DSA & Aptitude Sprint" if dsa_gap else "Company-Specific Problem Patterns"
    roadmap.extend(
        [
            {
                "Day": "Day 11",
                "Phase": "Phase 3: Interview Readiness",
                "Focus": dsa_focus,
                "Action Plan": "Solve 8 timed medium problems (Arrays, Sliding Window, Trees/SQL Joins) and log complexity trade-offs.",
                "Deliverable": "8 solved problems with clean time/space notes.",
            },
            {
                "Day": "Day 12",
                "Phase": "Phase 3: Interview Readiness",
                "Focus": "Quantitative Aptitude & Core CS/Domain",
                "Action Plan": "Complete a 45-minute aptitude & core fundamentals test (OS/DBMS/Stats/Control theory as per role).",
                "Deliverable": "Error log of weak concepts reviewed.",
            },
        ]
    )

    # Days 13-14: Resume Optimization & Mock Interviews
    roadmap.extend(
        [
            {
                "Day": "Day 13",
                "Phase": "Phase 4: Polish & Mock",
                "Focus": "ATS Resume Rewrite",
                "Action Plan": "Rewrite project bullets using Action Verb + Tech Stack + Quantified Metric format and re-run PlacementReady.",
                "Deliverable": "Updated PDF resume scoring >= 78/100.",
            },
            {
                "Day": "Day 14",
                "Phase": "Phase 4: Polish & Mock",
                "Focus": "Full Mock Interview Simulation",
                "Action Plan": "Complete 2 timed technical + behavioral mock rounds covering missing skills and project deep-dives.",
                "Deliverable": "Self-reviewed scorecard & final placement checklist.",
            },
        ]
    )

    return roadmap


def roadmap_to_markdown(roadmap: List[Dict[str, str]], role_title: str, evaluation: Dict[str, Any]) -> str:
    """Export the 14-day action plan as a clean downloadable Markdown study plan."""
    lines = [
        f"# PlacementReady — 14-Day Sprint Plan ({role_title})",
        "",
        f"- **Current Readiness Score:** {evaluation['total_score']}/100 ({evaluation['verdict']})",
        f"- **Eligibility Status:** {evaluation['eligibility_label']}",
        f"- **Missing Must-Have Skills:** {', '.join(evaluation['missing_must']) or 'None — Core complete!'}",
        f"- **Recommended Bonus Skills:** {', '.join(evaluation['missing_bonus']) or 'None'}",
        "",
        "## Day-by-Day Execution Schedule",
        "",
    ]
    for item in roadmap:
        lines.append(f"### {item['Day']} — {item['Focus']} ({item['Phase']})")
        lines.append(f"- **Action:** {item['Action Plan']}")
        lines.append(f"- **Deliverable:** {item['Deliverable']}")
        lines.append("")
    return "\n".join(lines)


def _call_gemini(prompt: str, api_key: Optional[str]) -> Optional[str]:
    """Safely invoke Gemini 2.5 Flash via google-genai; returns None on missing key or error."""
    if not api_key or not api_key.strip():
        return None
    try:
        from google import genai  # local import so app works cleanly even if library fails

        client = genai.Client(api_key=api_key.strip())
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        text = getattr(response, "text", None)
        return text.strip() if text else None
    except Exception:
        return None


def _extract_json_block(raw_text: str) -> Any:
    """Extract JSON payload from markdown-fenced or plain LLM response."""
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned)
    if fence_match:
        cleaned = fence_match.group(1).strip()
    return json.loads(cleaned)


def _resolve_role_key(role_key: Optional[str], role_title: str) -> str:
    """Resolve a canonical role key from explicit key or role title."""
    if role_key and role_key in ROLE_PROFILES:
        return role_key
    lower_title = (role_title or "").lower()
    for key, profile in ROLE_PROFILES.items():
        if key.lower() == lower_title or profile["title"].lower() == lower_title:
            return key
    if "analyst" in lower_title:
        return "Data/Business Analyst"
    if "ai" in lower_title or "ml" in lower_title:
        return "AI/ML Engineer"
    if "robot" in lower_title or "automation" in lower_title:
        return "Automation & Robotics Engineer"
    return "SDE"


def generate_interview_questions(
    role_title: str,
    missing_skills: List[str],
    matched_skills: List[str],
    api_key: Optional[str] = None,
    role_key: Optional[str] = None,
    question_seed: int = 0,
) -> Tuple[List[Dict[str, Any]], str]:
    """
    Generate 3 targeted interview questions from the structured bank (or live Gemini when connected).
    Returns (questions_list, engine_used_label).
    """
    resolved_role = _resolve_role_key(role_key, role_title)
    probe_skills = missing_skills[:3] if missing_skills else []

    if api_key and api_key.strip():
        prompt = (
            f"You are a senior campus technical interviewer hiring for '{role_title}'.\n"
            f"Candidate's verified skills: {', '.join(matched_skills) or 'General engineering'}.\n"
            f"Candidate's missing/gap skills to probe: {', '.join(probe_skills) or 'Role core depth'}.\n\n"
            "Generate exactly 3 targeted interview questions (2 technical probing the missing/core skills, "
            "1 behavioral/project-deep-dive). Return ONLY valid JSON array of 3 objects with keys: "
            '"topic", "type", "question", "hint", "expected_keywords" (array of 5-8 short keywords), "model_answer".'
        )
        ai_raw = _call_gemini(prompt, api_key)
        if ai_raw:
            try:
                parsed = _extract_json_block(ai_raw)
                if isinstance(parsed, list) and len(parsed) >= 3:
                    cleaned_qs: List[Dict[str, Any]] = []
                    for idx, item in enumerate(parsed[:3]):
                        cleaned_qs.append(
                            {
                                "id": f"ai_{idx}",
                                "topic": str(item.get("topic", "Core Skill")),
                                "type": str(item.get("type", "Technical")),
                                "difficulty": str(item.get("difficulty", "Medium")),
                                "question": str(item.get("question", "")),
                                "hint": str(item.get("hint", "Structure your answer with trade-offs and a concrete example.")),
                                "expected_keywords": [str(k).lower() for k in item.get("expected_keywords", []) if str(k).strip()],
                                "model_answer": str(item.get("model_answer", "")),
                            }
                        )
                    if all(q["question"] for q in cleaned_qs):
                        return cleaned_qs, "External AI Connected: Gemini 2.5 Flash"
            except Exception:
                pass

    # Structured Question Bank Selection (Local Rule-Based Engine)
    tech_bank = [q for q in STRUCTURED_INTERVIEW_BANK if not q["type"].startswith("Behavioral")]
    beh_bank = [q for q in STRUCTURED_INTERVIEW_BANK if q["type"].startswith("Behavioral")]

    selected: List[Dict[str, Any]] = []
    used_ids: set[str] = set()

    # 1. Prioritize bank questions matching missing skills (preferring selected role)
    for skill in probe_skills:
        if len(selected) >= 2:
            break
        skill_matches = [
            q for q in tech_bank
            if q["topic"].lower() == skill.lower() and q["id"] not in used_ids
        ]
        # Prefer matching role first, and role-specific questions before generic multi-role ones
        skill_matches.sort(key=lambda q: (0 if resolved_role in q["roles"] else 1, len(q["roles"])))
        if skill_matches:
            pick = skill_matches[question_seed % len(skill_matches)]
            selected.append(dict(pick))
            used_ids.add(pick["id"])
        else:
            # Structured fallback entry for niche/custom JD skills not yet in bank
            selected.append(
                {
                    "id": f"gap_{skill.lower().replace(' ', '_')}",
                    "roles": [resolved_role],
                    "topic": skill,
                    "type": f"Technical — Gap Probe ({resolved_role})",
                    "difficulty": "Medium",
                    "question": (
                        f"For a {role_title} role, {skill} is a key requirement missing from your current profile. "
                        f"Explain how {skill} works in practice, one major failure mode or trade-off, and how you would apply it in a project."
                    ),
                    "hint": f"Define {skill} clearly, explain a concrete trade-off or bottleneck, and give a real project use case.",
                    "expected_keywords": [
                        skill.lower(),
                        "trade-off",
                        "architecture",
                        "performance",
                        "latency",
                        "error",
                        "test",
                        "project",
                    ],
                    "model_answer": (
                        f"A strong {role_title} answer defines {skill}'s core mechanism, explains when to use it versus alternatives, "
                        f"identifies a realistic failure mode (e.g., validation, latency, or scaling), and describes a measurable project integration."
                    ),
                }
            )

    # 2. Fill up to 2 technical questions from role-specific entries in the structured bank
    role_tech_pool = [
        q for q in tech_bank
        if resolved_role in q["roles"] and q["id"] not in used_ids
    ]
    if not role_tech_pool:
        role_tech_pool = [q for q in tech_bank if q["id"] not in used_ids]

    if role_tech_pool:
        rotated_pool = role_tech_pool[question_seed % len(role_tech_pool):] + role_tech_pool[:question_seed % len(role_tech_pool)]
        for q in rotated_pool:
            if len(selected) >= 2:
                break
            selected.append(dict(q))
            used_ids.add(q["id"])

    # 3. Add 1 structured Behavioral / STAR question from bank
    if beh_bank:
        beh_pick = beh_bank[question_seed % len(beh_bank)]
        selected.append(dict(beh_pick))

    return selected, "Structured Question Bank (Local Rule-Based Engine — No External AI Connected)"


def evaluate_interview_answer(
    question_obj: Dict[str, Any],
    user_answer: str,
    role_title: str,
    api_key: Optional[str] = None,
) -> Tuple[Dict[str, Any], str]:
    """
    Transparent evaluation assessing Keyword Relevance (40%), Answer Completeness (35%), and Clarity (25%).
    Uses local rule-based rubric by default (or live Gemini when API key is connected and succeeds).
    """
    answer = (user_answer or "").strip()
    expected_keywords = [str(k).lower() for k in question_obj.get("expected_keywords", []) if str(k).strip()]
    model_answer_default = str(
        question_obj.get("model_answer")
        or f"State the core mechanism behind {question_obj['topic']}, compare a trade-off, and cite a measurable project outcome."
    )

    if len(answer) < 12 or len(answer.split()) < 4:
        return (
            {
                "score": 1.0,
                "keyword_score": 0.0,
                "completeness_score": 1.0,
                "clarity_score": 2.0,
                "matched_keywords": [],
                "missing_keywords": expected_keywords[:5],
                "worked": "Attempted the prompt.",
                "missing": "Answer is too short (< 4 words) to evaluate technical accuracy, completeness, or structure.",
                "improvement_suggestions": [
                    "Write 3–5 clear sentences (50–120 words) covering the core mechanism, trade-offs, and an example.",
                    f"Include key domain concepts such as: {', '.join(expected_keywords[:4]) or question_obj['topic']}.",
                ],
                "model_answer": model_answer_default,
            },
            "Local Input Validation Guard (No External AI Connected)",
        )

    if api_key and api_key.strip():
        prompt = (
            f"You are evaluating a campus candidate interviewing for '{role_title}'.\n"
            f"Topic: {question_obj['topic']}\n"
            f"Question: {question_obj['question']}\n"
            f"Expected Concepts: {', '.join(expected_keywords)}\n"
            f"Candidate Answer: {answer}\n\n"
            "Return ONLY valid JSON with keys: "
            '"score" (number 1-10), "keyword_score" (0-10), "completeness_score" (0-10), "clarity_score" (0-10), '
            '"worked" (1-2 sentences), "missing" (1-2 sentences), '
            '"improvement_suggestions" (array of 2-3 concise action items), "model_answer" (3-4 concise sentences).'
        )
        ai_raw = _call_gemini(prompt, api_key)
        if ai_raw:
            try:
                parsed = _extract_json_block(ai_raw)
                score = round(max(1.0, min(10.0, float(parsed.get("score", 7.0)))), 1)
                lower_ans = answer.lower()
                matched_kw = [kw for kw in expected_keywords if kw in lower_ans]
                missing_kw = [kw for kw in expected_keywords if kw not in lower_ans]
                return (
                    {
                        "score": score,
                        "keyword_score": round(max(0.0, min(10.0, float(parsed.get("keyword_score", score)))), 1),
                        "completeness_score": round(max(0.0, min(10.0, float(parsed.get("completeness_score", score)))), 1),
                        "clarity_score": round(max(0.0, min(10.0, float(parsed.get("clarity_score", score)))), 1),
                        "matched_keywords": matched_kw,
                        "missing_keywords": missing_kw[:5],
                        "worked": str(parsed.get("worked", "")),
                        "missing": str(parsed.get("missing", "")),
                        "improvement_suggestions": [
                            str(s) for s in parsed.get("improvement_suggestions", []) if str(s).strip()
                        ] or ["Review the model answer and tighten delivery with concrete metrics."],
                        "model_answer": str(parsed.get("model_answer", model_answer_default)),
                    },
                    "External AI Connected: Gemini 2.5 Flash",
                )
            except Exception:
                pass

    # --- Transparent Local Rule-Based Rubric (40% Keyword Relevance + 35% Completeness + 25% Clarity) ---
    lower_ans = answer.lower()
    words = re.findall(r"[A-Za-z0-9_+#./-]+", answer)
    word_count = len(words)
    sentences = [s.strip() for s in re.split(r"[.!?\n]+", answer) if len(s.strip().split()) >= 3]
    sentence_count = len(sentences)

    # 1. Keyword Relevance (0-10)
    topic_terms = [t.strip().lower() for t in re.split(r"[\s/&,-]+", question_obj["topic"]) if len(t) > 2]
    search_pool = list(dict.fromkeys(expected_keywords + topic_terms))
    matched_kw = [kw for kw in search_pool if kw in lower_ans]
    missing_kw = [kw for kw in expected_keywords if kw not in lower_ans]

    if expected_keywords:
        # Hitting 5+ expected keywords (or >= 55% of pool) earns full keyword marks
        target_kw_hits = max(3, min(5, len(expected_keywords)))
        kw_ratio = min(1.0, len(matched_kw) / target_kw_hits)
        keyword_score = round(kw_ratio * 10.0, 1)
    else:
        keyword_score = 7.0 if any(t in lower_ans for t in topic_terms) else 3.0

    # 2. Answer Completeness (0-10): Depth + Trade-off/Reasoning + Concrete Example/Metrics
    has_reasoning = any(
        w in lower_ans
        for w in [
            "because",
            "trade-off",
            "tradeoff",
            "whereas",
            "instead",
            "vs",
            "however",
            "therefore",
            "bottleneck",
            "advantage",
            "limitation",
            "prevents",
            "ensures",
        ]
    )
    has_metric = bool(re.search(r"\b\d+\s*(%|ms|s|sec|seconds|x|users|queries|requests|mb|fps|accuracy|f1)\b", lower_ans))
    has_example = any(
        w in lower_ans
        for w in ["project", "built", "deployed", "implemented", "example", "for instance", "e.g.", "when i", "situation", "result"]
    )
    depth_pts = 4.0 if word_count >= 45 else (2.8 if word_count >= 25 else 1.5)
    reasoning_pts = 3.0 if has_reasoning else 0.5
    grounding_pts = 3.0 if (has_metric and has_example) else (2.0 if (has_metric or has_example) else 0.5)
    completeness_score = round(min(10.0, depth_pts + reasoning_pts + grounding_pts), 1)

    # 3. Clarity & Structure (0-10): Multi-sentence flow + Connectors + Balanced Length
    has_structure_markers = any(
        w in lower_ans
        for w in ["first", "second", "finally", "then", "step", "1.", "2.", "-", "situation", "task", "action", "result", "so that"]
    )
    sentence_pts = 4.0 if sentence_count >= 3 else (2.8 if sentence_count == 2 else 1.2)
    flow_pts = 3.0 if has_structure_markers else 1.4
    if 30 <= word_count <= 180:
        concise_pts = 3.0
    elif 15 <= word_count < 30 or 180 < word_count <= 260:
        concise_pts = 2.0
    else:
        concise_pts = 1.0
    clarity_score = round(min(10.0, sentence_pts + flow_pts + concise_pts), 1)

    overall_score = round(
        max(1.0, min(10.0, 0.40 * keyword_score + 0.35 * completeness_score + 0.25 * clarity_score)),
        1,
    )

    worked_parts: List[str] = []
    missing_parts: List[str] = []
    suggestions: List[str] = []

    if keyword_score >= 7.0:
        worked_parts.append(f"Strong domain relevance—referenced key concepts ({', '.join(matched_kw[:4])}).")
    elif matched_kw:
        worked_parts.append(f"Mentioned relevant concepts ({', '.join(matched_kw[:3])}).")
        missing_parts.append("Key technical terminology from the role rubric is underrepresented.")
        suggestions.append(f"Explicitly incorporate core terms: {', '.join(missing_kw[:4])}.")
    else:
        missing_parts.append(f"Missed core technical keywords expected for {question_obj['topic']}.")
        suggestions.append(f"Anchor your answer using domain terms: {', '.join(missing_kw[:4]) or question_obj['topic']}.")

    if has_reasoning:
        worked_parts.append("Included clear causal reasoning or engineering trade-offs.")
    else:
        missing_parts.append("Missing architectural 'why' or trade-off comparison.")
        suggestions.append("Explain *why* you chose this approach and what trade-off (latency, memory, cost, or complexity) it addresses.")

    if has_metric or has_example:
        worked_parts.append("Grounded the response with practical context or measurable outcomes.")
    else:
        missing_parts.append("Lacks a concrete project example or quantified impact.")
        suggestions.append("Close with a 1-sentence example from your work (e.g., 'cut p95 latency by 35%' or 'improved F1 to 0.89').")

    if sentence_count < 2 or word_count < 30:
        missing_parts.append("Too brief for an interview-grade explanation.")
        suggestions.append("Structure your response into 3–4 crisp sentences (Definition -> Mechanism/Trade-off -> Project Result).")
    elif clarity_score >= 7.5:
        worked_parts.append("Well-structured, concise multi-sentence delivery.")

    if not suggestions:
        suggestions.append("Great alignment! Practice delivering this aloud in under 90 seconds while keeping the same metrics.")

    return (
        {
            "score": overall_score,
            "keyword_score": keyword_score,
            "completeness_score": completeness_score,
            "clarity_score": clarity_score,
            "matched_keywords": matched_kw,
            "missing_keywords": missing_kw[:5],
            "worked": " ".join(worked_parts) if worked_parts else "Attempted to address the prompt.",
            "missing": " ".join(missing_parts) if missing_parts else "No major structural gaps detected.",
            "improvement_suggestions": suggestions,
            "model_answer": model_answer_default,
        },
        "Transparent Rule-Based Rubric Evaluator (Local Engine — No External AI Connected)",
    )


def rewrite_resume_bullet(
    weak_bullet: str,
    target_role: str,
    api_key: Optional[str] = None,
) -> Tuple[List[str], str]:
    """Convert a weak project bullet into 3 ATS-ready, quantified action-verb bullets."""
    cleaned = (weak_bullet or "").strip()
    if not cleaned:
        return (["Enter a project description above to generate ATS-optimized bullets."], "Local Input Validation Guard")

    if api_key and api_key.strip():
        prompt = (
            f"You are an expert ATS resume coach for a '{target_role}' campus applicant.\n"
            f"Weak project bullet: \"{cleaned}\"\n\n"
            "Rewrite this into 3 distinct, high-impact, ATS-ready resume bullets starting with strong action verbs "
            "(Engineered, Architected, Automated, Optimized) and adding realistic placeholder metrics [X%] where numbers are missing. "
            "Return ONLY a JSON array of 3 strings."
        )
        ai_raw = _call_gemini(prompt, api_key)
        if ai_raw:
            try:
                parsed = _extract_json_block(ai_raw)
                if isinstance(parsed, list) and len(parsed) >= 2:
                    return ([str(x) for x in parsed[:3]], "External AI Connected: Gemini 2.5 Flash")
            except Exception:
                pass

    # Smart deterministic ATS bullet rewriter
    matched = match_skills_in_text(cleaned)
    tech_phrase = ", ".join(matched[:3]) if matched else f"{target_role} core stack"
    core_subject = re.sub(
        r"^(i\s+)?(made|worked on|created|built|did|developed)\s+(a|an|the)?\s*",
        "",
        cleaned.rstrip("."),
        flags=re.IGNORECASE,
    ).strip()
    if not core_subject:
        core_subject = "campus software module"

    bullets = [
        (
            f"Engineered {core_subject} using {tech_phrase}, automating core workflows and reducing manual processing time by [35%] across [150+] test runs."
        ),
        (
            f"Architected a modular, production-ready {core_subject} with input validation and automated test coverage, improving response reliability to [99.2%] under peak campus demo load."
        ),
        (
            f"Deployed {core_subject} with documented REST/CLI interfaces and reproducible setup scripts, enabling seamless peer testing and cutting onboarding latency by [40%]."
        ),
    ]
    return bullets, "Rule-Based ATS Bullet Optimizer (Local Engine — No External AI Connected)"


def _safe_float(val: Any, default: float) -> float:
    try:
        parsed = float(val)
        return default if pd.isna(parsed) else parsed
    except (TypeError, ValueError):
        return default


def _safe_int(val: Any, default: int) -> int:
    try:
        parsed = float(val)
        return default if pd.isna(parsed) else int(round(parsed))
    except (TypeError, ValueError):
        return default


def evaluate_cohort_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Run the deterministic scoring engine over every student row in a batch cohort CSV/dataset."""
    rows: List[Dict[str, Any]] = []
    has_proof_col = "Has_Proof" in df.columns

    for idx, record in df.iterrows():
        role_name = str(record.get("Target_Role", "SDE") or "SDE").strip()
        if role_name not in ROLE_PROFILES:
            role_name = "SDE"
        profile = ROLE_PROFILES[role_name]

        cgpa = max(0.0, min(10.0, _safe_float(record.get("CGPA", 7.0), 7.0)))
        dsa_solved = max(0, _safe_int(record.get("DSA_Solved", 50), 50))
        deployed_projects = max(0, _safe_int(record.get("Deployed_Projects", 1), 1))

        raw_skills = record.get("Skills")
        raw_resume = record.get("Resume_Text")
        skills_str = "" if pd.isna(raw_skills) else str(raw_skills)
        resume_str = "" if pd.isna(raw_resume) else str(raw_resume)
        base_text = skills_str.strip() or resume_str.strip()

        if has_proof_col and not pd.isna(record.get("Has_Proof")):
            has_proof_flag = str(record.get("Has_Proof")).strip().lower() in {"true", "1", "yes"}
            eval_text = f"{base_text} GitHub deployed live" if has_proof_flag else base_text
        else:
            eval_text = base_text
            lower_eval = eval_text.lower()
            has_proof_flag = any(kw in lower_eval for kw in PROOF_KEYWORDS)

        res = evaluate_readiness(
            resume_text=eval_text,
            cgpa=cgpa,
            dsa_solved=dsa_solved,
            deployed_projects=deployed_projects,
            role_profile=profile,
        )

        raw_id = record.get("Student_ID")
        student_id = f"STU-{idx + 1:03d}" if (raw_id is None or pd.isna(raw_id) or not str(raw_id).strip()) else str(raw_id).strip()
        raw_name = record.get("Name")
        student_name = f"Student {idx + 1}" if (raw_name is None or pd.isna(raw_name) or not str(raw_name).strip()) else str(raw_name).strip()
        raw_dept = record.get("Department")
        dept_name = "General" if (raw_dept is None or pd.isna(raw_dept) or not str(raw_dept).strip()) else str(raw_dept).strip()

        rows.append(
            {
                "Student_ID": student_id,
                "Name": student_name,
                "Department": dept_name,
                "Target_Role": role_name,
                "CGPA": round(cgpa, 2),
                "DSA_Solved": dsa_solved,
                "Deployed_Projects": deployed_projects,
                "Readiness_Score": res["total_score"],
                "Verdict": res["verdict"],
                "Eligible": res["eligible"],
                "Missing_Must_Count": len(res["missing_must"]),
                "Missing_Skills": ", ".join(res["missing_must"]),
                "Has_Proof": has_proof_flag,
            }
        )
    return pd.DataFrame(rows)


def recommend_tpo_interventions(scored_df: pd.DataFrame) -> List[Dict[str, str]]:
    """Derive actionable campus workshop recommendations from cohort bottlenecks."""
    if scored_df.empty:
        return []

    skill_counts: Dict[str, int] = {}
    skill_depts: Dict[str, List[str]] = {}
    for _, row in scored_df.iterrows():
        dept = str(row.get("Department", "All Branches"))
        tokens = [s.strip() for s in str(row.get("Missing_Skills", "")).split(",") if s.strip()]
        for skill in tokens:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
            skill_depts.setdefault(skill, []).append(dept)

    sorted_gaps = sorted(skill_counts.items(), key=lambda kv: kv[1], reverse=True)
    interventions: List[Dict[str, str]] = []

    for skill, count in sorted_gaps[:4]:
        pct = round((count / len(scored_df)) * 100, 1)
        affected_depts = pd.Series(skill_depts.get(skill, [])).value_counts().head(2).index.tolist()
        dept_label = ", ".join(affected_depts) if affected_depts else "All Branches"
        interventions.append(
            {
                "Skill Bottleneck": skill,
                "Students Affected": f"{count} / {len(scored_df)} ({pct}%)",
                "Priority Departments": dept_label,
                "Recommended Campus Intervention": (
                    f"Run a 2-day hands-on '{skill} Bootcamp' with mandatory GitHub mini-deliverable before Day-0 drives."
                ),
            }
        )

    low_proof_count = int((~scored_df["Has_Proof"]).sum()) if "Has_Proof" in scored_df.columns else 0
    if low_proof_count > 0:
        interventions.append(
            {
                "Skill Bottleneck": "Deployment & GitHub Proof Deficit",
                "Students Affected": f"{low_proof_count} / {len(scored_df)} ({round(low_proof_count / len(scored_df) * 100, 1)}%)",
                "Priority Departments": "Campus-Wide",
                "Recommended Campus Intervention": (
                    "Host a 3-hour 'Deploy Your Project Live' clinic (Streamlit Cloud, Render, Docker, README metrics)."
                ),
            }
        )

    return interventions
