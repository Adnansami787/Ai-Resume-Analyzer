
import re


# ==========================================
# SKILL NAMES AND ALTERNATIVE KEYWORDS
# ==========================================

SKILL_ALIASES = {

    # Programming Languages
    "Python": ["Python"],
    "Java": ["Java"],
    "C++": ["C++", "CPP"],
    "C#": ["C#", "C sharp"],
    "JavaScript": ["JavaScript", "JS"],
    "TypeScript": ["TypeScript", "TS"],
    "PHP": ["PHP"],
    "C": ["C", "C programming", "C language"],
    "Ruby": ["Ruby"],
    "Go": ["Golang", "Go language", "Go programming"],
    "R": ["R programming", "R language"],

    # Web Development
    "HTML": ["HTML", "HTML5"],
    "CSS": ["CSS", "CSS3"],
    "React": ["React", "React.js", "ReactJS"],
    "Angular": ["Angular", "AngularJS"],
    "Vue": ["Vue", "Vue.js", "VueJS"],
    "Django": ["Django"],
    "Flask": ["Flask"],
    "FastAPI": ["FastAPI"],
    "Node.js": ["Node.js", "NodeJS", "Node"],
    "Express.js": ["Express.js", "ExpressJS"],
    "REST API": ["REST API", "RESTful API", "REST APIs"],

    # Data Science and AI
    "Artificial Intelligence": [
        "Artificial Intelligence", "AI"
    ],
    "Machine Learning": [
        "Machine Learning", "ML"
    ],
    "Deep Learning": ["Deep Learning", "DL"],
    "Data Analysis": ["Data Analysis", "Data Analytics"],
    "Data Science": ["Data Science"],
    "Natural Language Processing": [
        "Natural Language Processing", "NLP"
    ],
    "Computer Vision": ["Computer Vision", "CV"],
    "Pandas": ["Pandas"],
    "NumPy": ["NumPy", "Numerical Python"],
    "TensorFlow": ["TensorFlow"],
    "PyTorch": ["PyTorch", "Py Torch"],
    "Scikit-learn": [
        "Scikit-learn", "Scikit learn", "sklearn"
    ],
    "Matplotlib": ["Matplotlib"],

    # Database
    "SQL": ["SQL"],
    "MySQL": ["MySQL"],
    "PostgreSQL": ["PostgreSQL", "Postgres"],
    "MongoDB": ["MongoDB", "Mongo DB"],
    "SQLite": ["SQLite"],
    "Oracle": ["Oracle Database"],

    # Tools and Technologies
    "Git": ["Git"],
    "GitHub": ["GitHub", "Git Hub"],
    "Docker": ["Docker"],
    "Kubernetes": ["Kubernetes", "K8s"],
    "Linux": ["Linux"],
    "AWS": ["AWS", "Amazon Web Services"],
    "Microsoft Azure": ["Microsoft Azure", "Azure"],
    "Power BI": ["Power BI", "PowerBI"],
    "Microsoft Excel": ["Microsoft Excel", "MS Excel", "Excel"],
    "Tableau": ["Tableau"],

    # Professional Skills
    "Communication": ["Communication", "Communication Skills"],
    "Problem Solving": [
        "Problem Solving", "Problem-Solving"
    ],
    "Teamwork": ["Teamwork", "Team Work"],
    "Leadership": ["Leadership"],
    "Critical Thinking": ["Critical Thinking"],
    "Time Management": ["Time Management"]
}


# ==========================================
# EXTRACT SKILLS FROM TEXT
# ==========================================

def extract_skills(text):

    found_skills = []

    if not text:
        return found_skills

    for skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias)
                + r"(?!\w)"
            )

            if re.search(pattern, text, re.IGNORECASE):

                found_skills.append(skill)

                # Avoid duplicate skills
                break

    return found_skills
