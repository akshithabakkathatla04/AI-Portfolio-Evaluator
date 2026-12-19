
def evaluate_candidate(skills, project_result, scores):

    strengths = []
    weaknesses = []
    suggestions = []

    total_skills = sum(
        len(items) for items in skills.values()
    )

    if total_skills >= 10:
        strengths.append("Good technical skill knowledge")
    else:
        weaknesses.append("Limited technical skills")
        suggestions.append("Learn more programming and technical skills")

    if project_result["Project Level"] == "Excellent":
        strengths.append("Good project experience")
    else:
        weaknesses.append("Need more practical projects")
        suggestions.append("Build real-world projects")

    if scores["Experience"] < 10:
        weaknesses.append("Limited work experience")
        suggestions.append("Apply for internships")

    if scores["Certifications"] < 5:
        weaknesses.append("Few certifications")
        suggestions.append("Complete relevant online courses")

    return {
        "Strengths": strengths,
        "Weaknesses": weaknesses,
        "Suggestions": suggestions
    }
