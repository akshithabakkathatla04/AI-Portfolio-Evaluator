
def recommend_jobs(skills):

    all_skills = []

    for category, items in skills.items():
        all_skills.extend(
            skill.lower() for skill in items
        )

    recommendations = []

    job_roles = {
        "Python Developer": [
            "python", "django", "flask"
        ],
        "Java Developer": [
            "java", "mysql", "sql"
        ],
        "Web Developer": [
            "html", "css", "javascript", "react"
        ],
        "Machine Learning Engineer": [
            "python", "machine learning",
            "scikit-learn", "numpy"
        ],
        "Data Analyst": [
            "python", "pandas", "numpy", "sql"
        ]
    }

    for job, required_skills in job_roles.items():

        matched = [
            skill for skill in required_skills
            if skill in all_skills
        ]

        if len(matched) >= 2:

            recommendations.append({
                "Job Role": job,
                "Matched Skills": matched,
                "Match Percentage": round(
                    len(matched) / len(required_skills) * 100
                )
            })

    return recommendations
