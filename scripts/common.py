import os
import re
from zai import ZhipuAiClient

def get_client():
    api_key = os.environ.get("ZHIPUAI_API_KEY")
    if not api_key:
        raise ValueError("ZHIPUAI_API_KEY environment variable is not set")
    return ZhipuAiClient(api_key=api_key)

def ensure_directory(path):
    if not os.path.exists(path):
        os.makedirs(path)

def get_project_root():
    # Assuming scripts/ is one level deep
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_story_dir(issue_number):
    return os.path.join(get_project_root(), "project_data", f"story_{issue_number}")

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path, content):
    ensure_directory(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def call_llm(client, prompt, model="glm-4.5-air"):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content
