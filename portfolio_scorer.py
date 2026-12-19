
def calculate_portfolio_score(resume_text, skills):

    text = resume_text.lower()

    # 1. Technical Skills - 30 marks
    total_skills = sum(len(items) for items in skills.values())
    skill_score = min(total_skills * 3, 30)

    # 2. Projects - 25 marks
    project_keywords = [
        "project", "developed", "built",
        "created", "implemented"
    ]

    project_count = sum(
        text.count(word) for word in project_keywords
    )

    project_score = min(project_count * 5, 25)

    # 3. Education - 15 marks
    education_keywords = [
        "b.tech", "bachelor", "degree",
        "b.sc", "m.tech", "education"
    ]

    education_count = sum(
        1 for word in education_keywords if word in text
    )

    education_score = min(education_count * 5, 15)

    # 4. Experience - 20 marks
    experience_keywords = [
        "experience", "internship",
        "worked", "employment"
    ]

    experience_count = sum(
        1 for word in experience_keywords if word in text
    )

    experience_score = min(experience_count * 5, 20)

    # 5. Certifications - 10 marks
    certification_keywords = [
        "certification", "certificate",
        "certified", "course"
    ]

    certification_count = sum(
        1 for word in certification_keywords if word in text
    )

    certification_score = min(
        certification_count * 5, 10
    )

    total_score = (
        skill_score +
        project_score +
        education_score +
        experience_score +
        certification_score
    )

    return {
        "Technical Skills": skill_score,
        "Projects": project_score,
        "Education": education_score,
        "Experience": experience_score,
        "Certifications": certification_score,
        "Total Score": total_score
    }
if __name__ == "__main__":

    sample_text = """
    B.Tech Computer Science.
    Python Java SQL HTML CSS.
    Developed a banking project.
    Completed internship and certification.
    """

    sample_skills = {
        "Programming": ["Python", "Java", "SQL", "HTML", "CSS"]
    }

    result = calculate_portfolio_score(
        sample_text,
        sample_skills
    )

    print("PORTFOLIO SCORE")
    print("----------------")

    for category, score in result.items():
        print(category, ":", score)