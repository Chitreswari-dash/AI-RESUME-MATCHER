from sklearn.metrics.pairwise import cosine_similarity

from app.preprocessor import preprocess_text
from app.vectorizer import get_tfidf_vectors
from app.skill_extractor import load_skills, extract_skills


def calculate_match(resume_text, jd_text, skills_file_path=None):
    """
    Full matching pipeline:
      1. Preprocess both texts (clean, tokenise, lemmatise)
      2. Vectorise with TF-IDF
      3. Compute cosine similarity → match score (0–100)
      4. Extract matching, missing, and extra skills
      5. Generate ATS recommendations

    Returns a dict consumed by result.html.
    """
    # ── Step 1: Preprocess ───────────────────────────────────────────────────
    cleaned_resume = preprocess_text(resume_text)
    cleaned_jd = preprocess_text(jd_text)

    # ── Step 2: TF-IDF vectorisation ─────────────────────────────────────────
    vectors, _ = get_tfidf_vectors(cleaned_resume, cleaned_jd)

    # ── Step 3: Cosine similarity ─────────────────────────────────────────────
    # vectors[0] = resume, vectors[1] = job description
    score_matrix = cosine_similarity(vectors[0], vectors[1])
    match_score = round(float(score_matrix[0][0]) * 100, 1)

    # ── Step 4: Skill analysis ────────────────────────────────────────────────
    skills = load_skills(skills_file_path)
    resume_skills = set(extract_skills(resume_text, skills))
    jd_skills = set(extract_skills(jd_text, skills))

    matching_skills = sorted(resume_skills & jd_skills)
    missing_skills = sorted(jd_skills - resume_skills)
    extra_skills = sorted(resume_skills - jd_skills)

    # ── Step 5: Recommendations ───────────────────────────────────────────────
    recommendations = _generate_recommendations(
        match_score, missing_skills, matching_skills, len(jd_skills)
    )

    return {
        'match_score': match_score,
        'score_label': _score_label(match_score),
        'score_color': _score_color(match_score),
        'matching_skills': matching_skills,
        'missing_skills': missing_skills,
        'extra_skills': extra_skills,
        'jd_skill_count': len(jd_skills),
        'resume_skill_count': len(resume_skills),
        'recommendations': recommendations,
    }


# ── Private helpers ───────────────────────────────────────────────────────────

def _score_label(score):
    if score >= 75:
        return 'Excellent Match'
    if score >= 50:
        return 'Good Match'
    if score >= 30:
        return 'Moderate Match'
    return 'Low Match'


def _score_color(score):
    if score >= 75:
        return '#16a34a'   # green
    if score >= 50:
        return '#2563eb'   # blue
    if score >= 30:
        return '#d97706'   # amber
    return '#dc2626'       # red


def _generate_recommendations(score, missing, matching, jd_total):
    recs = []

    if score >= 75:
        recs.append("Strong alignment — your resume reads well against this JD.")
    elif score >= 50:
        recs.append("Good match. Adding a few more keywords could push you above ATS thresholds.")
    elif score >= 30:
        recs.append("Moderate match. Consider rewriting your summary to mirror the JD's language.")
    else:
        recs.append("Low match. Significant tailoring is needed for this role.")

    if missing:
        sample = ', '.join(missing[:5])
        recs.append(
            f"Top missing keywords: {sample}. "
            "If you have experience with these, add them explicitly."
        )

    if jd_total > 0 and len(matching) > 0:
        pct = round(len(matching) / jd_total * 100)
        recs.append(
            f"You matched {len(matching)} of {jd_total} detected skills ({pct}%). "
            "Ensure these appear near the top of your resume."
        )

    if score < 60:
        recs.append(
            "ATS tip: use the exact phrasing from the JD — "
            "\"machine learning\" and \"ML\" are scored differently."
        )

    return recs
