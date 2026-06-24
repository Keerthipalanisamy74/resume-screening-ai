SKILLS = [
    "python","java","c++","machine learning","deep learning","nlp",
    "data analysis","data science","tensorflow","pytorch","keras",
    "sql","mongodb","excel","power bi","tableau",
    "computer vision","opencv","flask","django",
    "streamlit","api","aws","azure","docker","kubernetes",
    "git","github","statistics","linear regression",
    "logistic regression","neural networks","transformers",
    "bert","time series","data visualization"
]

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return list(set(found))