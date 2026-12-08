"""Realistic campus job descriptions, sample student resumes, and cohort data for PlacementReady."""

from typing import Dict, List, Any

ROLE_PROFILES: Dict[str, Dict[str, Any]] = {
    "SDE": {
        "title": "Software Development Engineer (SDE)",
        "company_archetype": "Product Engineering & Cloud SaaS Campus Recruiters",
        "min_cgpa": 7.0,
        "dsa_target": 150,
        "project_target": 2,
        "must_have_skills": [
            "Python",
            "Java",
            "Data Structures & Algorithms",
            "SQL",
            "Git",
            "REST API",
            "React",
            "System Design",
        ],
        "bonus_skills": [
            "Docker",
            "AWS",
            "TypeScript",
            "Redis",
            "CI/CD",
            "Unit Testing",
        ],
        "benchmarks": {
            "Technical Skills": 82,
            "Project Proof": 80,
            "DSA & Aptitude": 80,
            "Academic Eligibility": 85,
        },
        "jd_text": (
            "Role: Software Development Engineer (Campus Hire 2026)\n"
            "Eligibility: B.Tech / B.E. with minimum 7.0 CGPA and strong problem-solving fundamentals.\n\n"
            "Must-Have Qualifications:\n"
            "- Proficiency in Python or Java and strong foundation in Data Structures & Algorithms.\n"
            "- Experience building full-stack web services using REST APIs, SQL databases, and React.\n"
            "- Version control with Git and foundational System Design / OOP concepts.\n\n"
            "Preferred / Bonus Skills:\n"
            "- Containerization with Docker, cloud deployment on AWS, TypeScript, Redis caching, "
            "CI/CD pipelines, and automated Unit Testing."
        ),
    },
    "Data/Business Analyst": {
        "title": "Data / Business Analyst",
        "company_archetype": "FinTech, E-Commerce & Management Consulting Analytics Teams",
        "min_cgpa": 6.5,
        "dsa_target": 75,
        "project_target": 2,
        "must_have_skills": [
            "SQL",
            "Python",
            "Excel",
            "Power BI",
            "Tableau",
            "Statistics",
            "Data Cleaning",
            "Data Visualization",
        ],
        "bonus_skills": [
            "A/B Testing",
            "Pandas",
            "ETL",
            "Forecasting",
            "BigQuery",
            "Storytelling",
        ],
        "benchmarks": {
            "Technical Skills": 80,
            "Project Proof": 78,
            "DSA & Aptitude": 75,
            "Academic Eligibility": 80,
        },
        "jd_text": (
            "Role: Campus Data & Business Analyst\n"
            "Eligibility: Minimum 6.5 CGPA across all branches with strong quantitative aptitude.\n\n"
            "Must-Have Qualifications:\n"
            "- Advanced SQL querying (joins, window functions, CTEs) and Python for data analysis.\n"
            "- Proficiency in Excel modeling and BI dashboards in Power BI or Tableau.\n"
            "- Solid grasp of Statistics, Data Cleaning, and executive Data Visualization.\n\n"
            "Preferred / Bonus Skills:\n"
            "- Experience with Pandas, A/B Testing, ETL workflows, Forecasting, BigQuery, "
            "and business Storytelling."
        ),
    },
    "AI/ML Engineer": {
        "title": "AI / ML Engineer",
        "company_archetype": "Applied AI Labs, Generative AI Startups & R&D Centers",
        "min_cgpa": 7.5,
        "dsa_target": 120,
        "project_target": 3,
        "must_have_skills": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "PyTorch",
            "Scikit-learn",
            "Pandas",
            "SQL",
            "NLP",
        ],
        "bonus_skills": [
            "LLM",
            "RAG",
            "Docker",
            "FastAPI",
            "MLOps",
            "Vector Database",
        ],
        "benchmarks": {
            "Technical Skills": 85,
            "Project Proof": 85,
            "DSA & Aptitude": 78,
            "Academic Eligibility": 85,
        },
        "jd_text": (
            "Role: Associate AI / Machine Learning Engineer\n"
            "Eligibility: 7.5+ CGPA in CS/AI/ECE with deployed ML/AI project portfolio.\n\n"
            "Must-Have Qualifications:\n"
            "- Strong Python engineering along with Pandas, Scikit-learn, and SQL.\n"
            "- Solid understanding of Machine Learning, Deep Learning, PyTorch, and NLP pipelines.\n\n"
            "Preferred / Bonus Skills:\n"
            "- Hands-on experience building LLM and RAG applications, FastAPI model serving, "
            "Docker, MLOps tracking, and Vector Databases."
        ),
    },
    "Automation & Robotics Engineer": {
        "title": "Automation & Robotics Engineer",
        "company_archetype": "Smart Manufacturing, Autonomous Systems & Mechatronics Leaders",
        "min_cgpa": 7.0,
        "dsa_target": 60,
        "project_target": 2,
        "must_have_skills": [
            "Python",
            "C++",
            "ROS",
            "Control Systems",
            "Embedded Systems",
            "PLC",
            "Computer Vision",
            "Linux",
        ],
        "bonus_skills": [
            "PID",
            "SLAM",
            "MATLAB",
            "Arduino",
            "Docker",
            "MQTT",
        ],
        "benchmarks": {
            "Technical Skills": 82,
            "Project Proof": 82,
            "DSA & Aptitude": 72,
            "Academic Eligibility": 82,
        },
        "jd_text": (
            "Role: Graduate Automation & Robotics Engineer\n"
            "Eligibility: B.Tech in Mechatronics/ECE/Mechanical/CSE with >= 7.0 CGPA.\n\n"
            "Must-Have Qualifications:\n"
            "- Programming in Python and C++ on Linux environments.\n"
            "- Working knowledge of ROS / ROS2, Control Systems, Embedded Systems, PLC programming, "
            "and Computer Vision.\n\n"
            "Preferred / Bonus Skills:\n"
            "- PID tuning, SLAM navigation, MATLAB/Simulink, Arduino/STM32 prototyping, "
            "MQTT telemetry, and Docker."
        ),
    },
}

SAMPLE_STUDENT_PROFILES: Dict[str, Dict[str, Any]] = {
    "Aarav Sharma — Final Year CSE (SDE Aspirant)": {
        "target_role": "SDE",
        "cgpa": 8.1,
        "dsa_solved": 115,
        "deployed_projects": 2,
        "resume_text": (
            "AARAV SHARMA\n"
            "B.Tech Computer Science & Engineering (2026) | CGPA: 8.1/10\n"
            "GitHub: https://github.com/aarav-sharma-dev | Portfolio: https://aarav.vercel.app\n\n"
            "TECHNICAL SKILLS\n"
            "Languages: Python, Java, JavaScript, SQL\n"
            "Web & Tools: React, Node.js, Git, HTML/CSS, MongoDB\n"
            "Core CS: Data Structures & Algorithms, DBMS, Operating Systems\n\n"
            "PROJECTS\n"
            "1. CampusRide — Peer Carpooling Web App (Live on Vercel | GitHub)\n"
            "- Built a React frontend and Node.js backend with SQL ride-matching queries serving 180+ beta students.\n"
            "- Reduced page load latency by 32% using pagination and indexed database lookups.\n\n"
            "2. SmartLibrary Queue Tracker (GitHub)\n"
            "- Developed a seat availability tracker in Python and SQLite for campus reading rooms.\n"
            "- Integrated automated email alerts for waitlist openings.\n\n"
            "ACHIEVEMENTS & CODING\n"
            "- Solved 115+ problems across LeetCode and HackerRank in Python and Java.\n"
            "- Finalist at Smart Campus Hackathon 2025."
        ),
    },
    "Priya Nair — Final Year AI & DS (AI/ML Aspirant)": {
        "target_role": "AI/ML Engineer",
        "cgpa": 8.6,
        "dsa_solved": 130,
        "deployed_projects": 3,
        "resume_text": (
            "PRIYA NAIR\n"
            "B.Tech Artificial Intelligence & Data Science | CGPA: 8.6/10\n"
            "GitHub: github.com/priyanair-ai | HuggingFace: huggingface.co/priyanair\n\n"
            "SKILLS\n"
            "Python, Machine Learning, Deep Learning, PyTorch, Scikit-learn, Pandas, SQL, NLP, FastAPI, Docker, RAG, LLM\n\n"
            "PROJECTS\n"
            "1. Academic Policy RAG Assistant (Deployed on Streamlit Cloud & Docker)\n"
            "- Engineered an LLM + RAG chatbot over 400+ university PDF circulars using FastAPI and FAISS vector database.\n"
            "- Cut student query resolution time from 2 days to 4 seconds with 91% retrieval precision.\n\n"
            "2. Predictive Dropout Risk Classifier (GitHub | Live Demo)\n"
            "- Trained Scikit-learn and PyTorch models on anonymized attendance and LMS logs (0.89 F1-score).\n\n"
            "3. Lecture Summarizer NLP Pipeline (GitHub)\n"
            "- Built transformer-based summarization microservice deployed via Docker containers."
        ),
    },
    "Rohan Verma — 3rd Year ECE (Automation & Robotics)": {
        "target_role": "Automation & Robotics Engineer",
        "cgpa": 6.8,
        "dsa_solved": 35,
        "deployed_projects": 1,
        "resume_text": (
            "ROHAN VERMA\n"
            "B.Tech Electronics & Communication Engineering | CGPA: 6.8/10\n\n"
            "SKILLS\n"
            "Python, C++, Arduino, Embedded Systems, MATLAB, Linux\n\n"
            "PROJECTS\n"
            "1. Line Following Warehouse Bot (College Lab Prototype)\n"
            "- Built a differential-drive robot using Arduino Uno and IR sensors for lab demo.\n"
            "- Wrote motor control loop in C++ and tested basic obstacle avoidance."
        ),
    },
}

SAMPLE_WEAK_BULLETS: List[str] = [
    "Made a weather app using React and API for college project.",
    "Worked on a machine learning model to predict house prices using python.",
    "Created a SQL database for library management system in my 4th semester.",
    "Built a robot car using Arduino and sensors for a tech fest.",
]

STRUCTURED_INTERVIEW_BANK: List[Dict[str, Any]] = [
    # --- SDE ---
    {
        "id": "sde_sys_1",
        "roles": ["SDE"],
        "topic": "System Design",
        "type": "Technical — Architecture",
        "difficulty": "Medium",
        "question": "If your campus project suddenly grew from 100 to 50,000 concurrent users, what bottlenecks would appear first and how would you redesign caching, database indexing, and API rate limiting?",
        "hint": "Cover read/write bottlenecks, Redis cache-aside with TTL, B-tree/composite DB indexes, and token-bucket rate limiting.",
        "expected_keywords": ["cache", "redis", "index", "database", "rate limit", "load balancer", "horizontal", "latency", "ttl", "connection pool"],
        "model_answer": "Database connections and unindexed read queries saturate first. I would add composite indexes on high-cardinality filter columns, introduce a Redis cache-aside layer with TTL for hot reads, enforce token-bucket rate limiting at the API gateway, and horizontally scale stateless backend replicas behind a load balancer.",
    },
    {
        "id": "sde_rest_1",
        "roles": ["SDE", "AI/ML Engineer"],
        "topic": "REST API",
        "type": "Technical — Backend",
        "difficulty": "Medium",
        "question": "How do you design an idempotent REST API endpoint for a critical campus workflow like fee payment or seat booking, including HTTP status codes and schema validation?",
        "hint": "Discuss Idempotency-Key headers, PUT vs POST, atomic DB transactions, and 400/409/422/500 status codes.",
        "expected_keywords": ["idempotent", "idempotency", "status code", "409", "422", "400", "validation", "transaction", "post", "put", "retry"],
        "model_answer": "Accept a client-generated Idempotency-Key header on POST requests, store the key with a unique constraint inside an atomic database transaction, and return the cached outcome on retries. Validate request payloads early with strict schemas (422/400) and return 409 Conflict for duplicate seat claims.",
    },
    {
        "id": "sde_dsa_1",
        "roles": ["SDE", "AI/ML Engineer"],
        "topic": "Data Structures & Algorithms",
        "type": "Technical — Problem Solving",
        "difficulty": "Medium",
        "question": "How would you detect and merge overlapping campus interview time slots efficiently, and what are the time and space complexity trade-offs?",
        "hint": "Sort intervals by start time, iterate once to merge, and compare O(n log n) time vs O(n) output space.",
        "expected_keywords": ["sort", "interval", "o(n log n)", "o(n)", "time complexity", "space complexity", "merge", "overlap", "greedy"],
        "model_answer": "Sort the intervals by start time in O(n log n), then perform a single linear scan comparing each interval's start against the previous merged interval's end. If it overlaps, update the end to max(end1, end2); otherwise append it. Total time is O(n log n) and auxiliary space is O(n) for the output.",
    },
    {
        "id": "sde_react_1",
        "roles": ["SDE"],
        "topic": "React",
        "type": "Technical — Frontend",
        "difficulty": "Medium",
        "question": "In a React dashboard displaying live placement drive updates, what causes unnecessary re-renders and how do you optimize state management and rendering performance?",
        "hint": "Mention lifting state appropriately, key props, useMemo/useCallback/React.memo, debouncing, and pagination.",
        "expected_keywords": ["re-render", "state", "useeffect", "usememo", "usecallback", "memo", "key", "virtual", "debounce", "props"],
        "model_answer": "Unnecessary re-renders happen when parent state changes cascade down or inline callbacks break shallow prop equality. I localize state near leaf components, use stable unique keys on lists, debounce search inputs, and selectively apply React.memo or useMemo for expensive derived tables.",
    },
    {
        "id": "sde_docker_1",
        "roles": ["SDE", "AI/ML Engineer", "Automation & Robotics Engineer"],
        "topic": "Docker",
        "type": "Technical — DevOps",
        "difficulty": "Medium",
        "question": "Why does 'it works on my machine' happen in team projects, and how do Docker multi-stage builds and layer caching solve image size and reproducibility issues?",
        "hint": "Explain OS/dependency drift, Dockerfile instruction ordering, multi-stage builder vs slim runtime, and pinned versions.",
        "expected_keywords": ["container", "image", "multi-stage", "layer", "cache", "requirements", "reproducible", "environment", "slim", "dependencies"],
        "model_answer": "Environment drift comes from mismatched system libraries, Python/Node versions, and implicit global packages. Docker pins the OS and dependencies in a Dockerfile; copying dependency manifests before application code preserves layer caching, while multi-stage builds strip build compilers from the final slim runtime image.",
    },
    {
        "id": "sde_git_1",
        "roles": ["SDE"],
        "topic": "Git",
        "type": "Technical — Collaboration",
        "difficulty": "Easy",
        "question": "A teammate accidentally committed an API key or broken migration to a shared branch. How do you recover safely with Git without rewriting shared history recklessly?",
        "hint": "Compare git revert vs git reset, mention secret rotation, and .gitignore + pre-commit checks.",
        "expected_keywords": ["revert", "reset", "history", "commit", "rotate", "secret", "gitignore", "branch", "pull request"],
        "model_answer": "For shared branches, use `git revert` to create a safe inverse commit rather than force-pushing a `git reset`. If an API key was exposed, immediately revoke and rotate the credential first, remove it from tracked files, update `.gitignore`, and add a pre-commit secret check.",
    },
    {
        "id": "sde_py_1",
        "roles": ["SDE", "AI/ML Engineer", "Data/Business Analyst", "Automation & Robotics Engineer"],
        "topic": "Python",
        "type": "Technical — Core Language",
        "difficulty": "Medium",
        "question": "When processing large campus log files in Python, why would you choose generators over building full lists in memory, and how do context managers prevent resource leaks?",
        "hint": "Explain lazy evaluation (yield), O(1) memory footprint, and `with` / `__enter__` / `__exit__` cleanup guarantees.",
        "expected_keywords": ["generator", "yield", "memory", "lazy", "iterator", "context manager", "with", "file", "exception", "stream"],
        "model_answer": "Generators using `yield` compute one item lazily at a time, keeping memory O(1) instead of loading millions of lines into a list. Context managers (`with open(...)`) guarantee `__exit__` closes file descriptors deterministically even if an exception occurs mid-stream.",
    },
    {
        "id": "sde_java_1",
        "roles": ["SDE"],
        "topic": "Java",
        "type": "Technical — Core Language",
        "difficulty": "Medium",
        "question": "How does Java's HashMap handle hash collisions internally, and why must objects used as map keys properly override both `equals()` and `hashCode()`?",
        "hint": "Mention buckets, linked-list to balanced tree (Java 8+), and the equals/hashCode contract.",
        "expected_keywords": ["hashmap", "bucket", "collision", "hashcode", "equals", "tree", "o(1)", "contract", "linked list"],
        "model_answer": "HashMap maps keys to buckets using a hash function; collisions chain in a bucket and convert into a balanced red-black tree once a threshold is crossed (Java 8+). Overriding both `hashCode()` and `equals()` guarantees equal keys land in the same bucket and match accurately during lookup.",
    },

    # --- Data / Business Analyst ---
    {
        "id": "da_sql_1",
        "roles": ["Data/Business Analyst", "SDE", "AI/ML Engineer"],
        "topic": "SQL",
        "type": "Technical — Databases & Analytics",
        "difficulty": "Medium",
        "question": "Explain the difference between WHERE and HAVING, and how you would find the top 2 highest-scoring students per department using SQL window functions.",
        "hint": "WHERE filters rows before aggregation; HAVING filters groups after GROUP BY; use DENSE_RANK() OVER (PARTITION BY ...).",
        "expected_keywords": ["where", "having", "group by", "window", "partition by", "dense_rank", "rank", "cte", "order by", "aggregate"],
        "model_answer": "`WHERE` filters individual rows before `GROUP BY`, whereas `HAVING` filters grouped aggregates afterward. To get the top 2 per department, compute `DENSE_RANK() OVER (PARTITION BY department ORDER BY score DESC)` inside a CTE and filter `WHERE rnk <= 2`.",
    },
    {
        "id": "da_pbi_1",
        "roles": ["Data/Business Analyst"],
        "topic": "Power BI",
        "type": "Technical — BI & Modeling",
        "difficulty": "Medium",
        "question": "In Power BI, when would you use a DAX Measure instead of a Calculated Column, and how does star-schema modeling prevent slow report refreshes?",
        "hint": "Highlight filter context evaluation at query time vs row-by-row storage overhead and 1-to-many fact/dimension joins.",
        "expected_keywords": ["measure", "calculated column", "dax", "filter context", "row context", "star schema", "fact", "dimension", "memory", "refresh"],
        "model_answer": "Calculated columns are computed during data refresh and consume RAM per row, whereas DAX measures evaluate dynamically at query time based on filter context—making them ideal for ratios like `% Ready`. A clean star schema (central fact table linked 1-to-many to dimension tables) avoids bidirectional ambiguity and speeds up aggregations.",
    },
    {
        "id": "da_tab_1",
        "roles": ["Data/Business Analyst"],
        "topic": "Tableau",
        "type": "Technical — BI & Visualization",
        "difficulty": "Medium",
        "question": "How do Level of Detail (LOD) expressions like FIXED differ from standard table calculations when presenting executive cohort metrics?",
        "hint": "Explain Tableau's order of operations, dimension-independent grouping, and filter behavior.",
        "expected_keywords": ["lod", "fixed", "include", "exclude", "granularity", "table calculation", "dimension", "filter", "aggregation"],
        "model_answer": "FIXED LOD expressions compute aggregations at a specified granularity independent of the view's dimensions and execute before dimension filters, whereas table calculations operate only on the aggregated data already in the viz. This makes FIXED ideal for comparing individual students against a department benchmark.",
    },
    {
        "id": "da_stat_1",
        "roles": ["Data/Business Analyst", "AI/ML Engineer"],
        "topic": "Statistics",
        "type": "Technical — Quantitative",
        "difficulty": "Medium",
        "question": "A new placement prep portal shows a 4% higher interview conversion rate with p = 0.08 across 120 students. Would you ship it company-wide? Explain p-value, statistical power, and Type I/II errors.",
        "hint": "Connect sample size, alpha=0.05, statistical power, false positive risk, and running a larger powered experiment.",
        "expected_keywords": ["p-value", "alpha", "0.05", "sample size", "power", "type i", "type ii", "null hypothesis", "confidence", "significant"],
        "model_answer": "At alpha = 0.05, p = 0.08 fails to reject the null hypothesis, meaning an 8% chance of observing this lift by random noise alone (Type I risk). Because N = 120 may simply be underpowered to detect a 4% lift (Type II risk), I would extend the A/B test to reach required sample size before rolling out.",
    },
    {
        "id": "da_excel_1",
        "roles": ["Data/Business Analyst"],
        "topic": "Excel",
        "type": "Technical — Business Modeling",
        "difficulty": "Easy",
        "question": "You receive a messy 10,000-row placement spreadsheet with duplicate student IDs and inconsistent department names. How do you clean, reconcile, and summarize it reliably in Excel?",
        "hint": "Mention Power Query / Trim / Remove Duplicates, XLOOKUP or INDEX-MATCH, PivotTables, and data validation.",
        "expected_keywords": ["xlookup", "index", "match", "pivot", "duplicate", "trim", "power query", "validation", "clean", "iferror"],
        "model_answer": "Standardize text casing and whitespace with `TRIM`/`CLEAN` or Power Query, deduplicate on `Student_ID`, use `XLOOKUP` with fallback error handling to join placement offers, and build a PivotTable with slicers to report department-wise offer rates.",
    },
    {
        "id": "da_clean_1",
        "roles": ["Data/Business Analyst", "AI/ML Engineer"],
        "topic": "Data Cleaning",
        "type": "Technical — Data Engineering",
        "difficulty": "Medium",
        "question": "How do you decide whether to drop, impute, or flag missing values (such as missing internship scores or CGPA fields) before running analytics or modeling?",
        "hint": "Distinguish MCAR/MAR/MNAR, median vs mean for skewed distributions, and missingness indicator flags.",
        "expected_keywords": ["missing", "impute", "median", "mean", "outlier", "skew", "drop", "indicator", "distribution", "leakage"],
        "model_answer": "First check why values are missing (random vs systematic). If missingness itself carries signal (e.g., students who skipped an assessment), add a binary `is_missing` flag rather than blindly dropping rows; use median imputation for skewed numerical data and compute imputation stats strictly on training splits to prevent leakage.",
    },
    {
        "id": "da_viz_1",
        "roles": ["Data/Business Analyst"],
        "topic": "Data Visualization",
        "type": "Technical — Storytelling",
        "difficulty": "Easy",
        "question": "When presenting department readiness metrics to non-technical Placement Officers, how do you choose the right chart type and avoid misleading visual distortions?",
        "hint": "Discuss bar charts with zero baselines vs pie clutter, clear annotations, color accessibility, and action-oriented titles.",
        "expected_keywords": ["bar", "baseline", "zero", "clutter", "comparison", "trend", "line", "annotation", "audience", "action"],
        "model_answer": "Use horizontal or grouped bar charts starting at a zero baseline for category comparisons, line charts for time trends, and avoid 3D or multi-slice pie charts. Add a reference target line (e.g., 78% readiness threshold) and write takeaway-driven titles that point directly to the required intervention.",
    },

    # --- AI / ML Engineer ---
    {
        "id": "ml_torch_1",
        "roles": ["AI/ML Engineer"],
        "topic": "PyTorch",
        "type": "Technical — Deep Learning",
        "difficulty": "Medium",
        "question": "Walk through a PyTorch training loop: why do we call `optimizer.zero_grad()` before `loss.backward()`, and what changes when switching between `model.train()` and `model.eval()`?",
        "hint": "Mention gradient accumulation by default, Dropout disabling, and BatchNorm running mean/variance.",
        "expected_keywords": ["zero_grad", "backward", "gradient", "accumulate", "train", "eval", "dropout", "batchnorm", "no_grad", "step"],
        "model_answer": "PyTorch accumulates gradients in `.grad` across backward passes, so `optimizer.zero_grad()` clears old gradients each step (unless intentionally accumulating across mini-batches). `model.eval()` disables Dropout and switches BatchNorm to use frozen running statistics instead of batch statistics, paired with `torch.no_grad()` to save memory during inference.",
    },
    {
        "id": "ml_llm_1",
        "roles": ["AI/ML Engineer"],
        "topic": "LLM",
        "type": "Technical — Applied AI",
        "difficulty": "Medium",
        "question": "How do you prevent hallucinations and enforce reliable structured output when integrating an LLM into a campus placement advisor?",
        "hint": "Cover RAG grounding, JSON schema enforcement, validation retries, low temperature, and deterministic fallbacks.",
        "expected_keywords": ["hallucination", "rag", "grounding", "schema", "json", "validation", "temperature", "fallback", "prompt", "citation"],
        "model_answer": "Ground answers with retrieved verified documents (RAG) and instruct the model to cite sources or abstain when context is missing. Enforce strict JSON schemas at the API boundary, keep temperature low for factual tasks, validate parsed output with Pydantic, and fall back to deterministic rule logic if parsing or API calls fail.",
    },
    {
        "id": "ml_rag_1",
        "roles": ["AI/ML Engineer"],
        "topic": "RAG",
        "type": "Technical — Retrieval Systems",
        "difficulty": "Medium",
        "question": "Your RAG pipeline retrieves irrelevant chunks for short student queries. What chunking, hybrid search, and reranking improvements would you apply?",
        "hint": "Discuss semantic/overlap chunking, BM25 + dense vector hybrid search, metadata filtering, cross-encoder reranking, and recall@k.",
        "expected_keywords": ["chunk", "overlap", "hybrid", "bm25", "embedding", "vector", "rerank", "metadata", "recall", "top-k"],
        "model_answer": "Short queries often lack semantic context for dense embeddings alone. I would tune chunk size with 10–15% overlap, attach metadata filters (role, department, year), combine lexical BM25 with dense vector retrieval (hybrid search), and apply a cross-encoder reranker over the top-20 candidates while tracking Recall@5.",
    },
    {
        "id": "ml_sklearn_1",
        "roles": ["AI/ML Engineer", "Data/Business Analyst"],
        "topic": "Scikit-learn",
        "type": "Technical — Machine Learning",
        "difficulty": "Medium",
        "question": "How do Scikit-learn `Pipeline` and `ColumnTransformer` prevent data leakage, and which metric would you pick for an imbalanced placement risk classifier (only 12% high-risk)?",
        "hint": "Explain fitting scalers/encoders strictly inside CV folds, and why Accuracy misleads vs PR-AUC, F1, or Recall.",
        "expected_keywords": ["pipeline", "columntransformer", "leakage", "cross-validation", "fit", "imbalanced", "f1", "precision", "recall", "roc-auc"],
        "model_answer": "Wrapping preprocessing inside a `Pipeline` ensures scalers and imputers `fit()` only on each training fold and `transform()` validation folds, preventing target/distribution leakage. With 12% minority positives, accuracy is misleading (88% by predicting all negative), so I optimize PR-AUC, Recall, and F1-score with threshold tuning.",
    },
    {
        "id": "ml_nlp_1",
        "roles": ["AI/ML Engineer"],
        "topic": "NLP",
        "type": "Technical — Language Processing",
        "difficulty": "Medium",
        "question": "Compare TF-IDF keyword matching versus transformer sentence embeddings for matching student resumes to recruiter Job Descriptions.",
        "hint": "Discuss exact skill precision (C++, SQL) vs semantic synonym capture, latency, and hybrid scoring.",
        "expected_keywords": ["tf-idf", "embedding", "semantic", "synonym", "keyword", "cosine", "latency", "precision", "hybrid", "token"],
        "model_answer": "TF-IDF and boundary-safe regex excel at exact technical token precision (distinguishing `Java` from `JavaScript`), whereas dense transformer embeddings capture semantic paraphrases (`built REST microservices` ≈ `backend API development`). A hybrid approach combines exact skill verification with embedding similarity.",
    },

    # --- Automation & Robotics Engineer ---
    {
        "id": "rob_ros_1",
        "roles": ["Automation & Robotics Engineer"],
        "topic": "ROS",
        "type": "Technical — Robotics Middleware",
        "difficulty": "Medium",
        "question": "Compare ROS2 Topics, Services, and Actions—which would you choose for a mobile robot's emergency stop vs. autonomous waypoint navigation, and why?",
        "hint": "Topics for high-frequency pub/sub, Services for quick synchronous request/reply, Actions for long-running preemptible tasks with feedback.",
        "expected_keywords": ["topic", "service", "action", "pub", "sub", "feedback", "preempt", "qos", "asynchronous", "latency"],
        "model_answer": "Topics use asynchronous pub/sub with configurable QoS (best for sensor streams and low-latency e-stop status); Services handle brief request/response calls; Actions suit long-running tasks like waypoint navigation because they provide continuous progress feedback and allow preemption/cancellation mid-route.",
    },
    {
        "id": "rob_plc_1",
        "roles": ["Automation & Robotics Engineer"],
        "topic": "PLC",
        "type": "Technical — Industrial Automation",
        "difficulty": "Medium",
        "question": "How does a PLC scan cycle work (input scan -> logic execution -> output update), and how do you design fail-safe interlocking in ladder logic?",
        "hint": "Address normally-closed (NC) E-stop wiring, latching coils, watchdog timers, and deterministic scan time.",
        "expected_keywords": ["scan cycle", "input", "output", "ladder", "interlock", "normally closed", "e-stop", "fail-safe", "latch", "timer"],
        "model_answer": "A PLC continuously loops through Input Scan, Ladder Logic Execution, and Output Update within a deterministic scan time. For fail-safe interlocking, emergency stops are wired Normally Closed (NC) so a broken wire triggers a safe stop, paired with hardware safety relays and explicit fault-reset latches.",
    },
    {
        "id": "rob_cv_1",
        "roles": ["Automation & Robotics Engineer", "AI/ML Engineer"],
        "topic": "Computer Vision",
        "type": "Technical — Perception",
        "difficulty": "Medium",
        "question": "How would you optimize a vision-based defect inspection pipeline to run reliably at 30 FPS under changing factory lighting?",
        "hint": "Mention lighting/ROI normalization, data augmentation, ONNX/TensorRT quantization, and decoupled capture/inference threads.",
        "expected_keywords": ["fps", "lighting", "roi", "opencv", "onnx", "quantization", "latency", "augmentation", "calibration", "pipeline"],
        "model_answer": "Stabilize acquisition with controlled illumination or CLAHE/adaptive normalization, crop to the conveyor ROI to cut pixel volume, export the detector to ONNX/TensorRT with FP16/INT8 quantization, and decouple camera capture from inference using a bounded frame queue to sustain 30 FPS.",
    },
    {
        "id": "rob_ctrl_1",
        "roles": ["Automation & Robotics Engineer"],
        "topic": "Control Systems",
        "type": "Technical — Controls & PID",
        "difficulty": "Medium",
        "question": "While tuning a PID controller for a robotic arm joint, you observe heavy overshoot and sustained oscillation. Which gain would you adjust first and why?",
        "hint": "Discuss reducing Kp, increasing Kd for damping, integral windup clamping, and step-response metrics.",
        "expected_keywords": ["pid", "proportional", "derivative", "integral", "overshoot", "oscillation", "damping", "windup", "settling time", "steady-state"],
        "model_answer": "Excessive Kp drives overshoot and oscillation; I would reduce Proportional gain (`Kp`) and increase Derivative gain (`Kd`) to add phase lead / damping, while checking Integral (`Ki`) windup limits so accumulated error during actuator saturation doesn't cause rebound overshoot.",
    },
    {
        "id": "rob_emb_1",
        "roles": ["Automation & Robotics Engineer"],
        "topic": "Embedded Systems",
        "type": "Technical — Firmware",
        "difficulty": "Medium",
        "question": "In embedded firmware reading high-frequency encoder pulses, why should Interrupt Service Routines (ISRs) remain minimal, and how do you safely share data with the main loop?",
        "hint": "Mention volatile flags, atomic reads/critical sections, ring buffers, and deferring heavy math/UART prints outside the ISR.",
        "expected_keywords": ["isr", "interrupt", "volatile", "atomic", "buffer", "latency", "blocking", "uart", "pwm", "race condition"],
        "model_answer": "Keep ISRs ultra-short (no blocking delays or `printf`/UART writes) so lower-priority interrupts aren't starved. Increment a `volatile` counter or push to a lock-free ring buffer inside the ISR, and read it atomically (briefly disabling interrupts or using atomic ops) in the main control loop.",
    },
    {
        "id": "rob_cpp_1",
        "roles": ["Automation & Robotics Engineer", "SDE"],
        "topic": "C++",
        "type": "Technical — Systems Programming",
        "difficulty": "Medium",
        "question": "Explain RAII and smart pointers (`unique_ptr` vs `shared_ptr`) in modern C++, and why avoiding raw `new`/`delete` matters in real-time robotics nodes.",
        "hint": "Discuss deterministic scope-based cleanup, exception safety, ownership semantics, and avoiding cyclic reference leaks.",
        "expected_keywords": ["raii", "unique_ptr", "shared_ptr", "ownership", "memory leak", "destructor", "scope", "reference count", "weak_ptr"],
        "model_answer": "RAII binds resource lifetime to object scope so destructors release memory, sockets, or mutexes automatically even on early returns. Prefer `std::unique_ptr` for zero-overhead single ownership, and reserve `std::shared_ptr` (paired with `weak_ptr` to break cycles) for genuinely shared state.",
    },

    # --- Behavioral / Ownership (All Roles) ---
    {
        "id": "beh_star_1",
        "roles": ["SDE", "Data/Business Analyst", "AI/ML Engineer", "Automation & Robotics Engineer"],
        "topic": "STAR Behavioral & Debugging",
        "type": "Behavioral — Ownership & Debugging",
        "difficulty": "Behavioral",
        "question": "Tell me about a time a project or pipeline broke right before a demo or deadline. How did you isolate the root cause, verify the fix, and prevent it from recurring?",
        "hint": "Use STAR (Situation, Task, Action, Result) and cite concrete debugging steps plus a measurable outcome.",
        "expected_keywords": ["situation", "root cause", "debug", "log", "test", "fixed", "prevent", "metric", "result", "deadline"],
        "model_answer": "Situation: Our demo API timed out 3 hours before evaluation. Task: Restore sub-second latency without breaking data integrity. Action: Checked query logs, found an N+1 SQL loop, added a joined query + automated regression test. Result: Dropped p95 latency from 4.2s to 140ms and passed the demo cleanly.",
    },
    {
        "id": "beh_tradeoff_1",
        "roles": ["SDE", "Data/Business Analyst", "AI/ML Engineer", "Automation & Robotics Engineer"],
        "topic": "Engineering Trade-offs & Collaboration",
        "type": "Behavioral — Decision Making",
        "difficulty": "Behavioral",
        "question": "Describe a technical disagreement you had with a teammate on architecture, tool choice, or model evaluation. How did you resolve it objectively?",
        "hint": "Show data-driven benchmarking, empathy, clear trade-off comparison, and team alignment.",
        "expected_keywords": ["disagreement", "trade-off", "benchmark", "prototype", "data", "latency", "accuracy", "team", "agreed", "outcome"],
        "model_answer": "During a capstone build, a teammate wanted a heavy microservices setup while I favored a modular monolith for our 2-week timeline. We listed latency, deployment effort, and debugging criteria, prototyped both endpoints in 2 hours, and agreed on the modular monolith—cutting setup time by 60% while meeting all SLA targets.",
    },
]


def get_synthetic_cohort_records() -> List[Dict[str, Any]]:
    """Return realistic synthetic campus batch records across 5 engineering departments."""
    return [
        {"Student_ID": "CS2601", "Name": "Ananya Iyer", "Department": "CSE", "Target_Role": "SDE", "CGPA": 8.7, "DSA_Solved": 210, "Deployed_Projects": 3, "Skills": "Python, Java, Data Structures & Algorithms, SQL, Git, REST API, React, System Design, Docker, AWS", "Has_Proof": True},
        {"Student_ID": "CS2602", "Name": "Aarav Sharma", "Department": "CSE", "Target_Role": "SDE", "CGPA": 8.1, "DSA_Solved": 115, "Deployed_Projects": 2, "Skills": "Python, Java, Data Structures & Algorithms, SQL, Git, React", "Has_Proof": True},
        {"Student_ID": "CS2603", "Name": "Kabir Mehta", "Department": "CSE", "Target_Role": "SDE", "CGPA": 7.4, "DSA_Solved": 85, "Deployed_Projects": 1, "Skills": "Python, SQL, Git, React", "Has_Proof": False},
        {"Student_ID": "CS2604", "Name": "Sneha Kulkarni", "Department": "CSE", "Target_Role": "SDE", "CGPA": 9.1, "DSA_Solved": 240, "Deployed_Projects": 3, "Skills": "Python, Java, Data Structures & Algorithms, SQL, Git, REST API, React, System Design, Docker, CI/CD, Unit Testing", "Has_Proof": True},
        {"Student_ID": "CS2605", "Name": "Devansh Rao", "Department": "CSE", "Target_Role": "SDE", "CGPA": 6.8, "DSA_Solved": 45, "Deployed_Projects": 1, "Skills": "Python, Git, HTML", "Has_Proof": False},
        {"Student_ID": "CS2606", "Name": "Ishita Sen", "Department": "CSE", "Target_Role": "AI/ML Engineer", "CGPA": 8.5, "DSA_Solved": 135, "Deployed_Projects": 3, "Skills": "Python, Machine Learning, Deep Learning, PyTorch, Scikit-learn, Pandas, SQL, NLP, RAG, Docker", "Has_Proof": True},
        {"Student_ID": "IT2601", "Name": "Nikhil Joshi", "Department": "IT", "Target_Role": "SDE", "CGPA": 7.9, "DSA_Solved": 140, "Deployed_Projects": 2, "Skills": "Java, Data Structures & Algorithms, SQL, Git, REST API, React, Docker", "Has_Proof": True},
        {"Student_ID": "IT2602", "Name": "Meera Nair", "Department": "IT", "Target_Role": "Data/Business Analyst", "CGPA": 8.2, "DSA_Solved": 80, "Deployed_Projects": 3, "Skills": "SQL, Python, Excel, Power BI, Statistics, Data Cleaning, Data Visualization, Pandas, A/B Testing", "Has_Proof": True},
        {"Student_ID": "IT2603", "Name": "Yashwant Patil", "Department": "IT", "Target_Role": "Data/Business Analyst", "CGPA": 7.1, "DSA_Solved": 40, "Deployed_Projects": 1, "Skills": "SQL, Excel, Power BI", "Has_Proof": False},
        {"Student_ID": "IT2604", "Name": "Riya Banerjee", "Department": "IT", "Target_Role": "SDE", "CGPA": 7.6, "DSA_Solved": 95, "Deployed_Projects": 2, "Skills": "Python, Data Structures & Algorithms, SQL, Git, REST API", "Has_Proof": True},
        {"Student_ID": "IT2605", "Name": "Aditya Malhotra", "Department": "IT", "Target_Role": "Data/Business Analyst", "CGPA": 6.3, "DSA_Solved": 30, "Deployed_Projects": 1, "Skills": "Excel, Python, Data Visualization", "Has_Proof": False},
        {"Student_ID": "AI2601", "Name": "Priya Nair", "Department": "AI & DS", "Target_Role": "AI/ML Engineer", "CGPA": 8.6, "DSA_Solved": 130, "Deployed_Projects": 3, "Skills": "Python, Machine Learning, Deep Learning, PyTorch, Scikit-learn, Pandas, SQL, NLP, LLM, RAG, FastAPI, Docker", "Has_Proof": True},
        {"Student_ID": "AI2602", "Name": "Siddharth Jain", "Department": "AI & DS", "Target_Role": "AI/ML Engineer", "CGPA": 7.8, "DSA_Solved": 90, "Deployed_Projects": 2, "Skills": "Python, Machine Learning, Scikit-learn, Pandas, SQL", "Has_Proof": True},
        {"Student_ID": "AI2603", "Name": "Tanvi Deshmukh", "Department": "AI & DS", "Target_Role": "Data/Business Analyst", "CGPA": 8.4, "DSA_Solved": 85, "Deployed_Projects": 2, "Skills": "SQL, Python, Excel, Power BI, Tableau, Statistics, Data Cleaning, Data Visualization, Pandas", "Has_Proof": True},
        {"Student_ID": "AI2604", "Name": "Karan Khanna", "Department": "AI & DS", "Target_Role": "AI/ML Engineer", "CGPA": 7.2, "DSA_Solved": 55, "Deployed_Projects": 1, "Skills": "Python, Machine Learning, Pandas", "Has_Proof": False},
        {"Student_ID": "AI2605", "Name": "Nandini Gupta", "Department": "AI & DS", "Target_Role": "AI/ML Engineer", "CGPA": 8.9, "DSA_Solved": 150, "Deployed_Projects": 3, "Skills": "Python, Machine Learning, Deep Learning, PyTorch, Scikit-learn, Pandas, SQL, NLP, LLM, MLOps, Docker", "Has_Proof": True},
        {"Student_ID": "EC2601", "Name": "Vikramaditya Bose", "Department": "ECE", "Target_Role": "Automation & Robotics Engineer", "CGPA": 8.0, "DSA_Solved": 70, "Deployed_Projects": 3, "Skills": "Python, C++, ROS, Control Systems, Embedded Systems, PLC, Computer Vision, Linux, PID, SLAM", "Has_Proof": True},
        {"Student_ID": "EC2602", "Name": "Rohan Verma", "Department": "ECE", "Target_Role": "Automation & Robotics Engineer", "CGPA": 6.8, "DSA_Solved": 35, "Deployed_Projects": 1, "Skills": "Python, C++, Embedded Systems, Linux, Arduino, MATLAB", "Has_Proof": False},
        {"Student_ID": "EC2603", "Name": "Shruti Menon", "Department": "ECE", "Target_Role": "SDE", "CGPA": 7.5, "DSA_Solved": 105, "Deployed_Projects": 2, "Skills": "Python, C++, Data Structures & Algorithms, SQL, Git, REST API", "Has_Proof": True},
        {"Student_ID": "EC2604", "Name": "Pranav Nambiar", "Department": "ECE", "Target_Role": "Automation & Robotics Engineer", "CGPA": 7.7, "DSA_Solved": 55, "Deployed_Projects": 2, "Skills": "Python, C++, ROS, Embedded Systems, Computer Vision, Linux, PID", "Has_Proof": True},
        {"Student_ID": "EC2605", "Name": "Harshita Agarwal", "Department": "ECE", "Target_Role": "Data/Business Analyst", "CGPA": 7.3, "DSA_Solved": 60, "Deployed_Projects": 2, "Skills": "SQL, Python, Excel, Tableau, Statistics, Data Visualization", "Has_Proof": True},
        {"Student_ID": "ME2601", "Name": "Arjun Choudhary", "Department": "Mechatronics", "Target_Role": "Automation & Robotics Engineer", "CGPA": 8.3, "DSA_Solved": 65, "Deployed_Projects": 3, "Skills": "Python, C++, ROS, Control Systems, Embedded Systems, PLC, Linux, PID, MATLAB, Arduino", "Has_Proof": True},
        {"Student_ID": "ME2602", "Name": "Gaurav Tiwari", "Department": "Mechatronics", "Target_Role": "Automation & Robotics Engineer", "CGPA": 7.1, "DSA_Solved": 40, "Deployed_Projects": 2, "Skills": "C++, Control Systems, PLC, MATLAB, Arduino", "Has_Proof": True},
        {"Student_ID": "ME2603", "Name": "Pooja Sinha", "Department": "Mechatronics", "Target_Role": "Data/Business Analyst", "CGPA": 7.8, "DSA_Solved": 70, "Deployed_Projects": 2, "Skills": "SQL, Python, Excel, Power BI, Data Cleaning, Data Visualization, Forecasting", "Has_Proof": True},
        {"Student_ID": "ME2604", "Name": "Manav Sood", "Department": "Mechatronics", "Target_Role": "Automation & Robotics Engineer", "CGPA": 6.4, "DSA_Solved": 25, "Deployed_Projects": 1, "Skills": "C++, Arduino, MATLAB", "Has_Proof": False},
    ]
