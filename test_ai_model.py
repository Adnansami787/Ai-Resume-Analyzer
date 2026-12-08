
from modules.job_matcher import calculate_semantic_similarity

resume = """
I am a Computer Science student.
I have experience with Python programming,
machine learning, data analysis, SQL,
and developing web applications.
"""

job_description = """
We are looking for a software developer
who understands Python, artificial intelligence,
database management, data processing,
and web development.
"""

print("Testing AI Semantic Similarity...")

score = calculate_semantic_similarity(
    resume,
    job_description
)

print("AI Semantic Similarity Score:", score, "%")

print("AI model test completed successfully!")
