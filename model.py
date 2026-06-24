from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk

nltk.download('stopwords', quiet=True)
from nltk.corpus import stopwords

def preprocess(text):
    stop_words = set(stopwords.words('english'))
    words = text.lower().split()
    filtered = [w for w in words if w not in stop_words]
    return " ".join(filtered)

def calculate_similarity(resume_text, job_desc):
    resume_text = preprocess(resume_text)
    job_desc = preprocess(job_desc)

    documents = [resume_text, job_desc]

    tfidf = TfidfVectorizer()
    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(float(similarity[0][0]) * 100, 2)