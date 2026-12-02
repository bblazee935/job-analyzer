import json
from analyzer import analyze_job
#列表版本1：
# description=input("请你粘贴招聘描述：")
# skills_text=input("请输入你会的技能，用逗号分隔开：")
# my_skills=[skill.strip() for skill in skills_text.split(",")]
# result=analyze_job(description,my_skills)
# if result is None:
#     print("暂未识别出技能要求")
# else:
#     matched,missing,score=result
#     print(f"岗位匹配度:{score:.0f}%")
#     print("已掌握",matched)
#     print("待学习",missing)

# 字典版本2：
# job = {
#     "title": "AI产品实习生",
#     "description": "要求熟悉Python、Git和大模型API"
# }

# description = job["description"]
# skills_text = input("请输入你会的技能，用英文逗号分隔：")
# my_skills = [skill.strip() for skill in skills_text.split(",")]

# result = analyze_job(description, my_skills)

# print("岗位：", job["title"])

# if result is None:
#     print("暂未识别出技能要求")
# else:
#     matched, missing, score = result
#     print(f"岗位匹配度：{score:.0f}%")
#     print("已掌握：", matched)
#     print("待学习：", missing)

#创建了json和虚拟环境之后的操作
with open("jobs.json","r",encoding="utf-8") as files:
    jobs=json.load(files)
skills_text=input("请输入你会的技能，用英文逗号分隔:")
my_skills=[skill.strip() for skill in skills_text.split(",")]
for job in jobs:
    result=analyze_job(job["description"],my_skills)
    print("岗位",job["title"])
    if result is None:
        print("暂未识别出技能要求")
    else:
        matched,missing,score=result
        print(f"岗位匹配度:{score:.0f}%")
        print("已掌握",matched)
        print("待学习",missing)
    print()