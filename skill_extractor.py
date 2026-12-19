
import re

SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python", "Java", "C", "C++", "JavaScript", "PHP"
    ],

    "Web Technologies": [
        "HTML", "CSS", "React", "Node.js", "Bootstrap",
        "Streamlit", "Django", "Flask"
    ],

    "Databases": [
        "MySQL", "SQL", "MongoDB", "PostgreSQL", "SQLite"
    ],

    "AI & Machine Learning": [
        "Machine Learning", "Deep Learning", "NLP",
        "Artificial Intelligence", "TensorFlow",
        "PyTorch", "Scikit-learn", "Pandas", "NumPy"
    ],

    "Tools": [
        "Git", "GitHub", "VS Code", "Docker",
        "Jupyter Notebook", "Power BI", "Excel"
    ]
}


def extract_skills(resume_text):

    found_skills = {}

    for category, skills in SKILL_CATEGORIES.items():

        matched = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, resume_text, re.IGNORECASE):
                matched.append(skill)

        if matched:
            found_skills[category] = matched

    return found_skills


if __name__ == "__main__":

    sample = """
    I know Python, Java, HTML, CSS, MySQL,
    Machine Learning, Pandas, NumPy and GitHub.
    """

    result = extract_skills(sample)

    for category, skills in result.items():
        print(category, ":", ", ".join(skills))
