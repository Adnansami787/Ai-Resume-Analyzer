
from modules.skill_extractor import extract_skills

sample_text = """
I have experience in Python, JavaScript, React,
Machine Learning, NLP, TensorFlow, Postgres,
Docker, GitHub, and Problem-Solving.
"""

skills = extract_skills(sample_text)

print("Detected Skills:")
print(skills)

print("\nTotal Skills Found:", len(skills))
