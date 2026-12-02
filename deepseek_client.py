import os
import requests
from dotenv import load_dotenv

load_dotenv()


def analyze_with_ai(description, my_skills):
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("没有找到 DEEPSEEK_API_KEY，请检查 .env 文件")

    response = requests.post(
        "https://api.deepseek.com/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "deepseek-flash",
            "messages": [
                {
                    "role": "system",
                    "content": "你是实习岗位分析助手。只根据用户提供的信息，简要列出岗位要求、已掌握技能、技能缺口和学习建议。"
                },
                {
                    "role": "user",
                    "content": f"招聘描述：{description}\n我会的技能：{', '.join(my_skills)}"
                }
            ],
            "thinking": {"type": "disabled"},
            "max_tokens": 500
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]