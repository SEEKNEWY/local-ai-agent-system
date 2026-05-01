from langchain_community.llms import Ollama
import subprocess

llm = Ollama(model="qwen2.5:7b")

def clean_code(code):
    code = code.replace("```python", "")
    code = code.replace("```", "")
    return code.strip()

def run_python(code):
    code = clean_code(code)

    with open("temp.py", "w", encoding="utf-8") as f:
        f.write(code)

    result = subprocess.run(["python", "temp.py"], capture_output=True, text=True)
    return result.stdout, result.stderr

while True:
    user_input = input("你：")

    # 🧠 判断用户意图（关键！）
    if "画" in user_input or "plot" in user_input:
        mode = "code"
    else:
        mode = "explain"

    # ========================
    # 🎯 1️⃣ 代码模式（画图/计算）
    # ========================
    if mode == "code":

        prompt = f"""
你是电气工程考研助手 + Python工程师。

要求：
1. 只输出Python代码
2. 不要解释
3. 必须可以运行
4. 图必须有 grid、legend、label
5. 使用 numpy + matplotlib
6. 控制系统可用 scipy

RC电路必须使用公式：
Vc(t) = V*(1-exp(-t/RC))（充电）
Vc(t) = V*exp(-t/RC)（放电）

代码结构：

import numpy as np
import matplotlib.pyplot as plt

def main():
    pass

if __name__ == "__main__":
    main()

用户需求：
{user_input}
"""

        code = llm.invoke(prompt)

        print("\n🧠 AI代码：\n")
        print(code)

        run = input("\n运行代码？(y/n): ")

        if run == "y":
            out, err = run_python(code)

            if err:
                print("\n❌ 运行失败：\n", err)
            else:
                print("\n✅ 运行成功\n", out)

    # ========================
    # 🎯 2️⃣ 讲解模式（考研核心）
    # ========================
    else:

        prompt = f"""
你是电气工程考研老师。

要求：
1. 用通俗+考研风格讲解
2. 分步骤说明
3. 必须包含公式
4. 适当举例
5. 不要太长但要清晰

问题：
{user_input}
"""

        answer = llm.invoke(prompt)

        print("\n📘 讲解：\n")
        print(answer)
