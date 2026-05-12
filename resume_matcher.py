"""
Resume Matching Engine — Redrob AI Campus Hackathon
Built using Redrob AI as coding assistant.
Standard Python libraries only (no numpy, pandas, scikit-learn).
"""

import math

# SKILL_ALIASES — Use Exactly As Provided (DO NOT MODIFY)
SKILL_ALIASES = {
    # Languages
    "python": "python",
    "pyhton": "python",
    "java": "java",

    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",

    "typescript": "typescript",
    "typescrpit": "typescript",

    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",

    # ML / Data
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",

    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",

    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",

    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",

    "feature engineering": "feature_engineering",

    "statistics": "statistics",
    "stats": "statistics",

    "regression": "regression",
    "clustering": "clustering",

    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",

    "pandas": "pandas",
    "numpy": "numpy",

    # Web — Frontend
    "react": "react",
    "reacts": "react",
    "reactjs": "react",

    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",

    "redux": "redux",
    "tailwind": "tailwind",

    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",

    "jest": "jest",
    "graphql": "graphql",

    # Web — Backend
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",

    "flask": "flask",

    "spring boot": "spring_boot",
    "springboot": "spring_boot",

    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",

    "microservices": "microservices",

    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",

    "postgresql": "postgresql",
    "postgres": "postgresql",

    "mongodb": "mongodb",
    "redis": "redis",

    # DevOps / Cloud
    "docker": "docker",

    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",

    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",

    "aws": "aws",

    # Mobile
    "android": "android",
    "firebase": "firebase",

    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",

    "data structure": "data_structures",
    "data structures": "data_structures",

    "competitive programming": "competitive_programming",

    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

# RESUME DATASET — 10 Candidates
RESUMES = [
    {"id": 1,  "name": "Arjun Sharma",    "raw_skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": 2,  "name": "Priya Nair",      "raw_skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": 3,  "name": "Rahul Gupta",     "raw_skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": 4,  "name": "Sneha Patel",     "raw_skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": 5,  "name": "Vikram Singh",    "raw_skills": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": 6,  "name": "Ananya Krishnan", "raw_skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": 7,  "name": "Karan Mehta",     "raw_skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": 8,  "name": "Deepika Rao",     "raw_skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": 9,  "name": "Aditya Kumar",    "raw_skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": 10, "name": "Meera Iyer",      "raw_skills": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

# JOB DESCRIPTION DATASET — 3 JDs
JDS = [
    {
        "id": "JD-1",
        "company": "Kakao",
        "role": "ML Engineer",
        "required": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization",
        "preferred": "NLP, BERT, Feature Engineering, Statistics",
    },
    {
        "id": "JD-2",
        "company": "Naver",
        "role": "Backend Engineer",
        "required": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes",
        "preferred": "REST API, CI/CD, Redis",
    },
    {
        "id": "JD-3",
        "company": "Line",
        "role": "Frontend Engineer",
        "required": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS",
        "preferred": "Node.js, GraphQL, Redux, Jest, AWS",
    },
]


# STEP 1: SKILL NORMALIZATION
def normalize_skills(raw_skills_string):
    tokens = [t.strip().lower() for t in raw_skills_string.split(",")]
    multi_word_keys = sorted(
        [k for k in SKILL_ALIASES if " " in k or "/" in k or "-" in k],
        key=lambda x: len(x),
        reverse=True,
    )
    normalized = []
    for token in tokens:
        matched = False
        for key in multi_word_keys:
            if token == key:
                normalized.append(SKILL_ALIASES[key])
                matched = True
                break
        if not matched:
            if token in SKILL_ALIASES:
                normalized.append(SKILL_ALIASES[token])
    return normalized


# STEP 2: DEDUPLICATION
def deduplicate_skills(skills_list):
    seen = set()
    result = []
    for skill in skills_list:
        if skill not in seen:
            seen.add(skill)
            result.append(skill)
    return result


# STEP 3: VOCABULARY CONSTRUCTION
def build_vocabulary(all_resumes_skills):
    vocab = set()
    for skills in all_resumes_skills:
        vocab.update(skills)
    return sorted(vocab)


# STEP 4: TF-IDF VECTOR CONSTRUCTION
def compute_tfidf(all_resumes_skills, vocabulary):
    num_resumes = len(all_resumes_skills)
    skill_to_idx = {skill: i for i, skill in enumerate(vocabulary)}
    df = {}
    for skill in vocabulary:
        count = sum(1 for resume_skills in all_resumes_skills if skill in resume_skills)
        df[skill] = count
    idf = {}
    for skill in vocabulary:
        idf[skill] = math.log(num_resumes / df[skill])
    tfidf_vectors = []
    for resume_skills in all_resumes_skills:
        n = len(resume_skills)
        vector = [0.0] * len(vocabulary)
        for skill in resume_skills:
            idx = skill_to_idx[skill]
            tf = 1.0 / n
            vector[idx] = tf * idf[skill]
        tfidf_vectors.append(vector)
    return tfidf_vectors, df, idf


# STEP 5: JD BINARY VECTORS
def build_jd_vectors(jds, vocabulary):
    skill_to_idx = {skill: i for i, skill in enumerate(vocabulary)}
    jd_vectors = []
    jd_matched_skills = []
    for jd in jds:
        combined_raw = jd["required"] + ", " + jd["preferred"]
        normalized = normalize_skills(combined_raw)
        deduplicated = deduplicate_skills(normalized)
        vector = [0] * len(vocabulary)
        matched = []
        for skill in deduplicated:
            if skill in skill_to_idx:
                vector[skill_to_idx[skill]] = 1
                matched.append(skill)
        jd_vectors.append(vector)
        jd_matched_skills.append(matched)
    return jd_vectors, jd_matched_skills


# STEP 6: COSINE SIMILARITY
def cosine_similarity(vec_a, vec_b):
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)


# STEP 7: RANKING
def rank_candidates(tfidf_vectors, jd_vectors, candidates):
    results = []
    for jd_idx, jd_vec in enumerate(jd_vectors):
        scores = []
        for res_idx, tfidf_vec in enumerate(tfidf_vectors):
            score = cosine_similarity(tfidf_vec, jd_vec)
            scores.append((candidates[res_idx], score))
        scores.sort(key=lambda x: (-x[1], x[0]))
        results.append(scores[:3])
    return results


# MAIN
def main():
    print("=" * 70)
    print("RESUME MATCHING ENGINE — Redrob AI Campus Hackathon")
    print("=" * 70)

    all_resumes_skills = []
    for resume in RESUMES:
        normalized = normalize_skills(resume["raw_skills"])
        deduplicated = deduplicate_skills(normalized)
        all_resumes_skills.append(deduplicated)

    vocabulary = build_vocabulary(all_resumes_skills)
    tfidf_vectors, df, idf = compute_tfidf(all_resumes_skills, vocabulary)
    jd_vectors, jd_matched = build_jd_vectors(JDS, vocabulary)
    candidates = [r["name"] for r in RESUMES]
    rankings = rank_candidates(tfidf_vectors, jd_vectors, candidates)

    print("\nFINAL OUTPUT")
    print("=" * 70)
    for jd_idx, jd in enumerate(JDS):
        top3 = rankings[jd_idx]
        top3_str = ", ".join(f"{name}({score:.2f})" for name, score in top3)
        print(f"\n{jd['id']} — {jd['company']} ({jd['role']})")
        print(top3_str)


if __name__ == "__main__":
    main()
