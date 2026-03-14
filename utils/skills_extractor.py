import pandas as pd

def extract_skills(text):

    skills_df = pd.read_csv("data/skills_list.csv")
    skills_list = skills_df['skills'].tolist()

    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return list(set(found_skills))