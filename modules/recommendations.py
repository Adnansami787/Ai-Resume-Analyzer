
def generate_recommendations(resume_text, missing_skills):

    suggestions = []
    resume_lower = resume_text.lower()

    # Recommend missing job-related skills
    if missing_skills:
        suggestions.append(
            "Develop these job-related skills: "
            + ", ".join(missing_skills)
            + "."
        )

    # Check resume sections
    section_checks = {
        "Projects": ["project", "projects"],
        "Education": ["education", "academic"],
        "Work Experience": [
            "experience",
            "employment",
            "internship"
        ],
        "Professional Summary": [
            "summary",
            "objective",
            "profile"
        ],
        "Certifications": [
            "certification",
            "certificate"
        ]
    }

    for section, keywords in section_checks.items():

        if not any(
            keyword in resume_lower
            for keyword in keywords
        ):
            suggestions.append(
                f"Consider adding a {section} section to your resume."
            )

    # Check resume length
    word_count = len(resume_text.split())

    if word_count < 100:
        suggestions.append(
            "Your resume appears very short. Add relevant details "
            "about your education, skills, and projects."
        )

    # Check measurable achievements
    if not any(char.isdigit() for char in resume_text):
        suggestions.append(
            "Include measurable achievements, such as project "
            "results, percentages, or performance improvements."
        )

    if not suggestions:
        suggestions.append(
            "Your resume covers the basic checks. "
            "Continue improving your project descriptions "
            "and measurable achievements."
        )

    return suggestions
