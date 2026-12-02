skill_keywords=["Python","Git","大模型API","FastAPI","产品思维","java"]
def analyze_job(description,my_skills):
    required=[
        skill for skill in skill_keywords
        if skill.lower() in description.lower()
    ]
    if not required:
        return None
    my_skills_lower=[skill.lower() for skill in my_skills]
    matched=[
        skill for skill in required
        if skill.lower() in my_skills_lower
    ]
    missing=[
        skill for skill in required
        if skill.lower() not in my_skills_lower
    ]
    score=len(matched)/len(required)*100
    return matched,missing,score