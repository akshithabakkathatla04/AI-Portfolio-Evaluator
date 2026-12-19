def analyze_projects(resume_text):

    text = resume_text.lower()

    keywords = [
        "project",
        "developed",
        "built",
        "created",
        "implemented"
    ]

    found = []

    for word in keywords:
        if word in text:
            found.append(word)

    if len(found) >= 4:
        level = "Excellent"
    elif len(found) >= 2:
        level = "Good"
    elif len(found) >= 1:
        level = "Average"
    else:
        level = "No Projects Found"

    return {
        "Project Keywords": found,
        "Project Level": level
    }
    