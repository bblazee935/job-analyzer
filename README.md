# 招聘岗位分析器

一个用 Python 和 Streamlit 编写的岗位分析练习项目。

输入已有技能和招聘描述后，可以查看关键词匹配度，也可以调用 DeepSeek 获取学习建议。

## 运行方法

在 PowerShell 中进入项目目录：

```powershell
cd 你保存项目的路径
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

运行后，在浏览器打开终端显示的本地地址，通常是 http://localhost:8501。

## AI 分析配置

如需使用“AI 分析（调用 DeepSeek）”，在项目目录创建 `.env` 文件，写入：

```text
DEEPSEEK_API_KEY=你的密钥
```

`.env` 已被 `.gitignore` 排除，不要把真实密钥写进 README 或提交到 GitHub。调用 DeepSeek API 可能产生费用。