import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("raw_skills.csv")

print("===== TECH STACK RECOMMENDER =====")

print("\nEnter at least 3 skills:")

user_skills = []

for i in range(3):
    skill = input(f"Enter skill {i+1}: ")
    user_skills.append(skill.strip())

user_profile = " ".join(user_skills)

job_skills = df["Skills"].fillna("").astype(str).tolist()

vectorizer = TfidfVectorizer()

all_data = job_skills + [user_profile]

tfidf_matrix = vectorizer.fit_transform(all_data)

user_vector = tfidf_matrix[-1]

job_vectors = tfidf_matrix[:-1]

scores = cosine_similarity(user_vector, job_vectors)[0]

df["Similarity_Score"] = scores

df = df.sort_values(
    by="Similarity_Score",
    ascending=False
)

top_3 = df.head(3)

print("\n===== TOP 3 RECOMMENDATIONS =====")

for index, row in top_3.iterrows():
    print("\nJob Role:", row["Job_Role"])
    print("Required Skills:", row["Skills"])
    print("Similarity Score:", round(row["Similarity_Score"], 2))
    print("Match Percentage:", round(row["Similarity_Score"] * 100, 2), "%")