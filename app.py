import requests
import streamlit as st
import json
from analyzer import analyze_job
from deepseek_client import analyze_with_ai
st.title("招聘岗位分析器")
if "history" not in st.session_state:
    st.session_state.history = []
skills_text=st.text_input("请输入你会的技能，用英文逗号分隔开:")
description=st.text_area("粘贴招聘描述（留空则分析示例岗位）")
if st.button("开始分析"):
    my_skills = [skill.strip() for skill in skills_text.split(",")
                 if skill.strip()]
    if not my_skills:
        st.warning("请先输入你会的技能")
        st.stop()
    if description.strip():
        jobs=[{"title":"自定义岗位","description":description}]
    else:
        with open("jobs.json","r",encoding="utf-8") as file:
            jobs=json.load(file)
    for job in jobs:
        st.subheader(job['title'])
        result=analyze_job(job["description"],my_skills)
        if result is None:
            st.warning("暂未识别出技能要求")
        else:
            matched,missing,score=result
            st.session_state.history.append({"title": job["title"], "score": score})
            st.metric("岗位匹配度:",f"{score:.0f}%")
            st.write("已掌握",matched)
            st.write("待学习",missing)
if st.button("AI 分析（调用 DeepSeek）"):
    my_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    if not description.strip():
        st.warning("请先粘贴招聘描述")
    elif not my_skills:
        st.warning("请先输入你会的技能")
    else:
        try:
            with st.spinner("DeepSeek 正在分析..."):
                ai_result = analyze_with_ai(description, my_skills)
            st.markdown(ai_result)
        except (requests.exceptions.RequestException, RuntimeError):
            st.error("AI 分析暂时无法完成，请检查网络或本地密钥配置")
st.subheader("分析历史")
if st.session_state.history:
    for item in st.session_state.history:
        st.write(f"{item['title']}：{item['score']:.0f}%")
else:
    st.write("还没有分析记录")
if st.button("清空历史"):
    st.session_state.history.clear()
    st.rerun()