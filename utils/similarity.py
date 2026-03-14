from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def calculate_similarity(resume, job_description):

    embeddings = model.encode([resume, job_description])

    score = cosine_similarity(
        [embeddings[0]], 
        [embeddings[1]]
    )[0][0]

    return round(score * 100, 2)